# Fixes

One entry per problem found in the kernel loop, open or fixed: what broke, why, what fixed it, and how the fix was checked. ARM bring-up history stays in `arm/c630/LOG.md`, and the Pixel 3a backport's upstream fixes in `backport-tools/` of [android_kernel_google_msm-4.9](https://github.com/xbill9/android_kernel_google_msm-4.9).

| Status | Meaning |
|---|---|
| 🟢 | fixed, and the fix was checked on the machine named |
| ⚠️ | fix committed, not yet checked on a machine that has the problem |
| ❌ | open |

## Index

| # | Status | Machine | Problem | Fix |
|---|---|---|---|---|
| F35 | ❌ | yoga9i | `NetworkManager-wait-online.service` failed: Wi-Fi association keeps timing out on a hotel network | none yet |
| F34 | ❌ | pika (Samsung 730QFG) | `make loop` new line `iwlwifi 0000:00:14.3: Not associated and the session protection is over already...` | none: the access point rejects association during a channel switch |
| F33 | 🟢 | pika (Samsung 730QFG) | iPhone USB tethering: phone pairs, no network interface; `cdc_ncm ... bind() failure` | `kernel-build` forces `USB_IPHETH=m`, `USB_NET_CDC_NCM=m`, `USB_NET_RNDIS_HOST=m` |
| F32 | 🟢 | yogagpu | `make install` stops with `sudo: ./kernel-prune: command not found` after the kernel is copied to `/boot`, before the install record | `f7c25e6` |
| F31 | ❌ | samsunggo (Galaxy Book Go) | `make loop` exit 1 on rc5 `#16`: six "new" error lines, five of them on earlier kernels as well; `msm-mdss` `failed to parse clocks, ret=-517` is a probe deferral | none yet |
| F30 | 🟢 | debian (Yoga 6 13ABR8) | inxi: AMD Audio Coprocessor `driver: N/A`; internal mic clips at default gain | no driver needed (firmware `_WOV` = 0); mic source set to 50% |
| F29 | 🟢 | gpu (RTX 3050 desktop) | `make install` stops: `CONFIG_BT_HIDP is off after olddefconfig` on a machine with no Bluetooth | `kernel-build` requires `BT_HIDP` only when `CONFIG_BT` is on |
| F28 | ❌ | yogagpu | `i801_smbus 0000:00:1f.4: SMBus is busy, can't use it!` three times at every boot, every kernel | none yet |
| F27 | ⚠️ | gpu (RTX 3050 desktop) | `make feedback` cannot read the kernel log: user not in `systemd-journal`, error count reads the `-- No entries --` line | `usermod -aG systemd-journal xbill` |
| F26 | 🟢 | pika (Samsung 730QFG) | Bluetooth LE mice pair but never work: `input-hog profile accept failed` | `kernel-build` forces `UHID=m`, `BT_HIDP=m` |
| F25 | ❌ | debian (Galaxy Book Go) | `make loop` exit 1 on rc4 `#12`: `sbs-battery` property reads fail with `-5`/`-6`, on every boot, different properties each time | none yet |
| F24 | ❌ | samsung, debian (Samsung 730QED) | user unit `xfce4-notifyd.service` fails at login: D-Bus activates it before GNOME Shell takes `org.freedesktop.Notifications` | none yet |
| F23 | ❌ | debian (Galaxy Book Go) | `qcom-spmi-adc-tm5`: `Failed to create device link` for two thermistors on rc3 `#9` | none yet |
| F22 | ❌ | debian (Yoga C630) | `make loop` exit 1 on rc3 `#15`: `geoclue.service` start times out once | none yet |
| F21 | ❌ | debian13u (Yoga 7 14IRL8), yogagpu | `geoclue.service` start timed out once at boot on rc3 `#14`; a manual start succeeds | none yet |
| F20 | ❌ | samsung13 | `make loop` exit 1 on rc3 `#9`: Intel AX211 Bluetooth firmware download fails once, then the driver's retry succeeds | none yet |
| F19 | ❌ | debian (Yoga C630) | `make loop` exit 1 on rc3 `#11`: QRTR `failed to announce new service`, intermittent on every mainline 7.4 | none yet |
| F18 | 🟢 | debian (Galaxy Book Go) | new build installed with no Book Go boot entry | `82af936` |
| F17 | ❌ | debian (Yoga C630) | `make loop` exit 1 on rc3 `#10`: five "new" error lines, four of them intermittent on rc2 as well | none yet |
| F16 | ❌ | yoga9i | iwlwifi `session protection is over` on a failed roam | none yet |
| F15 | 🟢 | yoga9i; samsung ⚠️, debian13u, yogagpu | user unit `gnome-software.service` failed at every login | `intel/autostart/` override hides the autostart copy |
| F14 | ❌ | debian (Yoga 7 14IRL8), yogagpu | `pam_wtmpdb` cannot write `wtmp.db` at logout | none yet |
| F13 | 🟢 | debian (Yoga C630) | `make loop` stops: no install record | see F13 |
| F12 | ❌ | debian (Yoga C630) | `Bluetooth: hci0: unexpected event for opcode 0x0000` | none yet |
| F11 | 🟢 | debian (Yoga C630) | built-in Wi-Fi appears ~95 s after boot | `34d4e11` (mask) |
| F10 | ❌ | debian (Yoga 7 14IRL8), debian (Samsung 730QED) | `Driver 'pcspkr' is already registered` at boot | none; avoided by `localmodconfig` on `#12` |
| F9 | 🟢 | debian (Yoga 7 14IRL8) | systemd `bpf-restrict-fs` cannot load: no kernel BTF | config: `DEBUG_INFO_BTF=y` |
| F8 | 🟢 | samsung13 | `make loop` reports hashed `%p` pointers as new error lines | `94316e9` |
| F7 | ❌ | yoga9i, debian13u (Yoga 7 14IRL8), yogagpu | Wacom digitizer: `device returned incorrect report (0 vs 11 expected)` | none yet |
| F6 | ⚠️ | not yoga9i | runtime-PM udev rule logs ~40 `Could not chase` lines per boot | `7ed46de` |
| F5 | ⚠️ | gpu, yogagpu | NVIDIA DKMS build fails under `make install` | `1c9191f` |
| F4 | 🟢 | yoga9i | boot checks read an older build of the same release | `d045c39` |
| F3 | 🟢 | yoga9i | new build installed but not the GRUB default | `12fc365` |
| F2 | 🟢 | yoga9i | initrd 641MB from unstripped modules | `12fc365` |
| F1 | 🟢 | yoga9i | 7.4-rc2: no sound card, no microphone | upstream `d00ba321499c` |

## Adding an entry

Take the next number and add it to the top of the index and as a section below. A new line from `make loop` gets an entry once it has been looked at, even before there is a fix. Fill in every field; write `untested` instead of leaving one out.

```
### F<n> — <problem in a few words>

- Status: ❌ | ⚠️ | 🟢
- Machine / kernel: <host>, <release> <build ID>
- Symptom: <log line or behaviour, verbatim>
- Cause: <what was found, or "unknown">
- Fix: <commit, upstream commit, or config change>
- Checked: <command and result, with date>, or "untested"
```

---

### F35 — `NetworkManager-wait-online` fails: Wi-Fi association times out

- Status: ❌ open; kernel or access point not yet decided
- Machine / kernel: yoga9i (Intel Wi-Fi `0000:00:14.3`), 7.4.0-mainline+ `#42-96f18294` (`v7.4-20045-ga79543c10b20`, boot 0, 2026-12-25), on a hotel guest network
- Symptom: `make feedback` shows `systemctl is-system-running` → `degraded` and `● NetworkManager-wait-online.service loaded failed failed`. The unit (`nm-online -s -q`) starts at 08:55:46 and fails at 08:56:46. In those 60 s NetworkManager logs `Activation: (wifi) association took too long, failing activation` twice (08:56:14, 08:56:43, reason `supplicant-timeout`). At 09:37 Wi-Fi is still `connecting (configuring)` with no IPv4 address; the USB Ethernet tether is connected.
- Cause: unknown. The kernel authenticates with the access point and then the association times out: in boot 0, 47 `association with … timed out` (all three tries), 2 `associated`. The same network on `#41-991180b1` (boot -1, 2026-12-24 18:31 to 2026-12-25 08:55, about 14 h): 50 timeouts and 11 `associated`, the first 23 s after boot, and `NetworkManager-wait-online` succeeded. The failure rate is much higher on `#42`, but it is one boot each on a shared hotel access point at different times of day, so the access point is as likely as the kernel (untested). The commit `#41` was built from is not recorded, so the iwlwifi and mac80211 changes between the two builds are unchecked.
- Fix: none
- Checked: 2026-12-25, `journalctl -k -b N | grep -c` for `association with .* timed out` and `: associated$`: boot 0 → 48 / 2, boot -1 → 50 / 11; `journalctl -b N -u NetworkManager-wait-online | grep -c "Failed with result"`: boot 0 → 1, boots -1 to -5 → 0.

