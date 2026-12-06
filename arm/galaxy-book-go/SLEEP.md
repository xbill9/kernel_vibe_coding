# Galaxy Book Go: battery drain in suspend

Measured 2026-12-05 and 2026-12-06 on one unit (Ugcyc's NP340XLA-KA1CA, 4 GB): velvet-os `251220-01`, Debian's 7.3.4 from trixie-backports, the release DTB (`809d87fa…`), velvet's command line, Sway. **Untested on mainline 7.4-rc and under GNOME.** Currents are the SBS gauge's, at about 7.7 V, lid closed, unplugged.

## Result

| | Battery current | Per hour |
|---|---|---|
| s2idle as it comes (3 h) | 106 mA | 2 % |
| same, with the SoC in its deepest state all night (12 h) | 97 mA | 1.9 % |
| panel power described in the DTB (`GBGO_PANEL=1`), 42 min | 26 mA | 0.5 % |
| panel power plus `fw_devlink.sync_state=timeout`, 43 min | 17 mA | 0.3 % |

Awake and idle with the screen blanked by the compositor: 278 mA before, 76 mA with `GBGO_PANEL=1`.

## Where it went: the panel

Two pins the firmware leaves driven high and no node claims:

- **TLMM 2: panel power.** Low = the panel's electronics are off: 86 mA less at the battery with the backlight already at 0. The `edp-panel` node has no `power-supply`, so the rail stays on through suspend. That is most of the drain.
- **TLMM 72: backlight enable.** Low = the backlight driver is off: 120 mA less at 72 % brightness, nothing at 0 %. The panel node has no `backlight` either, so DPMS off blanks the picture and leaves the backlight lit. Only `pwm-backlight`'s own suspend hook switches it off, during suspend.

Both are active high. Neither comes from the ACPI tables: they were found with [scripts/gbgo-gpio-probe](scripts/gbgo-gpio-probe), which pulls a pin low for a few seconds and reads the gauge.

`GBGO_PANEL=1 gbgo-dtb-patch` (fix 11) adds:

```dts
panel-regulator {
	compatible = "regulator-fixed";
	regulator-name = "lcm_3p3";
	regulator-min-microvolt = <3300000>;	/* borrowed from the Aspire 1, not measured */
	regulator-max-microvolt = <3300000>;
	gpio = <&tlmm 2 GPIO_ACTIVE_HIGH>;
	enable-active-high;
	regulator-boot-on;
};

/* backlight */		enable-gpios = <&tlmm 72 GPIO_ACTIVE_HIGH>;
/* aux-bus panel */	power-supply = <&panel_regulator>;
			backlight = <&backlight>;
```

Seen with it: the panel is still detected (`AUO B140HTN02.0`), picture and brightness keys normal, `lcm_3p3` in use, blanking takes TLMM 2 and 72 low and unblanking brings the picture back, suspend and resume work (woken by the power key), boot time unchanged. It is opt-in because it links the backlight to the panel, which fix 4 avoided on purpose.

The tree built by `GBGO_PANEL=1 gbgo-dtb-patch` followed by `gbgo-dtb-audio.py` equals the one this unit runs, apart from phandle numbers. That one was made by editing the release DTB with `fdtput`, so the booted file is not the script's own output.

## The SoC's deep state: `fw_devlink.sync_state=timeout`

`/sys/kernel/debug/qcom_stats/cxsd` and `aosd` count how often the main rail and the always-on subsystem shut down in suspend (`modprobe qcom_stats` if they are missing). With velvet's command line they stay at 0; only `ddr` counts.

- Cause: `sync_state` never reaches the two clock controllers (`100000.clock-controller`, `5090000.clock-controller`), because `1d90000.crypto` and `506a000.gmu` have no driver bound. The `hlos1_vote_mmnoc_mmu_tbu_*` GDSCs then stay on.
- Fix: `fw_devlink.sync_state=timeout` on the command line. Both controllers log `Timed out. Forcing sync_state()` about 40 s after boot, and `cxsd` and `aosd` count for the whole sleep. For a quick test without a reboot: `printf 1 > /sys/devices/platform/soc@0/100000.clock-controller/state_synced`, the same for `5090000.clock-controller` (`echo` fails, the newline is rejected).
- Worth about 9 mA (106 to 97 before the panel fix, 26 to 17 after).
- `clk_ignore_unused pd_ignore_unused` can stay. Removing them is not enough by itself, and it cost boot time here: from `Run /init` to the real root took 37 s instead of 8 s, every step about 5x slower from the line `clk: Disabling unused clocks` on. This initramfs has no `qcom-cpufreq-hw`, so the guess is that the CPUs sit at their slowest setting until it loads from the root filesystem. **Not confirmed.**

## Measuring

- [system/system-sleep/gbgo-sleep-log](system/system-sleep/gbgo-sleep-log) in `/usr/lib/systemd/system-sleep/` logs the charge before and after each sleep, the average current and what woke the laptop: `journalctl -t gbgo-sleep`. The gauge counts in 1 mAh steps, so sleep for half an hour or more.
- No RTC in the default DTB, so `rtcwake` cannot end a test sleep; someone has to press the power key.

## Other pins tried

Pulled low with the screen blanked (`gbgo-gpio-probe`), changes under about 10 mA count as nothing:

| TLMM | Effect |
|---|---|
| 8 | the USB hub and the camera disconnect and **do not come back** until a reboot; no saving while they are runtime-suspended |
| 18, 28, 29, 36, 37, 90, 94, 103 | nothing |
| 27 | maybe 15 mA, nothing visible |
| 13, 67 | not touched (camera power, PS8743 enable) |

## Not done

- The lid still does not wake the laptop.
- What is left of the 17 mA has not been split up (Wi-Fi and Bluetooth chip, hub, codec, regulators).
- Hub power as a proper reset or supply, so it could be cut in suspend.
