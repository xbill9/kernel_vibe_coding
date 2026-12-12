# Galaxy Book Go: USB-C after boot (charging and devices), charge LED

Contributed by Knifethrower (2026-10-22, see [linux-arm-adventures#1](https://github.com/xbill9/linux-arm-adventures/issues/1)). Tested on one Galaxy Book Go, Wi-Fi model, Debian 13 with kernel 7.2.9 from trixie-backports and this folder's DTB chain plus `gbgo-charge`.

Without help, the USB-C ports only work for things connected at power-on: the boot firmware sets them up once. [scripts/gbgo-usbc-power](scripts/gbgo-usbc-power) + [system/gbgo-usbc-power.service](system/gbgo-usbc-power.service) (POSIX sh, polls every 2 s) handle chargers and devices plugged in later. **No kernel, driver or DT change is needed for that**: it talks to the chips from userspace over I2C (`i2c-tools`) and drives two PMIC GPIOs (`gpiod` 2.x).

| | Left USB-C | Right USB-C (the one marked for video) |
|---|---|---|
| USB PD charger plugged in after boot | charges (15 V, ~2 A) within ~3 s | same |
| USB 2 device plugged in after boot | works (internal hub port 1) | works (hub port 2) |
| USB 3 device plugged in after boot | enumerates at USB 2 speed: this port has no USB 3 lines | 5 Gbps with the PS8743 switch chip enabled (see below); 480 Mb/s without |
| Plain 5 V charger without USB PD | not working (see Open) | same |
| Video out (DP Alt Mode) | not possible: no SuperSpeed lanes | one monitor through a dock, 1920x1080 (2026-12-11, see below); needs `gbgo-dtb-dp` |

USB-A is internal hub port 3, the camera port 4.

## Install

```sh
sudo apt install i2c-tools gpiod
sudo install -m 755 scripts/gbgo-usbc-power /usr/local/sbin/
sudo install -m 644 system/gbgo-usbc-power.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable --now gbgo-usbc-power
```

Check: `sudo gbgo-usbc-power once` (one verbose pass per port); `journalctl -u gbgo-usbc-power` logs every action (`charger attached, requesting PDO 4 (15000 mV, was PDO 1)`, `consumer switch off, turning it on`, `PM6150 GPIO7 (5 V out) -> 1`).

It needs `a84000.i2c`, `888000.i2c` and the PM6150 GPIO chip (`pmic@0:gpio`) enabled, as in the default DTB.

## The hardware

Per port, a Samsung **S2MM005** PD controller (0x33) and an SM5508 MUIC (0x14) on its own I2C bus; DSDT device `EMEC` (`SAM0604`), handled on Windows by Samsung's `EmuEC.sys`:

| | Left port (EmuEC port 0) | Right port (port 1) |
|---|---|---|
| I2C controller | `a84000.i2c` (DSDT I2C8) | `888000.i2c` (DSDT I2C3) |
| PD / MUIC interrupt (active low, TLMM) | 4 / 10 | 3 / 24 |
| 5 V out to devices | PM6150 GPIO5 | PM6150 GPIO7 |

Charger: TI BQ25710 at 0x09, gauge at 0x0b, both on `i2c@890000`. ACPI PMIC GPIO numbering: PM01 pin 128+n = PM6150 GPIO n+1.

## S2MM005 commands

16-bit register address, big-endian. From Samsung's s2mm005 driver in their phone kernels (LineageOS `android_kernel_samsung_universal9810`, `drivers/ccic/`) and a Ghidra decompile of `EmuEC.sys` (`set_CP_Switch` at 0x140010268, `Set_Source_out5V` at 0x14001e640, GPIO function table at 0x1400443d0).

| What | How |
|---|---|
| PD state | read `0x0020`: byte 0 = policy-engine state (21 sink ready, < 15 source states, 17 waiting for source caps, 29 error recovery); byte 3 bit 0 attached, bit 1 we are source |
| Source offers (PDOs) | read `0x0260` (u32 header, then u32 PDOs) |
| Our sink capabilities | read `0x0220` (5/9/12/15/20 V at 2 A on this laptop) |
| Current request | read `0x0244`, object position = bits 30:28 |
| Select PDO n | write `0x0010` = `03 03 n`, then `03 02 11` (renegotiate) |
| CP switch status | write `0x0010` = `03 92`, then read 4 bytes at `0x0014` (byte 0 provider, byte 1 consumer) |
| Consumer (charge) switch on | write `0x0010` = `03 91 00 01 00 02` |
| Clear interrupt | write `0x0010` = `01`; MUIC: read `0x03`/`0x04` |
| Alternate mode: go on after discovery | write `0x0010` = `03 32`; the chip enters the mode and fetches the DP status |
| DP configure | write `0x0010` = `03 30 <pin>` (`0x08` = D, `0x04` = C) |
| Alternate-mode answers | read `0x0520` identity, `0x0540` SVIDs, `0x0560` modes, `0x0580` enter, `0x0600` DP status, `0x0620` DP configure, `0x05c0` attention |

## What the service does (each port, every 2 s)

- **Charger attached** (state 21): close the consumer switch if it is open, at the voltage the port has (5 V after a replug). Then select the best fixed PDO **up to 15 V** if the current request differs (this order since 2026-12-11, for a dock: see below). Windows' EmuEC takes the most power among PDOs below 15.001 V; the boot firmware picks 12 V; it never goes to 20 V although the sink caps list it. Then acknowledge the interrupts and run `gbgo-charge once`, so charging starts immediately instead of at its next 60 s pass. `gbgo-charge` keeps relaying the gauge's requests as before; no other coordination is needed.
- **Device attached** (attached + we are source): hold that port's 5 V GPIO high. One `gpioset` per port holds the line; a released line reverts.
- **Charger without USB PD** (attached as sink, state never 21): close the consumer switch anyway; the BQ25710 accepts 5 V (AC_STAT set at 4.67 V). The S2MM005 drops these chargers after a few seconds though (see Open).
- **Otherwise**: 5 V GPIO held low, never on while a charger is on that port.
- **Right port only:** the PS8743 mode for the plug orientation, and a DisplayPort partner is taken into DisplayPort mode (see the dock section below).

## Charge LED

ACPI `LED1` (`SAMM0611`, Windows `qchwnled7180`) is an RGB LED on the PM6150L LPG TRI-LED: channel 1 red/orange, 2 green, 3 blue (found by lighting each one). `GBGO_LED=1 gbgo-dtb-patch …` adds `led@1..3` (labels `gbgo:red/green/blue`) to the LPG node; `gbgo-usbc-power` then drives them (it loads `ledtrig-timer`):

| State | LED |
|---|---|
| Charging at the full contract (>= 15 V) | blue |
| Charging at a lower voltage (weaker PD charger) | red |
| Charger connected, battery Full | green |
| On battery, <= 10 % (`LOW_PCT` in the script) | red blinking |
| On battery, above | off |

Windows used red/orange (charging) and green (full) plus low-battery/error states; blue was unused. For a DT-only setup without the service, `linux,default-trigger = "sbs-4-000b-charging"` / `"sbs-4-000b-full"` on the red and green nodes work too.

## Lessons

- After a replug, both steps are needed: the higher-voltage contract **and** the consumer switch. The BQ25710's VBUS ADC read 0 V until the switch command.
- The BQ25710 ADC is off in battery-only low-power mode (ChargeOption0 bit 15); clear that bit for a VBUS measurement, or the reading is stale.
- Test the PDO choice offline with captured register bytes first: a first version misread the sink caps and requested 20 V for a minute.
- `gpioset -t 0` releases the line at once and it reverts; keep a `gpioset` running.
- After a full charge the gauge keeps its FULLY_CHARGED flag (BatteryStatus bit 5) for a while: seen still set at 98 %, so "Full" and no charging right after a replug is the gauge's hysteresis, not a fault (where it clears was not measured).

## USB 3 on the right port: the PS8743 switch chip (2026-11-27)

Measured on the Wi-Fi model (NP340XLA), mainline `7.4.0-rc4`.

- The USB 3 lanes of the right port go through a Parade PS8743 at `0x10` on `i2c@884000` (DSDT `I2C2`). The device tree leaves that bus disabled; [scripts/gbgo-dtb-patch](scripts/gbgo-dtb-patch) enables it. ID registers `0xf1..0xf3` read `0x0b 0x41 0x87`, the values in the ChromeOS EC driver (`driver/usb_mux/ps8743.h`).
- The chip's enable pin is **TLMM GPIO 67**. It is the only pin that differs between a boot with a device on the port (output, high) and a boot with the port empty (input, low). Driving it low makes `0x10` stop answering and a connected SSD drop to 480 Mb/s; driving it high brings the chip back with default registers.
- The firmware raises the pin and sets the registers only when a device is on the port at boot:

| Register | Firmware value | Default | ChromeOS driver name |
|---|---|---|---|
| `0x00` | `0xba` | `0x00` | mode: USB on, flip off, DP off, all three under register control |
| `0x32` | `0xa0` | `0x00` | USB equaliser, host side |
| `0x35` | `0x40` | `0x00` | not named |
| `0x3b` | `0x80` | `0x00` | USB equaliser, connector side (14.8 dB) |
| `0x3e` | `0x40` | `0x00` | not named |

- `0x42..0x44` read `0x11 0xd0 0xd0` with a SuperSpeed link up and `0x42 0x00 0x80` without, and do not take writes.
- With the chip on, replugs need no further writes: 4 of 4 were SuperSpeed (same orientation, flipped, and after the 5 V had dropped), with the registers byte-identical each time.
- `gbgo-usbc-power` now does this itself (`mux`): when the bus exists and the mode register does not read `0xba`, it holds TLMM 67 high and writes the five values. Tested by switching the chip off and restarting the service: `PS8743 (USB 3 switch, right port): enabled, mode 0xba`, registers match the firmware's. By hand (pin, five writes, replug): `usb 2-1: new SuperSpeed USB device`, 5000 Mb/s.
- After a boot with the port empty (13:22): the service logged `PS8743 (USB 3 switch, right port): enabled, mode 0xba` at start, and the SSD plugged in 85 s later came up as `usb 2-1: new SuperSpeed USB device number 2`, 5000 Mb/s.
- `gbgo-dtb-patch` enables the bus by default since 2026-11-27 (`GBGO_I2C2=0` leaves it disabled); the default DTB is `809d87fa6e4e2a55…`, one line from the previous `5c08a26797f4c591…`.
- **Untested:** the chip's power draw when it stays on with nothing attached (the firmware leaves it off then); the LTE/5G model.

## A dock on the right port: charger order, plug orientation, DisplayPort (2026-12-11)

Contributed by Ugcyc. Measured on a second unit: NP340XLA-KA1CA (Wi-Fi), Debian 13, kernel 7.3.4 from trixie-backports, with a Dell WD19S dock (`413c:b06e`; hubs `0bda:5487`/`0bda:5413`, RTL8153 Ethernet, an MST hub with two monitors behind it).

| With the dock on the right port | Result |
|---|---|
| Charging | 15 V, dock stays connected (needed the new order below) |
| USB 2 devices on the dock | work |
| USB 3 hub and Ethernet of the dock | 5 Gb/s (needed the flipped switch mode below) |
| One monitor | 1920x1080 at 60 Hz on `DP-1`, 2 lanes at 5.4 Gb/s, next to the internal panel |
| Second monitor on the dock | not possible as a separate screen: the kernel's SC7180 description has one DP interface and two mixers, and the driver in 7.3.4 has no MST |

On the left port the same dock charges and its USB 2 devices work. Nothing else can: that port has no SuperSpeed lanes.

### Charger order

- The dock offers 5 V/3 A, 9 V/3 A, 15 V/3 A, 20 V/4.5 A. With the old order (request 15 V, then close the consumer switch) it dropped the port about 0.15 s after the switch closed and started over, every 7 s: 93 USB disconnects in a minute.
- With the switch closed first, at the 5 V the port has after a plug-in, and the 15 V request second, it holds: 15 V, 2.1 A into the battery, no disconnects (measured on the left port; on the right port the same order held 15 V with the battery full). The service did not find the switch open again after that renegotiation. `gbgo-usbc-power` now uses this order for every charger.
- **Untested:** an ordinary PD charger with the new order.

### Plug orientation

- With the PS8743 mode at `0xba` the dock ran at 480 Mb/s: bus 2 empty, no Ethernet. Writing `0xbe` (bit 2, flip) brought up its SuperSpeed hub and the RTL8153 at once. `0x42..0x44` read `0x12 0x80 0x80` before and `0x11 0xd0 0xd0` after.
- The orientation pin is **TLMM GPIO 62**. EmuEC reads GPIO function 9 for port 1 (function 0 for port 0) at `0x14001eaf0` and writes the flipped mode when it reads 0. The table at `0x1400443d0` lists the function numbers in the order of the `GpioIo` resources of `EMEC._CRS`: function 9 is the 10th, pin `0x3E`; function 0 is the first, pin `0x16` (TLMM 22).
- Both orientations seen with the dock: GPIO 62 = 0 needs the flip bit (`0xbe`, `0xff` with video), GPIO 62 = 1 does not (`0xfb`). SuperSpeed hub and Ethernet at 5 Gb/s in both, and the picture in both. `0x0020` byte 1 read `0x24` with GPIO 62 = 0 and `0x42` with GPIO 62 = 1 (`0x11` with the port empty).
- `gbgo-usbc-power` (`mux`) now ORs `0x04` into the mode when something is attached and GPIO 62 reads 0.
- **Untested:** a USB 3 device (not a hub) plugged in flipped: the switch follows up to 2 s after the plug-in, and the device may have settled on USB 2 by then. The flip bit being needed also does not match the "4 of 4 SuperSpeed, same orientation and flipped" result with `0xba` above; I have no explanation.

### DisplayPort alternate mode

- The S2MM005 sends the alternate-mode messages itself. After a plug-in it runs Discover Identity, SVIDs and Modes and then stops. Results: `0x0520` identity, `0x0540` SVIDs (`ff01` and `413c` here), `0x0560` modes (VDO `0x00001c05`: pin assignments C, D, E).
- **`03 32`** to `0x0010` moves it on (Samsung's `ccic_alternate.c` calls it "clear discover mode" and sends it after reading the modes). The chip then enters the mode (`0x0580` Enter Mode ACK) and fetches the DP status (`0x0600`, VDO `0x1a`: connected, enabled, multi-function preferred, HPD low).
- **`03 30 08`** configures pin assignment D, 2 lanes + USB 3 (`03 30 04` = C, 4 lanes). Answer in `0x0620`; then the dock sent an attention (`0x05c0`) with VDO `0x9a`: HPD high.
- Each answer register holds 4 bytes of PD header, then the VDM header: byte 4 = `0x43`/`0x44`/`0x50`/`0x51` for the four ACKs and `0x06` for an attention, bytes 6..7 the SVID.
- `0x0044` holds pending-event flags (byte 0 bit 3 modes, bit 4 entered, bit 6 attention; byte 2 bit 0 status, bit 1 configured). They are not a state: **when the dock is attached at power-on the firmware runs the whole chain itself and clears them.** After that boot the answers were all there and the flags read `40 00 00 00`.
- **The hot-plug signal is a wire: TLMM GPIO 117**, the SC7180's `dp_hot_plug_det` pin. It went from low to high the moment the attention with HPD arrived, with no write from Linux, so the S2MM005 drives it. (`EMEC._CRS` lists 117 and 118 as inputs.) The DP controller's own detection works, as on sc7180-trogdor. Do not request line 117 from userspace once the controller owns it.
- PS8743 mode values, from EmuEC's function at `0x140008f90` (the other four registers as in the table above): USB 3 `0xba`, **2 video lanes + USB 3 `0xfb`**, 4 video lanes `0xeb`, safe state `0xab`; each `| 0x04` for a flipped plug.
- Kernel side: [scripts/gbgo-dtb-dp](scripts/gbgo-dtb-dp) turns the DP controller on (`status`, `pinctrl-0` = `dp-hot-plug-det-state` with `bias-disable`, `data-lanes = <0 1>`). The QMP PHY node is unchanged: it logs `unable to determine orientation & mode from data-lanes` and stays in USB 3 + DP mode with a fixed orientation, and the PS8743 does the turning. `CONFIG_DRM_MSM_DP=y` in Debian's kernel; no module was added.
- `gbgo-usbc-power` (`dp`): when the modes in `0x0560` are an ACK for SVID `ff01`, it sends `03 32`, then `03 30 08` once the status says connected (D whenever offered, else C), at most 6 commands per plug-in, and sets the PS8743 mode. It goes by the answer registers, so it also takes over a chain the firmware ran.
- **Unplug and plug-in with the picture up** (plug turned over, 21:05): on unplug every answer register and the flags read 0 within a second, `DP-1` went to `disconnected`, the service set mode `0xba`. On plug-in the service did everything by itself: `03 32` one second after the modes appeared, consumer switch and 15 V, `03 30 08` five seconds later (ACK in under a second, attention with HPD 0.35 s after it), `DP-1` connected, mode `0xfb`. About 9 s from plug to monitor detected.
- In that run the PS8743 mode was written one pass (2 s) after the HPD. The script now sets the mode just before it sends the configure, so the lanes are routed before the DP controller trains the link. **That order has not seen a plug-in yet.**
- Result, booted with the dock attached: `msm_dpu ... bound ae90000.displayport-controller`, `DP-1` connected, `/sys/kernel/debug/dri/0/DP-1/dp_debug`: `rate = 540000`, `num_lanes = 2`, 1920x1080 at 60 Hz, and Sway has it as a second output. DPCD: rev 1.2, `MSTM_CAP` 1, sink count 2; the driver runs it as a single stream.
- One `[dpu error] LM_1, invalid DSPP_-1 ... failed to reserve hw resources: -119` when the output came up: the one DSPP belongs to the internal panel, so a gamma table (night light) cannot be set on the external output.
- **Under X only one screen can be on.** The X server's modesetting driver loads a gamma table on every CRTC, the second one gets no DSPP, and `xrandr` answers `Configure crtc N failed`. At the lightdm greeter of the velvet-os image, `/etc/lightdm/fix-display.sh` (primary output off, then on) then leaves the internal panel dark and the greeter on the external monitor only. Sway drives both screens. Not fixed here.
- A second boot with the dock attached, on the default entry: `DP-1` came up enabled with no hand step.
- **Untested:** a monitor plugged into the dock after boot; pin assignment C; a monitor without a dock; modes above 1920x1080; sleep with the DP controller on; sound over DisplayPort (not in the device tree); the LTE/5G model.

## Open

- **Chargers without USB PD:** the S2MM005 attaches as sink (state 17), gets no source capabilities, goes to error recovery and disconnects, then re-detects. Windows has a separate path through the SM5508 MUIC (DCP detection, Samsung AFC 9/12 V over D+/D-, EmuEC `sm5508_*`, `AFC_TXD` 0x46/0x79), not replicated.
- **DP Alt Mode** (right port): works with one dock since 2026-12-11 (section above), by polling from userspace. Open: everything in that section's untested list; 4 lanes (pin assignment C would need the PHY in DP-only mode, which the fixed device tree mode does not switch); a kernel driver for the S2MM005 and the PS8743 instead of the script.
- Interrupts are polled; the PD/MUIC IRQ lines could drive the service instead.
- EmuEC has a second board-variant GPIO table (and its INF a separate 5G subsystem ID, `C1A1144D`): the 5 V GPIOs may differ on the LTE/5G model.