### F34 — iwlwifi "session protection is over" line on the hotel network

- Status: ❌ open; cause is the access point, no kernel fix
- Machine / kernel: pika, 7.4.0-xbill+ `#44-81e4c576` against `#43-646c8611` (boot -2)
- Symptom: `make loop` exit 1 on 2026-12-25, one new kernel error line: `iwlwifi 0000:00:14.3: Not associated and the session protection is over already...` at 09:17:57. `NetworkManager-wait-online.service` also failed (60 s timeout at 08:56:37): `wlo1` made 16 attempts on `WyndhamGuestWireless`, failed with `association took too long`, and never connected this boot.
- Cause: the kernel lines just before it read `wlo1: authenticated`, `wlo1: AP is in CSA process, reject assoc`: the access point `24:c9:a1:38:ff:8c` was announcing a channel switch, so mac80211 refused to associate and the iwlwifi session-protection window ran out. The same network failed about 20 times on `#43` (2026-12-24 19:12 to 19:47, with a success every few minutes) and logged one `AP is in CSA process` line there too. The iwlwifi line also appears on `#39-1a91d905` (boot -11). On `#44`, boot -1 connected to another network (`xbill99`) within a second.
- Fix: none. The USB iPhone tether (F33) carries the network meanwhile.
- Checked: 2026-12-25, `journalctl -k` and `journalctl -u NetworkManager` for boots 0, -1, -2 and a search of the last 15 boots for the line. Whether `#44` behaves differently from `#43` on a stable access point: untested.

### F33 — iPhone USB tethering has no network interface

- Status: 🟢 iPhone checked on pika with a full `kernel-build`; RNDIS not tried with a phone (untested)
- Machine / kernel: pika, 7.4.0-xbill+ `#43-646c8611`
- Symptom: `cdc_ncm 2-1:4.2: CDC Union missing and no IAD found`, `cdc_ncm 2-1:4.2: bind() failure`. The phone is paired (`idevicepair validate` succeeds) and no `enx*` interface appears.
- Cause: `.config` had `# CONFIG_USB_IPHETH is not set`, so the iPhone tethering driver was not built. `# CONFIG_USB_NET_RNDIS_HOST is not set` leaves out Android phones that tether over RNDIS in the same way.
- Fix: `kernel-build` sets `USB_NET_DRIVERS`, `USB_USBNET`, `USB_IPHETH`, `USB_NET_CDC_NCM` and `USB_NET_RNDIS_HOST` to `m` (keeps `y`) and exits 1 if any is still off after `olddefconfig`. On pika `ipheth` was built from the same tree and installed under `kernel/drivers/net/usb`, with no reboot.
- Checked: 2026-12-24, pika: `ipheth 2-1:4.2: Apple iPhone USB Ethernet device attached`, DHCP lease on the USB interface, 5 of 5 pings and a 20 MB download over it. The option block run on three copies of the config (as running, `USB_NET_DRIVERS` off, `USB_USBNET` off) exits 0 with all of them `=m`.
- Update 2026-12-24, yoga9i, 7.4.0-mainline+: a Pixel 9a tethers over CDC NCM (`cdc_ncm`, interface `enx2287e97e0218`, DHCP lease), so `USB_NET_CDC_NCM` is required too. The option block run on a copy of the config with `USB_NET_CDC_NCM`, `USB_NET_RNDIS_HOST` and `USB_IPHETH` off turns all three back to `=m`. RNDIS still not tried with a phone.
- Update 2026-12-25, pika, build `#44-81e4c576` (full `kernel-build` from `v7.4-20045-ga79543c10b20`, after `463fa98`): `/boot/config-7.4.0-xbill+` has `CONFIG_USB_IPHETH=m`, `CONFIG_USB_NET_CDC_NCM=m`, `CONFIG_USB_NET_RNDIS_HOST=m`; `ipheth` and `cdc_ncm` signed by `Build time autogenerated kernel key`. At boot: `ipheth 2-1:4.2: Apple iPhone USB Ethernet device attached`, `enxb65575abcda3` activated by NetworkManager at 08:55:40 and carried the network for the session. The `cdc_ncm ... CDC Union missing` lines of `#43` are absent.

### F32 — `make install` cannot find `kernel-prune`

- Status: 🟢
- Machine / kernel: yogagpu, building 7.4.0-rc7-yoga-ai+ (`v7.4-rc7-14-g741be8d29b7e`) while running 7.4.0-rc6-yoga-ai+ `#27-b1b5a117`
- Symptom: `sudo: ./kernel-prune: command not found`, then `make: *** [Makefile:29: install] Error 1`. The modules, kernel, initrd and GRUB default were already in place; `~/.local/state/kernel-build/installed` still named the previous build.
- Cause: `kernel-build` found `kernel-prune` with `$(dirname "$(readlink -f "$0")")` after `cd "$KSRC"`. `make install` runs it as the relative `intel/scripts/kernel-build`, which does not exist under `~/linux`, so `readlink -f` printed nothing and the path became `./kernel-prune`. Running `~/bin/kernel-build` directly gives an absolute `$0` and was not affected.
- Fix: `f7c25e6`: `SCRIPT_DIR` is resolved before the `cd`.
- Checked: 2026-12-15, `kernel-prune -n 7.4.0-rc7-yoga-ai+` first listed 4 releases to remove, keeping the running `7.4.0-rc6-yoga-ai+` and `7.4.0-rc7-yoga-ai+`. `make install NOPULL=1` then exited 0: `kernel-prune: kept 7.4.0-rc6-yoga-ai+ 7.4.0-rc7-yoga-ai+; removed 4`, `installed 7.4.0-rc7-yoga-ai+, build 30-c704cd7a`. `/boot` holds those two plus Debian 7.3.7 and 7.3.8, and `dkms status` lists nvidia for the same four.

### F31 — Galaxy Book Go `make loop` flags six error lines on rc5 `#16`

- Status: ❌ open. Five of the six lines occur on earlier kernels as well; the sixth is a probe deferral and the display works (see Checked).
- Machine / kernel: samsunggo (Galaxy Book Go; the hostname was `debian` until 2026-11-26), `7.4.0-rc5-efivars-00100-g0810bd27d7bb-dirty` `#16-5b0ce526` against `7.4.0-rc3-dirty` `#5` (boot -3)
- Symptom: `make loop` exit 1 on 2026-12-06, "6 distinct new kernel error line(s), 0 new oops/warning line(s)". Kernel error lines 5 → 8; no failed system units; `tainted` 0. The lines: `failed to announce new service`, `failed while handling packet from 0:-2`, `geni_i2c 890000.i2c: Bus arbitration lost, clock line undriveable`, `msm-mdss ae00000.display-subsystem: failed to parse clocks, ret=-517`, `power_supply sbs-4-000b: driver failed to report `energy_full_design' property: -6`, `usb 1-1.1: device descriptor read/64, error -71`.
- Cause: four separate things, none specific to rc5.
  - QRTR pair: the F19 lines, on this machine too.
  - `sbs-4-000b` and `geni_i2c 890000.i2c`: F25. `890000.i2c` is `i2c-4`, the battery's bus (`readlink -f /sys/bus/i2c/devices/i2c-4`). In this boot the arbitration line follows the failed battery read by 12 ms (10:00:10.744 and 10:00:10.756). Why the bus loses arbitration is untested.
  - `msm-mdss ... ret=-517`: 517 is `EPROBE_DEFER` (`include/linux/errno.h`); the driver logs the deferral at error level. Which clock provider was late is untested.
  - `usb 1-1.1 ... error -71`: `1-1.1` is the external VIA Labs hub `2109:2817`; the next two log lines are `hub 1-1.1:1.0: USB hub found` and `4 ports detected`. Cause of the first failed read is untested.
- Fix: none yet
- Checked: 2026-12-06. Boots containing each line, of the 72 in the journal (31 mainline 7.4, 31 Debian kernels, 10 with no version line left in the journal): `sbs-4-000b` 48 (31 mainline, 16 Debian, 1 unknown); `failed to announce new service` 21 (20 mainline, 1 Debian 7.3.4); `Bus arbitration lost` 13 (2 mainline, 10 Debian, 1 unknown); `error -71` 11 (7 mainline, 4 Debian); `failed to parse clocks` 2 (this boot and one 7.4.0-rc2 boot on 2026-11-14). On `#16` itself, 3 boots: `sbs-4-000b` 3, QRTR pair 2, the other three lines 1 each. The arbitration line count per boot is 1 in nine boots, then 3, 25, 88 and 84615 (the last on 2026-10-11, kernel version not in the journal). Display in this boot: `[drm] fb0: msmdrmfb frame buffer device` 14 ms after the deferral line, `/sys/class/drm/card0-eDP-1/status` is `connected`. USB in this boot: `lsusb` lists the hub and the devices behind it (mouse `1bcf:0007`, ASIX Ethernet `0b95:1790`). Battery: `upower` reads `fully-charged`, 100%, 40.66 Wh, 8.64 V.

### F30 — Audio Coprocessor shows no driver; internal mic clips

- Status: 🟢
- Machine / kernel: debian (Lenovo Yoga 6 13ABR8, 83B2, Ryzen 5 7530U), 7.4.0-rc5+
- Symptom: `inxi -v8` lists `Audio Coprocessor ... driver: N/A` for `04:00.5` (1022:15e2 rev 01, subsystem 17aa:3867). At the default PipeWire source volume (100%) the internal mic recorded a quiet room at -5.4 and -11.6 dBFS RMS, with clipped samples.
- Cause: two separate things.
  - The coprocessor is unbound by design. `snd_rn_pci_acp3x` loads, then `snd_rn_acp_probe()` (`sound/soc/amd/renoir/rn-pci-acp3x.c`) evaluates ACPI `_WOV` on `\_SB.PCI0.GP17.ACP_`, and this machine's DSDT returns `Zero`: no digital mic is wired to the coprocessor. The probe returns `-ENODEV`. The internal mic is on the Realtek ALC257 codec instead: pin `0x12`, `Pin Default 0x90a60120: [Fixed] Mic at Int`, `Conn = Digital`, served by `snd_hda_intel` on `04:00.6`.
  - The clipping is gain. PipeWire's `analog-input-internal-mic` path merges `Capture` (to +30 dB) and `Internal Mic Boost` (to +30 dB) into one slider, so 100% is +60 dB.
- Fix: none in the kernel. Forcing the coprocessor (`snd_rn_pci_acp3x dmic_acpi_check=1`, plus `CONFIG_SND_SOC_AMD_RENOIR_MACH`) would add a capture device with no mic behind it; not tried. Source volume set to 50% (`pactl set-source-volume alsa_input.pci-0000_04_00.6.analog-stereo 50%`); WirePlumber saved it in `~/.local/state/wireplumber/default-routes` as `channelVolumes 0.125`.
- Checked: 2026-12-01, 4 s `parecord` takes of a quiet room, RMS from the samples:

  | source volume | Capture | Boost | RMS dBFS |
  |---|---|---|---|
  | 100% | +30 dB | +30 dB | -11.6 (9 clipped) |
  | 70% | +30 dB | +20 dB | -21.3 |
  | 60% | +30 dB | +10 dB | -26.9 |
  | 50% | +30 dB | +10 dB | -30.2 |
  | 40% | +30 dB | 0 dB | -35.0 |
  | 30% | +28.5 dB | 0 dB | -43.5 |

  Level moves ~10 dB per boost step, so the mic is live. Speech level at 50% untested. Survives reboot: untested.

---

### F29 — `make install` stops on gpu: `BT_HIDP` required with Bluetooth off

- Status: 🟢
- Machine / kernel: gpu (RTX 3050 OEM), building `v7.4-rc5` on top of `#17-d856f664`
- Symptom: `make install` on 2026-11-30 exited 2 after `olddefconfig` with `CONFIG_BT_HIDP is off after olddefconfig; a dependency (CONFIG_BT?) is missing`.
- Cause: the F26 change requires `UHID` and `BT_HIDP` on every build. gpu has no Bluetooth (`/sys/class/bluetooth` is absent) and its `.config` has `# CONFIG_BT is not set`, so `BT_HIDP` cannot be enabled.
- Fix: `kernel-build` always requires `UHID` (no Bluetooth dependency) and adds `BT_HIDP` only when `CONFIG_BT` is `y` or `m`.
- Checked: 2026-11-30, the list logic run against gpu's `.config` gives `UHID`; against a copy with `CONFIG_BT=m` gives `UHID BT_HIDP`. Full `make install NOPULL=1` on gpu, 2026-11-30: exit 0, installed `7.4.0-rc5-xbill-hsw` build `18-e2727e57`; `/boot/config-7.4.0-rc5-xbill-hsw` has `CONFIG_UHID=m` and Bluetooth off; `dkms status` reads `nvidia/615.78.08, 7.4.0-rc5-xbill-hsw, x86_64: installed`. Full `make install` on build (no Bluetooth radio, `# CONFIG_BT is not set`), 2026-11-30: exit 0, installed `7.4.0-rc5-mainline` build `17-7d2fd558` with `CONFIG_UHID=m`. A rebuild on pika (Bluetooth on): untested.

### F28 — `i801_smbus`: SMBus is busy at every boot on yogagpu

- Status: ❌
- Machine / kernel: yogagpu, `7.4.0-rc4-yoga-ai+` `#17-a7e87f05`
- Symptom: `i801_smbus 0000:00:1f.4: SMBus is busy, can't use it!`, three lines at every boot, logged right after `thunderbolt 0000:04:00.0: enabling device`. `make feedback` counts them as 3 of its 4 `err` lines.
- Cause: unknown. Present on all 59 boots in the journal on 2026-11-30, three lines each, on every kernel recorded: Debian 6.12.107, 7.1.8, 7.2.6 to 7.2.15, 7.3.3 and 7.3.4, and the 7.4-rc2 to rc4 builds. It predates the kernel loop, so `make loop` does not report it as new. `i2c_i801` stays loaded and bound to `0000:00:1f.4`.
- Fix: none yet.
- Checked: untested.

### F27 — `make feedback` cannot read the kernel log on gpu

- Status: ⚠️
- Machine / kernel: gpu (RTX 3050 OEM), `7.4.0-rc4-xbill-hsw+` `#17-d856f664`
- Symptom: `make feedback` on 2026-11-30 printed `Hint: You are currently not seeing messages from other users and the system. Users in groups 'adm', 'systemd-journal' can see all messages.` under each `journalctl -k` line. The error count `1` was the `-- No entries --` line, and the oops count `0` was read from an empty log.
- Cause: `xbill` was in neither `systemd-journal` nor `adm` (`id -nG`: `xbill cdrom floppy audio dip video plugdev users netdev`). `kernel-boot-check` runs `journalctl` as the user, so the kernel log came back empty and the check passed. `kernel-log-compare` may have the same problem (untested).
- Fix: `sudo usermod -aG systemd-journal xbill` on gpu. Machine setting, not a script change; other machines are untested.
- Checked: 2026-11-30, gpu: `getent group systemd-journal` reads `systemd-journal:x:999:xbill`, and `sg systemd-journal -c 'journalctl -q -k -b -p err'` printed the real error line (`usb 3-10.4: device not accepting address 3, error -71`, also present in each of the last six boots). `make feedback` from a new login: untested.

### F26 — Bluetooth LE mice pair but never work

- Status: 🟢
- Machine / kernel: pika (Samsung 730QFG), `7.4.0-rc4-xbill+` `#26-9163d016`
- Symptom: Lenovo Multi-Device X9 and Go mice paired, bonded and trusted but never usable; bluetoothd logged `src/service.c:service_accept() input-hog profile accept failed` on every connect; no `/dev/uhid`.
- Cause: `.config` had `# CONFIG_UHID is not set` and `# CONFIG_BT_HIDP is not set`. BlueZ creates HID-over-GATT input devices through `/dev/uhid`. A `localmodconfig`-trimmed config drops `uhid` because it loads only once a mouse connects. Debian's 7.2.13, 7.3.5 and 7.3.6 configs have both `=m`.
- Fix: `kernel-build` sets `UHID` and `BT_HIDP` to `m` (keeps `y`) after every `olddefconfig`, and exits 1 if either is still off afterwards. On pika the two modules were built from the same tree and installed into the running kernel (hand-compressed `.ko.xz` needs `xz --check=crc32`; the default CRC64 fails with `decompression failed with status 6`).
- Checked: 2026-11-29, pika: X9 re-paired, `Lenovo Multi-Device WL MS X9 Mouse` registered as `mouse5 event20` via `/devices/virtual/misc/uhid/`. Script logic checked on a copy of the old `.config`: `UHID` and `BT_HIDP` went from `n` to `m`. A full `kernel-build` run with the change: 2026-11-29, build `#28-bc1df49f` on pika: `.config` has `CONFIG_UHID=m` and `CONFIG_BT_HIDP=m`, and `modinfo -F signer` reads `Build time autogenerated kernel key` for the installed `uhid.ko.xz` and `hidp.ko.xz`. Checked 2026-12-25, pika, build `#44-81e4c576` (full `kernel-build`): the X9 connected at 09:21:54 as `/devices/virtual/misc/uhid/0005:17EF:61CF.0007/input/input37`, `uhid` loaded with signer `Build time autogenerated kernel key`, no `module verification failed` or `decompression failed` lines, and `/proc/sys/kernel/tainted` reads 0.
- Side effect on build `#26-9163d016`: the hand-installed `uhid` and `hidp` are unsigned (`modinfo` shows no `signer`, while `btusb` shows `Build`), so loading `uhid` logged `module verification failed: signature and/or required key missing - tainting kernel` and `/proc/sys/kernel/tainted` reads 8192 (bit 13, unsigned module) for the rest of that boot. `make feedback` on 2026-11-29 reported it. A full `kernel-build` signs both modules; check `tainted = 0` on the first boot after one.

### F25 — `sbs-battery` property reads fail on the Galaxy Book Go, on every boot

- Status: ❌ open. Present on every boot checked, on rc3 and rc4; the properties that fail differ from boot to boot, so `make loop` reports them as new lines.
- Machine / kernel: debian (Galaxy Book Go), `7.4.0-rc4-efivars-00260-g4dce97c6c265-dirty` `#12-88391ef9` against `7.4.0-rc3-dirty` `#5` (boot -1)
- Symptom: `make loop` exit 1 on 2026-11-25, "7 distinct new kernel error line(s), 0 new oops/warning line(s)". All seven are `power_supply sbs-4-000b: driver failed to report `<property>' property: -5` (or `-6`), for `charge_full_design`, `charge_now`, `cycle_count`, `voltage_min_design`, `health` and `voltage_max_design`. One line at 09:11:15, ten within the second 09:13:01. Kernel error lines 9 → 15; no failed system units; `tainted` 0.
- Cause: untested. The driver also logs `sbs-battery 4-000b: I2C adapter does not support I2C_FUNC_SMBUS_READ_BLOCK_DATA.` at probe, on this boot and on boot -1. Whether the failed reads are bus errors on `i2c-4`, the battery not answering, or a reader polling too fast is untested.
- Fix: none yet
- Checked: 2026-11-25. `journalctl -k -b <n> -p err | grep -c sbs-4-000b` for boots 0 to -8: 11, 3, 6, 4, 8, 3, 3, 1, 2 (boot 0 is rc4 `#12`; boots -1 to -8 are rc3 builds). The lines that left the baseline include three of the same kind (`capacity_error_margin`, `current_avg`, `manufacture_year`). `upower` at 09:2x on this boot reads the battery: `fully-charged`, 100%, 40.82 Wh, 8.626 V. Whether the count on `#12` (11) is a real increase over rc3 (1 to 8) is untested: one boot of `#12`. 2026-12-06: present on all three boots of rc5 `#16` (hostname now samsunggo), counts 1, 1, 5; see F31 for the `geni_i2c 890000.i2c: Bus arbitration lost` line on the same bus.

### F24 — `xfce4-notifyd.service` fails at every GNOME login on samsung

- Status: ❌ open; cause found, no fix applied
- Machine / kernel: samsung, 7.4.0-rc4-xbill+ `#16-2ce1fd5b` (`v7.4-rc4-162-g8d7fe9885c62`), GNOME on Wayland (mutter 51.0), `xfce4-notifyd` 0.9.7-2
- Symptom: `make feedback` lists `● xfce4-notifyd.service  loaded failed failed XFCE notifications service` under `systemctl --user --failed`. Journal, 2026-11-24 13:28: `xfce4-notifyd[4285]: It appears your Wayland compositor does not support the Layer Shell protocol`, then `Main process exited, code=exited, status=1/FAILURE`.
- Cause: a race at login, userspace only. At 13:28:39.123 `goa-daemon` (pid 4244) asks for `org.freedesktop.Notifications` before GNOME Shell has claimed that name, so dbus-daemon activates the service file that names it: `/usr/share/dbus-1/services/org.xfce.xfce4-notifyd.Notifications.service` (`SystemdService=xfce4-notifyd.service`). xfce4-notifyd needs Layer Shell, which mutter does not provide, and exits. GNOME then owns the name (`busctl --user status org.freedesktop.Notifications`: `Comm=gjs`, PID 4267), so notifications work. The XDG autostart entry is not involved (`OnlyShowIn=XFCE;`). `make loop` does not see this, since it counts system units.
- Fix: none yet. Candidate, untested: `systemctl --user mask xfce4-notifyd.service`, so the early activation fails and the client retries against GNOME; or remove `xfce4-notifyd` if Xfce is not used on samsung.
- Checked: untested (no fix). Cause read from `journalctl --user -b` on 2026-11-25.
- Also on debian (Samsung 730QED, DMI `P12RGJ`), 7.4.0-rc4+ `#16-a4925fdb`, 2026-11-25: login at 08:44:52, the same `Layer Shell` line and exit status 1 at 08:45:07, and the same trigger in `journalctl --user -b` (`Activating via systemd: service name='org.freedesktop.Notifications' unit='xfce4-notifyd.service' requested by ... goa-daemon`). The user journal has the same failure on two logins on 2026-09-21 (boots -29 and -28, both Debian 7.2.6+deb14-amd64) and on none of the logins in between, which confirms it is not a kernel problem and only happens on some logins. How often it loses the race is untested.

### F23 — `qcom-spmi-adc-tm5` fails to create device links on the Galaxy Book Go

- Status: ❌ open
- Machine / kernel: debian (Galaxy Book Go), `7.4.0-rc3-efivars-00406-g65e4fd942f72-dirty`, build `9-818f3fd6`
- Symptom: `make loop` exit 1 on 2026-11-20. Two lines at boot: `qcom-spmi-adc-tm5 c440000.spmi:pmic@0:adc-tm@3500: Failed to create device link (0x180) with supplier c440000.spmi:pmic@0:adc@3100` for `thermistor@1` and `charger-thermistor@0`. Present in this boot only out of the last six (`journalctl -k -b 0..-5`); the baseline was build `7-de0ed44e` (`v7.4-rc3-395-g8dac6df92a2e`).
- Cause: untested. Candidates are the 11 mainline commits between `8dac6df92a2e` and `65e4fd942f72` and the local changes in the tree (`qcom_scm.c`, `icc-rpmh.c`). One boot of this build, so it may also be intermittent.
- Fix: none yet
- Checked: whether the thermal zones still report is untested.

### F22 — C630 `geoclue.service` start times out on rc3 `#15`

- Status: ❌ open. Userspace unit, not a kernel line; seen once.
- Machine / kernel: debian (Yoga C630), 7.4.0-rc3-00444-g65e4fd942f72 `#15-d73c9c78` against 7.4.0-rc3-00433-g8dac6df92a2e `#12-a60c61b4` (boot -2)
- Symptom: `kernel-log-compare` lists `geoclue.service` under "units that failed in this boot only". Journal: `Starting geoclue.service` at 17.1 s, `start operation timed out. Terminating.` and `Failed with result 'timeout'` at 107.2 s.
- Cause: unknown. Geoclue started 2 s after ModemManager logged `couldn't create modem for device 'qcom-soc': Failed to find a net port in the QMI modem` (expected: `ipa` is blacklisted, so the modem has no net port). Whether geoclue was waiting on ModemManager, Wi-Fi or something else is untested.
- Fix: none
- Checked: 2026-11-20. Over the last 12 boots in the journal, `Failed to start geoclue.service` appears only in boot 0. Boot -1 ran the same build `#15` and geoclue started normally, so a kernel change is not the likely cause (untested). Same symptom on the same day on debian13u (F21, x86, rc3 `#14`): two machines, two architectures, two builds, which also points at userspace (untested). 2026-11-20 10:16: did not recur on the next boot of `#15` (no failed units). Next: watch whether it recurs; if it does, `journalctl -u geoclue -o verbose` and `busctl` on what it waits for.

### F21 — debian13u `geoclue.service` start timeout on rc3 `#14`

- Status: ❌ open. Seen once. The symptom is in userspace; the cause is unknown.
- Machine / kernel: debian13u (Lenovo Yoga 7 14IRL8), 7.4.0-rc3+ `#14-24598a3e` (`v7.4-rc3-406-g65e4fd942f72`) against `#13-36eeb02e` (boot -1)
- Symptom: `make feedback` shows `systemctl is-system-running` `degraded` and `● geoclue.service loaded failed failed Location Lookup Service`; `make loop` exits 0 but lists `geoclue.service` under units that failed in this boot only. At 8.84 s the GDM gnome-shell D-Bus-activates `org.freedesktop.GeoClue2`; dbus-daemon gives up at 33.8 s (`service_start_timeout=25000ms`) and systemd kills the unit at 98.9 s (`start operation timed out`, `Result: timeout`). `/usr/libexec/geoclue` (PID 2082) used 43 ms CPU in those 90 s and never took the bus name, so it was blocked, not busy. What it was waiting on is untested.
- Cause: unknown. Whether the kernel is involved is untested; this boot has no kernel error lines (`journalctl -k -b -p err` is empty).
- Fix: none
- Checked: 2026-11-20. Across the 26 boots in the journal (from 2026-09-05), `geoclue.service` `Failed with result 'timeout'` appears only in boot 0. On `#13` (boot -1) the unit started and idled out normally (`Service not used for 60 seconds`). `sudo systemctl start geoclue.service` at 09:23:43 returned at once with `active`. Next: watch whether it recurs on the next boots of `#14`.
- Also on yogagpu, 7.4.0-rc5 `#19-f62f5a17`, boot of 2026-11-30 13:17: `make feedback` on 2026-12-01 shows `degraded` and `● geoclue.service loaded failed failed Location Lookup Service`. `Starting` at 13:18:07, `start operation timed out` at 13:19:37 (90 s), main PID killed by `TERM`, 41 ms CPU. Kernel errors in this boot are only F28 and F7. Across the 61 boots in the journal the timeout appears on 3: 7.4.0-rc3+ (2026-11-20, a later start in that boot, after the first one ran and idled out), 7.4.0-rc4 (2026-11-24) and this one. `sudo systemctl start geoclue.service` on 2026-12-01 returned `active`.

### F20 — samsung13 Bluetooth firmware download fails once on rc3 `#9`

- Status: ❌ open. Looks harmless: the driver's own retry loaded the firmware in the same boot. Seen once.
- Machine / kernel: samsung13, 7.4.0-rc3-xbill+ `#9-349f03e8` (`v7.4-rc3-178-g20eef29b7c84`) against 7.4.0-rc3-xbill `#7` (boot -1)
- Symptom: `kernel-log-compare` exit 1 with 2 new lines from the Intel AX211 Bluetooth controller (USB `8087:0033`, firmware `/lib/firmware/intel/ibt-0040-0041.sfi`, version 24-29.26). At 4.84 s the download starts; at 6.40 s `Failed to send firmware data (-38)` and at 6.41 s `Failed to send Intel get rom debug info command (-56)`, then `Intel reset sent to retry FW download`. The second attempt starts at 6.99 s and ends `Firmware loaded in 1463339 usecs` and `Device booted in 15607 usecs` at 8.51 s; DDC parameters and Fseq apply normally.
- Cause: unknown. The lines come from `drivers/bluetooth/btintel.c`: the `btintel_secure_send()` failure in the firmware download loop (line 1242), then `btintel_get_rom_debug_info()` (line 1000) on the error path, then the reset-and-retry at line 1492. `-38` is `ENOSYS`; where `btintel_secure_send()` gets it from is untested. No commits touch `drivers/bluetooth` or `net/bluetooth` between v7.4-rc3 and the build's commit, so a change in this build is not the likely cause (untested).
- Fix: none
- Checked: 2026-11-19. In the 22 boots in the journal (from 2026-09-04), `Failed to send firmware data` appears only in this boot; the previous two (rc3 `#7`, rc2) loaded the firmware first time. `bluetoothctl show` lists the controller (`Powered: no`; whether that is the saved user setting is untested). Next: watch whether it recurs on the next boots.

### F19 — C630 `make loop` flags two QRTR lines on rc3 `#11`

- Status: ❌ open. Looks harmless (see Checked); errno not yet measured.
- Machine / kernel: debian (Yoga C630), 7.4.0-rc3-00230-g4405c18c95d2 `#11-6d50eebf` against 7.4.0-rc3 `#10-50789359` (boot -1)
- Symptom: `kernel-log-compare` exit 1 with 2 new lines at 11:38:31.90, 0.1 ms before `remoteproc3: remote processor 4080000.remoteproc is now up` (the modem, MSS): `failed to announce new service` and `failed while handling packet from 0:-2`.
- Cause: the in-kernel QRTR name server, `net/qrtr/ns.c`. `0:-2` is node 0 (the modem; `qrtr-lookup` lists all modem services on node 0) and port `QRTR_PORT_CTRL`. The pair comes from `qrtr_ns_worker()` handling a HELLO from the modem: `ctrl_cmd_hello()` → `announce_servers()` sends `NEW_SERVER` for each local server to node 0, and the first send that fails with anything but `-ENODEV` prints line 234 and aborts the loop, then the worker prints line 693. Local servers exist by then: rmtfs (14), pd-mapper (64) and tqftp (4096) on node 1 start at 11:38:30.08–30.10. Not new in this build: it starts with upstream `544d85de4dc2` "net: qrtr: Send HELLO message on endpoint register" (in v7.3-rc2), which moved the outbound HELLO from the name server into the core and made `qrtr_node_enqueue()` return `-EAGAIN` for any non-HELLO packet until `node->hello_sent` is set. Debian 7.2.9 predates it. Likely race (untested): the modem's own HELLO reaches the name server before the core's `qrtr_hello_work()` has sent ours, so the announce gets `-EAGAIN`. `qrtr_hello_work()` then injects a HELLO to the name server once both `hello_sent` and `hello_rcvd` are set, which reruns `announce_servers()`. That would explain why it happens on some boots only. Other errnos the send can return (`-ECONNRESET` for an unknown node, `-EPIPE` from flow control) are not ruled out. No upstream fix found as of 2026-11-19 (torvalds `4405c18c95d2`, and a web search).
- Fix: none
- Checked: 2026-11-19. Counted over the 52 boots in the journal, the pair appears together in 10 of 15 mainline 7.4 boots (rc2-00696: 1 of 3, rc2-00859: 5 of 6, plain 7.4.0-rc3 builds: 2 of 5, rc3-00230: 1 of 1) and in none of the 37 Debian-kernel boots (6.12.107, 6.12.111, 7.2.9). The baseline `#10` boot happened to lack it, as in F17. The modem found the local servers anyway in this boot: rmtfs got requests at 11:38:31.94, tqftpserv at 11:38:32.14, ModemManager probed `qrtr0` at 11:38:33, and Wi-Fi (ath10k, a modem QMI client) came up at 11:38:32. 2026-11-20: recurs on rc3-00444 `#15-d73c9c78`, in all three boots of that build so far (09:27, 10:06, 10:14); the baseline `#12` boot lacked it again. 2026-12-06: recurs on rc5-00100 `#24-e83e7144` (first boot, 10.948 s, 0.2 ms before the modem's `is now up`), against an rc4-00260 `#18-5da93a65` baseline that lacked it. All four remoteprocs `running`, rmtfs answered modem requests at 10.987 s, `wlan0` up. Next: a `kretprobe` on `qrtr:service_announce_new` (in `/proc/kallsyms`, not inlined) armed before `rmtfs.service` on the next boot, to record the return value.

### F18 — new build installed with no Galaxy Book Go boot entry

- Status: 🟢 fixed
- Machine / kernel: debian (Galaxy Book Go), `7.4.0-rc3-00230-g4405c18c95d2-dirty`, build `6-ed80d002`
- Symptom: after `make install` (2026-11-19) `grub.cfg` had only the generic `10_linux` entries for the new build, which load no device tree. No `gbgo-<rel>` entry.
- Cause: the kernel's install hook runs `update-grub` while the image is still `/boot/vmlinux-<rel>`. `kernel-build` copies it to `/boot/vmlinuz-<rel>` afterwards, and `09_galaxy-book-go` lists `/boot/vmlinuz-*`.
- Fix: `82af936`, `kernel-build` runs `update-grub` again after the copy on arm64 machines without `c630-menu`. The default entry is not changed.
- Checked: 2026-11-19, a manual `sudo update-grub` printed `Found Galaxy Book Go entry: 7.4.0-rc3-00230-g4405c18c95d2-dirty`, `grub.cfg` has `gbgo-7.4.0-rc3-00230-g4405c18c95d2-dirty` with the DTB, and `gbgo-boot-verify` exited 0. Build `7-de0ed44e` (`7.4.0-rc3-00395-g8dac6df92a2e-dirty`), installed the same day with the fix, got `gbgo-7.4.0-rc3-00395-g8dac6df92a2e-dirty` in `grub.cfg` with no manual step. Booting that entry is untested.

### F17 — C630 `make loop` flags five error lines on rc3 `#10`

- Status: ❌ open. No new oops or warning, no failed unit.
- Machine / kernel: debian (Yoga C630), 7.4.0-rc3 `#10-50789359` against 7.4.0-rc2-00859 `#5` (boot -1, a 9-minute boot)
- Symptom: `kernel-log-compare` exit 1 with 5 new lines: `dwc3 a800000.usb: Failed to create device link ... hub@2`, `qcom-soundwire ... SWR CMD error ... flushing fifo`, `wcd934x-codec ... Port Closed RX port 0` and `port 1`, and `ti_sn65dsi86 10-002c: Failed to create device link (0x180) with supplier backlight`.
- Cause: four of the five are not new in rc3. Counted over the last 12 boots, the `dwc3` line is in 3 of 6 rc2 boots and 4 of 5 rc3 boots, `SWR CMD error` in 2 of 6 and 3 of 5, and `Port Closed RX` in every boot but the baseline. The baseline was short and happened to have none. The `ti_sn65dsi86` line is the only one seen once in the 52 boots in the journal; it follows two `Fixed dependency cycle(s)` lines between `/backlight` and the panel. Cause not looked into. The compare takes one boot as the baseline, so lines that come and go count as new.
- Fix: none
- Checked: 2026-11-19, this boot: backlight device present (`brightness` 3063 of 4095), panel on, 3 sound cards listed by `aplay -l`. Sound output not listened to. Not checked whether the `ti_sn65dsi86` line repeats.

### F16 — iwlwifi `session protection is over` when a roam fails

- Status: ❌ open, not investigated past the journal
- Machine / kernel: yoga9i (Intel Wi-Fi at `0000:00:14.3`), 7.4.0-rc3 `#19-52838078` (boot 0, 2 lines); also 7.4.0-rc2 (boot -2, 3 lines on 2026-11-15); absent on boots -1, -3, -4
- Symptom: `iwlwifi 0000:00:14.3: Not associated and the session protection is over already...`, once per auth retry, each followed by `wlp0s20f3: Connection to AP …:80 lost`.
- Cause: unknown. Sequence in boot 0, 2026-11-17 12:30:58–12:31:09: the AP sends a WNM preferred-candidate list, the client leaves the `…:88` BSSID to authenticate with `…:80` (SAE), the kernel logs `unexpected authentication state: alg 3 (expected 3) transact 1 (expected 2)` 7 times, auth tries 2 and 3 time out with the iwlwifi line, the supplicant aborts and ignores `…:80`, and the client connects to `…:84` at 12:31:09. Wi-Fi drops for about 9 s. The AP side of the SAE exchange is a candidate (untested).
- Fix: none
- Checked: `journalctl -k -b N | grep -c "session protection is over"` on 2026-11-17: boot 0 → 2, -1 → 0, -2 → 3, -3 → 0, -4 → 0.

### F15 — `gnome-software.service` fails at every login

- Status: 🟢 fixed, checked on yoga9i across a reboot and login
- Machine / kernel: yoga9i, 7.4.0-rc3 `#19-52838078` (boot 0); also boots -1 to -3, `#17-1b4c2939` among them
- Symptom: `make feedback` lists `● gnome-software.service loaded failed failed GNOME Software` under `systemctl --user --failed`. Journal: `gnome-software[4191]: Unable to acquire bus name 'org.gnome.Software'`, three restarts, then `Failed with result 'start-limit-hit'`.
- Cause: two copies start at login. `/etc/xdg/autostart/org.gnome.Software.desktop` launches `gnome-software --gapplication-service` (PID 3941, scope `app-gnome-org.gnome.Software-3941.scope`), which takes the bus name; the systemd user unit (`Type=dbus`, `BusName=org.gnome.Software`) then cannot take it. Userspace only; `make loop` does not see it, since it counts system units.
- Fix: `intel/autostart/org.gnome.Software.desktop` (`Hidden=true`) overrides the autostart entry for the user, so only the systemd unit starts it, which is the path D-Bus activation already uses (`SystemdService=gnome-software.service`). Install: `install -Dm644 intel/autostart/org.gnome.Software.desktop ~/.config/autostart/org.gnome.Software.desktop`
- Checked: `journalctl --user -b N | grep -c "start-limit-hit"` on 2026-11-17: 1 on each of boots 0, -1, -2, -3; `busctl --user status org.gnome.Software` shows PID 3941 owns the name and gnome-software is running. After the fix, 2026-11-17: `desktop-file-validate` exit 0; with the autostart copy stopped, `systemctl --user start gnome-software.service` gives `active`, and `busctl --user status org.gnome.Software` shows `UserUnit=gnome-software.service`. After a reboot into 7.4.0-rc3 `#20-4e83ed55` and a fresh login, 2026-11-17 15:31: `systemctl --user --failed` is empty; `journalctl --user -b` has one `Started gnome-software.service`, no `Unable to acquire bus name`, no `start-limit-hit` and no `app-gnome-org.gnome.Software-*.scope`; `busctl --user status org.gnome.Software` shows `UserUnit=gnome-software.service` (PID 4179).
- Also on debian13u (Yoga 7 14IRL8), 7.4.0-rc3+ `#14-24598a3e`, 2026-11-20: the same `start-limit-hit`, and `journalctl --user -b` has 3 `Unable to acquire bus name 'org.gnome.Software'` lines. The override is not installed there (`~/.config/autostart/org.gnome.Software.desktop` is missing). Recurred on 7.4.0-rc4+ `#17-50b76463`, 2026-11-25, with 3 `Unable to acquire bus name` lines and `busctl` showing `UserUnit=app-gnome-org.gnome.Software-4366.scope`. Override installed 2026-11-25: `desktop-file-validate` exit 0; after stopping that scope, `systemctl --user start gnome-software.service` gives `active`, `busctl` shows `UserUnit=gnome-software.service` (PID 24779), and `make feedback` then shows no failed user units. After a reboot into 7.4.0-rc5+ `#26-ad5325fc` and a fresh login, 2026-12-06: `systemctl --user --failed` is empty; `journalctl --user -b` has `Started gnome-software.service` at 09:43:34, 0 `Unable to acquire bus name` and 0 `start-limit-hit`; `busctl --user status org.gnome.Software` shows `UserUnit=gnome-software.service` (PID 3914).
- Also on samsung, 7.4.0-rc4-xbill+ `#16-2ce1fd5b`, 2026-11-25: the same symptom, with 1 `start-limit-hit` and 3 `Unable to acquire bus name 'org.gnome.Software'` in `journalctl --user -b`, and `busctl --user status org.gnome.Software` showing `UserUnit=app-gnome-org.gnome.Software-4325.scope`, the autostart copy. Override installed 2026-11-25: `desktop-file-validate` exit 0; after stopping that scope, `systemctl --user start gnome-software.service` gives `active`, and `busctl` shows `UserUnit=gnome-software.service` (PID 21837). Not yet checked across a fresh login (⚠️).
- Also on yogagpu, 7.4.0-rc4-yoga-ai+ `#17-a7e87f05`, 2026-11-30: `make feedback` listed the failed unit; `journalctl --user -b` has 3 `Unable to acquire bus name 'org.gnome.Software'` and 1 `start-limit-hit`, and `busctl --user status org.gnome.Software` showed `UserUnit=app-gnome-org.gnome.Software-3510.scope`. The override was missing. Installed 2026-11-30: `desktop-file-validate` exit 0; after stopping that scope, `systemctl --user start gnome-software.service` gives `active`, `busctl` shows `UserUnit=gnome-software.service` (PID 291292), and `systemctl --user --failed` is empty. After a reboot into 7.4.0-rc5 `#18-01b8b5df` and a fresh login, 2026-11-30: `systemctl --user --failed` is empty, `journalctl --user -b` has no `Unable to acquire bus name` and no `start-limit-hit`, and `busctl` shows `UserUnit=gnome-software.service`.

### F14 — `pam_wtmpdb` cannot write `wtmp.db` at logout

- Status: ❌ open, not investigated
- Machine / kernel: debian (Lenovo Yoga 7 14IRL8), 7.4.0-rc3 `#7-1a43c85b` (boot 0); absent on `#6-c3d1b926` (boot -1) and 7.3.4+deb14-amd64 (boot -2)
- Symptom: `(sd-pam)[7727]: pam_wtmpdb(login:session): Updating logout time failed: attempt to write a readonly database`, 8 times at 09:03:27, one per `sd-pam` process. In the same boot `gkr-pam: couldn't unlock the login keyring` rose from 2 to 10.
- Cause: unknown. `make loop` does not flag it, since it is not a kernel line; it shows as +12 in "all errors, whole journal". `/var/lib/wtmpdb/wtmp.db` links to `/var/log/wtmp.db`. The only change from `#6` is BTF (F9), which lets systemd's `bpf-restrict-fs` LSM enforce `RestrictFileSystems=` for the first time on a mainline build, so that is a candidate (untested).
- Fix: none
- Checked: `journalctl -b -N | grep -c pam_wtmpdb` on 2026-11-17: 8 on boot 0, 0 on boots -1 and -2.
- Also on yogagpu, 7.4.0-rc4-yoga-ai+ `#17-a7e87f05`, 2026-11-30: 12 lines, all at 09:40:38, none on boots -1 to -5. They came during `apt-get full-upgrade` (09:39:55 to 09:40:39, per `/var/log/apt/history.log`), 3 s after `deb-systemd-invoke` re-executed systemd and the `user@1000.service` manager (`Reexecuting.` at 09:40:35). `make loop` showed them as part of the +134 whole-journal errors; the other 151 new lines are `sshd-session` `gkr-pam: couldn't unlock the login keyring` over the boot's 3 days. `/var/log/wtmp.db` is `-rw-r--r-- root`, modified 09:40, and `/` is mounted `rw`. Candidate cause: the session-close path that runs when the user manager re-executes during a package upgrade (untested).

### F13 — `make loop` stops on the C630: no install record

- Status: 🟢 fixed, checked on the C630 across a reboot into `#11`
- Machine / kernel: debian (Yoga C630), 7.4.0-rc3 `#9`
- Symptom: `no install record at ~/.local/state/kernel-build/installed; install with kernel-build first`, then `make: *** [Makefile:46: loop] Error 2`
- Cause: on the C630, `~/bin/kernel-build` was a stale local copy (1732 bytes, 2026-11-14) from before build IDs, not the repo symlink. It wrote no install record. The repo script would also have failed here: its `/boot` check uses `file(1)`, which reads the version only from an x86 bzImage, and on arm64 `make install` leaves only `/boot/vmlinux-<rel>`, with no `vmlinuz` or DTB, so `c630-menu` skips the kernel.
- Fix: `intel/scripts/kernel-build` on arm64 copies `arch/arm64/boot/Image` to `/boot/vmlinuz-<rel>`, runs `dtbs_install` into `/usr/lib/linux-image-<rel>/`, reruns `c630-menu` and `grub-script-check` and confirms the `c630-<rel>` entry, then checks the build ID with `grep -a` in the Image. It skips `set_grub_default`; the C630 default stays pinned in `/etc/default/c630-menu`. `~/bin/kernel-build`, `kernel-boot-check` and `kernel-log-compare` are now repo symlinks (old copy at `~/bin/kernel-build.pre-repo-link`). x86 path unchanged.
- Checked: 2026-11-19, boot of `#11-6d50eebf` (installed by the repo `kernel-build`): `kernel-boot-check` exit 0 with the build ID matched, and `make loop` ran the build ID check and `kernel-log-compare` through (exit 1 is F19, not this). Earlier, 2026-11-16, `make install NOPULL=1`: build `#10-50789359`, install record written, `c630.cfg has c630-7.4.0-rc3`, default still rc2. With `INSTALL_MOD_STRIP=1` now applied, the initrd is 29 MB (was 54.6 MB) with the same 10 firmware files and 795 modules as rc2's; `/lib/modules/7.4.0-rc3` is 97M.

### F12 — Bluetooth `unexpected event for opcode 0x0000`

- Status: ❌ open, harmless as far as seen
- Machine / kernel: debian (Yoga C630), 7.4.0-rc3 `#9` against `#8` (boot -1)
- Symptom: `Bluetooth: hci0: unexpected event for opcode 0x0000` at 10.8 s, once, after `QCA setup on UART is completed` and the second `setting up wcn399x`
- Cause: unknown. Not seen in the 8 earlier boots (rc3 `#8`, rc2, Debian 7.2.9), so it may be a one-off.
- Fix: none
- Checked: 2026-11-16, `bluetoothctl show`: `Powered: yes`; `hci0 UP RUNNING`. Pairing untested.

### F11 — C630 built-in Wi-Fi appears ~95 s after boot

- Status: 🟢
- Machine / kernel: debian (Yoga C630), every kernel (Debian 7.2.9, 7.4.0-rc2, 7.4.0-rc3)
- Symptom: no `wlan0` until about 100 s. `Timed out waiting for device dev-disk-by\x2dpartlabel-persist.device` at 95.9 s, then `Started tqftpserv.service`, then `ath10k_snoc ... qmi chip_id` at 97.7 s.
- Cause: `tqftpserv-populate-readwrite.service` (from the `tqftpserv` package) is `Before=tqftpserv.service` and `Requires=` a `persist` partition the C630 does not have. `tqftpserv` serves the WLAN firmware to the modem. See `arm/c630/WIFI.md`.
- Fix: `34d4e11`, `systemctl mask tqftpserv-populate-readwrite.service`
- Checked: 2026-11-16, 7.4.0-rc3 `#9`: `ath10k_snoc ... qmi chip_id` at 13.0 s, `wlan0: associated` at 20.8 s.

### F10 — `pcspkr` driver registered twice

- Status: ❌ open, harmless as far as seen
- Machine / kernel: debian (Lenovo Yoga 7 14IRL8), 7.4.0-rc3 `#6-c3d1b926` against 7.3.4+deb14-amd64 `#1` (boot -1)
- Symptom: `Error: Driver 'pcspkr' is already registered, aborting...`, once per boot, just after `input: PC Speaker as /devices/platform/pcspkr/input/input23`
- Cause: `pcspkr` (input) and `snd_pcsp` (ALSA) both register a platform driver named `pcspkr` (`drivers/input/misc/pcspkr.c:126`, `sound/drivers/pcsp/pcsp.c:196`). In this build's `modules.alias` both modules answer `platform:pcspkr`; Debian 7.3.4's lists only `pcspkr`, so udev loads both here and the second registration fails. `pcspkr` stays loaded, `snd_pcsp` does not. Why the Debian alias table lacks `snd_pcsp` is untested.
- Fix: none. Candidate: `blacklist snd_pcsp` in `/etc/modprobe.d/` (untested).
- Checked: 2026-11-16, `grep pcspkr /lib/modules/*/modules.alias`; `lsmod` shows `pcspkr` only. The PC Speaker line appears on boot -1 with no error.
- Update 2026-11-19: gone on debian13u `#12-32f07622` only because `localmodconfig` no longer builds `snd_pcsp` ([YOGA7-TUNING.md](intel/docs/YOGA7-TUNING.md)); the clash is still there in any config that builds both. `make loop` against `#10` lists it as `-1`.
- Update 2026-11-25: also on debian (Samsung 730QED), once per boot on 7.4.0-rc4+ `#16-a4925fdb` and on the three boots before it (two rc4 builds, one rc3+). The cause is the same: this build has `CONFIG_INPUT_PCSPKR=m` and `CONFIG_SND_PCSP=m`, both modules answer `platform:pcspkr` in `modules.alias`, and `lsmod` shows `pcspkr` only. `make loop` does not flag it because the baseline boot has it too.

### F9 — systemd `bpf-restrict-fs` fails: no kernel BTF

- Status: 🟢
- Machine / kernel: debian (Lenovo Yoga 7 14IRL8), 7.4.0-rc3 `#6-c3d1b926` against 7.3.4+deb14-amd64 `#1` (boot -1)
- Symptom: `systemd[1]: bpf-restrict-fs: Failed to load BPF object: No such process`. On 7.3.4 the same step logged `bpf-restrict-fs: LSM BPF program attached`.
- Cause: `~/linux/.config` had `CONFIG_DEBUG_INFO_NONE=y`, so `CONFIG_DEBUG_INFO_BTF` was off and `/sys/kernel/btf/vmlinux` did not exist; systemd's LSM program is CO-RE and needs it. Debian's config has `CONFIG_DEBUG_INFO_BTF=y`, and `bpf` is in the active LSM list on both kernels.
- Fix: config change, not a commit: `scripts/config -d DEBUG_INFO_NONE -e DEBUG_INFO_DWARF_TOOLCHAIN_DEFAULT -e DEBUG_INFO_BTF -e DEBUG_INFO_BTF_MODULES`, then a full `NOPULL=1 make install` (2042 s on this machine). Stripped modules 118M, initrd 206M (201M before).
- Checked: 2026-11-17 on `#7-1a43c85b`: `make feedback` exit 0; `/sys/kernel/btf/vmlinux` present; journal reads `bpf-restrict-fs: LSM BPF program attached`; `make loop` against `#6-c3d1b926` lists the error as `-1`, exit 0.

### F8 — `make loop` reports hashed pointers as new error lines

- Status: 🟢
- Machine / kernel: samsung13, 7.4.0-rc3-xbill `#13-83441d3f` against 7.4.0-rc2-xbill+ `#10` (boot -1)
- Symptom: `make loop` exit 1 with `+1  ACPI Error: Needed [Integer/String/Buffer], found [Reference] 000000006b05a082 (N/exresop-388)` and one more like it, while the 16 baseline copies of the same message were listed as gone
- Cause: `%p` prints a pointer hashed per boot as 16 hex digits with no `0x`; `kernel-log-compare` normalised only `0x` hex, so every copy was a distinct line
- Fix: `94316e9`, `kernel-log-compare` replaces 16-digit hex words with `P` before comparing
- Checked: 2026-11-16, `make loop` on the same two boots: no new kernel error lines, exit 0; the exresop line shows as `-16` against the baseline

### F7 — Wacom digitizer incorrect report

- Status: ❌ open, not investigated
- Machine / kernel: yoga9i; seen on 7.4.0-rc2-mainline+ `#15` (boot -1) and 7.4.0-rc3-mainline `#17-1b4c2939` (boot 0)
- Symptom: `i2c_hid_acpi i2c-WACF2200:00: device returned incorrect report (0 vs 11 expected)`, 3 times per boot
- Cause: unknown. Absent on 7.4.0-rc2-mainline `#6` (boot -2) and on boot -3, so it is not tied to rc3.
- Also on debian13u (Lenovo Yoga 7 14IRL8; was hostname `debian` in F9–F10, F14): `i2c_hid_acpi i2c-WACF22005362:00: device returned incorrect report (0 vs 11 expected)`, 3 times on 7.4.0-rc3+ `#10-12f8f214` (`v7.4-rc3-230-g4405c18c95d2`, boot 0, 2026-11-19). Count is 0 on the six boots before it: `#9-80b0b4f4`, `#7-1a43c85b`, `#6-c3d1b926`, Debian 7.3.4 `#1`, 7.4.0-rc2+ `#3` and `#2`. One boot is not enough to tie it to the commits between `#9` and `#10`; whether it repeats on the next boot of `#10` is untested. Absent on the next boot, `#12-32f07622` (same source, tuned config), 2026-11-19.
- Also on yogagpu: `i2c_hid_acpi i2c-WAC2I2A:00: device returned incorrect report (0 vs 11 expected)`, 3 times on 7.4.0-rc5 `#18-01b8b5df` (boot 0, 2026-11-30). Intermittent on every kernel since Debian 7.1.8: present on 33 of the 60 boots in the journal, absent on all 4 boots of Debian 6.12.107. Present and absent boots both occur on Debian 7.1.8, 7.2.6, 7.2.8, 7.2.15 and on the 7.4-rc2, rc3 and rc4 builds, so it does not follow a kernel version. `make loop` on 2026-11-30 exits 1 on `#18` for this line alone (`+3` against rc4 `#17-a7e87f05`, whose last boot did not have it).
- yoga9i, ten boots in a row on 2026-11-30 (`journalctl -k -b N | grep -c 'WACF2200:00: device returned incorrect report'`): `#6` 0, `#15` 3, `#17-1b4c2939` 3, `#19-52838078` 0, `#20-4e83ed55` 0 and 0, `#24-216ffe90` 0, `#28-c011a83f` 0, `#31-4c63ff42` 0, 7.4.0-rc5 `#32-f1480696` 3. It is 3 or 0, never another count, and it comes and goes between builds without a pattern in the source, so a per-boot timing or firmware state is a candidate over a kernel change (untested). The digitizer registers as touchscreen, stylus and mouse on `#32` in the same second as the errors.
- Fix: none
- Checked: `kernel-log-compare -2` on 2026-11-16 lists it as `+3` new against `#6`; the journal count is 3 on boots 0 and -1, 0 on boots -2 and -3.

### F6 — runtime-PM udev rule logs `Could not chase`

- Status: ⚠️ committed, untested
- Machine / kernel: the machine that runs `intel/udev/99-no-runtime-pm.rules`; the rule is not installed on yoga9i
- Symptom: about 40 `Could not chase sysfs attribute` lines per boot
- Cause: the rule wrote `power/control` on USB interfaces and i2c adapters, which have no such file
- Fix: `7ed46de`, `TEST=="power/control"` on each match. Install: `sudo install -m 644 intel/udev/99-no-runtime-pm.rules /etc/udev/rules.d/`
- Checked: untested. On that machine, after a reboot, `journalctl -b | grep -c 'Could not chase'` should read 0.

### F5 — NVIDIA DKMS fails under `make install`

- Status: ⚠️ committed, untested
- Machine / kernel: `gpu` and `yogagpu` (NVIDIA DKMS); yoga9i has no DKMS modules
- Symptom: the NVIDIA DKMS build fails on an empty `src`, and run-parts stops before the initramfs and GRUB hooks
- Cause: `make install` exports `KERNELRELEASE` into the postinst.d hooks, and the dkms hook inherits it
- Fix: `1c9191f`. With any module in `dkms status`, `kernel-build` installs by hand under `env -i`: copy the image, `dkms build --force` and `dkms install --force` per module, `update-initramfs`, `update-grub`. The manual steps are in `intel/docs/KERNEL-INSTALL.md` Step 4.
- Checked: untested by `kernel-build` on an NVIDIA machine. On yoga9i the path is skipped and `make install` still runs, as on 2026-11-16 (build `#19-52838078`).

### F4 — boot checks read an older build of the same release

- Status: 🟢
- Machine / kernel: yoga9i, 7.4.0-rc2-mainline+
- Symptom: build `#15` booted at 16:49 on 2026-11-14, `#16` was installed at 17:18, and the next morning's checks read `#15`, with taint 0
- Cause: a rebuild of the same release installs over the same `/boot` and `/lib/modules` paths, and suspend and resume keeps the old kernel running
- Fix: `d045c39`. `kernel-build` stamps `KBUILD_BUILD_VERSION=<n>-<8 hex>` and records the install; `kernel-boot-check` (and `make feedback`, `make loop`) refuses every other check unless `uname -r -v` matches the record.
- Checked: 2026-11-16, `kernel-boot-check` exit 0 on `#17-1b4c2939` while it was the installed build; exit 1, `NOT THE INSTALLED BUILD`, once `#19-52838078` was installed and `#17` still running.

### F3 — new build installed but not the GRUB default

- Status: 🟢
- Machine / kernel: yoga9i
- Symptom: after `make install`, the old kernel kept booting
- Cause: `GRUB_DEFAULT` names an entry by release (`gnulinux-<release>-advanced-<uuid>`)
- Fix: `12fc365`. `kernel-build` swaps the release in that id, runs `update-grub`, and restores a dated backup if the id is missing from `grub.cfg`.
- Checked: 2026-11-16, `kernel-build` printed `GRUB_DEFAULT already boots 7.4.0-rc3-mainline` for build `#19-52838078`.

### F2 — initrd 641MB from unstripped modules

- Status: 🟢
- Machine / kernel: yoga9i, `CONFIG_DEBUG_INFO=y`
- Symptom: `/lib/modules/<rel>` 1.3G and the initrd 641MB (2026-11-14)
- Cause: a plain `modules_install` keeps full DWARF in every module
- Fix: `12fc365`, `INSTALL_MOD_STRIP=1`, which keeps the `.BTF` sections
- Checked: 2026-11-16, build `#19-52838078`: `/boot/initrd.img-7.4.0-rc3-mainline` 89,868,425 bytes, `/lib/modules/7.4.0-rc3-mainline` 118M.

### F1 — 7.4-rc2: no sound card, no microphone

- Status: 🟢 fixed upstream
- Machine / kernel: yoga9i, 7.4-rc2 built with GCC 16
- Symptom: `fail to add hda routes, ret -19`, no sound card, no DMIC
- Cause: 7.4-rc2 commit `4dd10fbbeb9c` moved the ASoC runtime allocation in `soc_new_pcm_runtime()` to `devm_kzalloc_flex()`. With GCC 16 (`__builtin_counted_by_ref`) that presets `rtd->num_components` to the capacity, so no component is probed.
- Fix: upstream `d00ba321499c` "ASoC: soc-core: reset rtd->num_components after allocation", pulled 2026-11-14. No local patch.
- Checked: 2026-11-15, `arecord -l` lists `DMIC` and `DMIC16kHz` on build `#15` (`articles/kernel-agent-loop/evidence/yoga9i-boot-check.txt`).
