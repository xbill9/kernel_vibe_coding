# Galaxy Book Go firmware

Status 2026-10-11 11:50: **Wi-Fi, GPU acceleration and video decode/encode work** with Samsung's own firmware. The audio DSP doesn't (wrong reserved memory in the DTB). Bluetooth works with `firmware-atheros` plus an address service, see [DEBIAN.md](DEBIAN.md#bluetooth-fixed-1203).

## Source

Debian doesn't ship Samsung-signed sc7180 firmware. The files come from a Book Go's Windows `DriverStore\FileRepository`, harvested onto the PNY Win11 stick (`GBGo-Drivers/`, see [win11-stick/README.md](win11-stick/README.md)). The stick was mounted read-only. Several driver versions sit side by side; the newest of each was taken:

| File | Driver folder | Version | sha256 |
|---|---|---|---|
| `qcdxkmsuc7180.mbn` | `qcdx7180.inf_arm64_49745b7d6ae686e6` | 27.20.0910, 2022-04-05 | `ab040159aee7ab7e…` |
| `qcvss7180.mbn` | same | same | `280ed4a092017770…` |
| `qcmpss7180_nm.mbn` | `qcsubsys_ext_mpss7180.inf_arm64_e782b05b88d201c7` | 1.0.0800.8, 2022-09-29 | `a4016412a5071a95…` |
| `wlanmdsp.mbn` | `qcwlan7180.inf_arm64_c95a2a1e36575e8e` | 1.0.0970, 2023-03-17 | `7688eea1c1371528…` |
| `qcadsp7180.mbn` | `qcsubsys_ext_adsp7180.inf_arm64_aa5edc10eae1a672` | 1.0.0750.3, 2023-03-13 | `d795ab4f25f3e477…` |

Older copies on the stick: `qcdx7180` 27.20.0800 (2021-07-07; zap `871fc5df934adf59…`, vss `17465758e211ee91…`), `qcwlan7180` 1.0.0800 (`360a134e9a954895…`) and 1.0.0910 (`26bc1c6a2e46f398…`). Also there and unused: `qcmpss7180_BTU.mbn` (64 MB), `qccdsp7180.mbn` (no cdsp node in the DTB), `ipa_fws.elf` (IPA is disabled in the DTB; this is the Wi-Fi-only model), HDCP/PlayReady trustlets.

Proprietary: kept in `galaxy-book-go/firmware-local/` (git-ignored) and `/root/gbgo-fw-staging/` on the laptop, never in this repo.

## Reading the DriverStore from Linux

Seen on one unit (Ugcyc's NP340XLA-KA1CA), Windows on the internal UFS (4096-byte sectors), last run 2026-12-06. **Untested on mainline 7.4-rc.**

Windows keeps most of the DriverStore "system compressed" (WOF, XPRESS8K here): 723 of the 811 files in the SoC and Samsung folders, 1513 of the 2018 in the whole `FileRepository`. What Linux made of those files:

| Reader | Compressed files |
|---|---|
| `ntfs3`, velvet's 6.12.42 | **wrong data without an error** after the first 8 KiB (stale disk blocks, zeros), sometimes an I/O error. Sizes are right, so a copy looks fine |
| `ntfs`, Debian's 7.3.4+deb13 (`CONFIG_NTFS_FS_WOF_COMPRESSION` not set; no `ntfs3` in that kernel) | `Operation not supported` on all 1513 |
| ntfs-3g 2022.10.3, Debian 13 (no system-compression plugin) | broken symlinks: `unsupported reparse tag 0x80000017` |

So a `cp -a` of the DriverStore can give `.mbn` and `.sys` files with the right names and sizes and the wrong content. The five files in the table above are not affected: this unit's Windows partition gives the same five hashes, and the older `qcwlan7180` ones (`360a134e9a954895…`, `26bc1c6a2e46f398…`).

[scripts/gbgo-winfw-extract.py](scripts/gbgo-winfw-extract.py) takes only names, sizes and mtimes from the kernel. It reads every file with `ntfscat` from the unmounted partition, and for a compressed file decompresses the `WofCompressedData` stream with libwim (`ntfs-3g`, `libwim15t64`). Nothing is written to the Windows partition.

```
# gbgo-winfw-extract.py --force /dev/disk/by-partuuid/<partuuid> /root/gbgo-fw
copied 811 files: decompressed XPRESS8K 723, plain file 88
PE checksums verified: 187 ok, 0 wrong
.mbn/.elf files with a valid ELF header: 29
the ntfs driver of kernel 7.3.4+deb13-arm64 on the 723 compressed files: 0 right, 0 wrong data, 723 unreadable
failures: 0
RESULT: OK -> /root/gbgo-fw
```

- Checks: the checksum in the PE header of each `.sys`/`.dll`/`.exe` that has one, an ELF header on each `.mbn`/`.elf`, and the same hash through the kernel and through `ntfscat` for each plain file. One failure and nothing reaches the output directory.
- The last line but two is the kernel's score on the compressed files: a quick test of any kernel.
- `SHA256SUMS.firmware` in the output lists the `.mbn`/`.elf` files, to compare with the table above.
- `--all` takes the whole `FileRepository` (569 driver folders, 831 MB, 628 PE checksums, 104 s here) instead of the `qc*7180*`, `*sc7180*` and `*galaxy*book*` folders (44 s).
- `--force` is needed when the partition is marked for a disk check: after an unclean Windows shutdown, and after `ntfsresize`, which sets the mark on purpose. That was the case here (resized, Windows not started since).
- The result on 7.3.4 is byte for byte what the first version of the script gave under 6.12.42.
- **Untested:** the other WOF algorithms (XPRESS4K, XPRESS16K, LZX; only XPRESS8K occurs here), files over 4 GiB, a hibernated Windows, a partition on a 512-byte-sector disk.

## What the GPU needs

Kernel 6.12's `msm` uses `a630_sqe.fw` + `a630_gmu.bin` for the Adreno 618 (both in `firmware-qcom-soc`) and the zap shader from the DTB. **There is no `a618_gmu.bin`**; the 2026-10-11 audit guessed wrong. With the zap shader: `/sys/class/devfreq/5000000.gpu` exists (`simple_ondemand`, 180 MHz idle), no `gpu hw init failed`, and gnome-shell maps `libgallium` instead of software rendering.

## How it was tested (no boot loops)

The C630 lesson: one bad firmware file (IPA) reset the SoC on every boot. So nothing went into `/usr/lib/firmware` before it had run once.

1. Staged in `/root/gbgo-fw-staging/`. `/sys/module/firmware_class/parameters/path` pointed there **for the running boot only**; journal flushed and `fsfreeze` before each step.
2. Audio DSP: `echo start > …/remoteproc1/state` → `segment outside memory range`, `Boot failed: -22`. No crash. See below.
3. Modem DSP: up, `ath10k_snoc` reports `WLAN.HL.3.2.2.c10-00767` (2023-02-09), `wlan0` associated with the saved network.
4. Venus: bind → `qcom-venus-decoder`, `qcom-venus-encoder`.
5. Zap shader: `msm` stops retrying GPU init within a boot, so it was tested with a **one-time GRUB entry** (`gbgo-fwtest-<kver>`, `firmware_class.path=/usr/lib/firmware-gbgo-test`, via `grub-reboot`). A hang would have fallen back to the default without it. It booted; GPU up.
6. Then installed for good with [scripts/gbgo-firmware](scripts/gbgo-firmware) (`/usr/local/sbin/`): `install`, `promote` (test → real path, removes the test entry), `rollback`.

Installed: `/usr/lib/firmware/qcom/sc7180/samsung/galaxy-book-go/{qcdxkmsuc7180,qcmpss7180_nm,qcvss7180,wlanmdsp}.mbn`. Verified across a reboot of the default entry: `running`, no failed units, GPU, venus, `wlan0`.

## `wlanmdsp.mbn` is needed

The modem fetches it from `tqftpserv` (QRTR TFTP). `tqftpserv` also looks in `firmware_class.path`, which is why Wi-Fi worked during the staging test even though the file wasn't installed. Without it: modem `running`, no `qmi chip_id`, no `wlan0`. The `invalid path /readonly/vendor/firmware…/wlanmdsp.mbn, rejecting` lines are the modem's first guesses and are harmless.

## Boot race: modem vs `tqftpserv`

The modem powers up a few ms after `rmtfs`/`tqftpserv` start. When it asks for `wlanmdsp.mbn` before `tqftpserv` answers, the WLAN start stalls and **the modem's watchdog crashes it after 40 s** (`DOG detects stalled initialization`). The kernel's recovery restarts it, and the second try works: Wi-Fi after ~60 s. Other boots win the race (Wi-Fi at 17 s).

[scripts/gbgo-wifi-kick](scripts/gbgo-wifi-kick) + [system/gbgo-wifi-kick.service](system/gbgo-wifi-kick.service) (`After=rmtfs tqftpserv`): if `wlan0` hasn't appeared 10 s after the services, restart the modem. The restart itself was tested live; **the service has not yet had to fire during a real boot** (the one verified boot won the race and it logged `wlan0 present`).

2026-11-14: two faults kept this from working.

- **`tqftpserv` started at ~97 s on every boot.** `tqftpserv` 1.2-1 ships `tqftpserv-populate-readwrite.service` (`Before=tqftpserv.service`), which `Requires=` `/dev/disk/by-partlabel/persist`. The Book Go has no partition by that name, so systemd waits out its 90 s device timeout first. Masked (`systemctl mask tqftpserv-populate-readwrite.service`). Expected: `tqftpserv` starts with `rmtfs` at ~10 s. **Not yet verified across a reboot.**
- **`gbgo-wifi-kick` could not find the modem.** It matched `/sys/class/remoteproc/*/name` against `4080000.remoteproc`; on 7.3.4 and 7.4.0-rc2 that file reads `modem`. Under 7.4.0-rc2 it logged `no remoteproc 4080000.remoteproc` and exited 1, and that boot had no built-in Wi-Fi for 2.5 h (the modem never crashed, so it never retried). It now matches the remoteproc's device, and it checks `18800000.wifi` only: a USB Wi-Fi adapter used to satisfy it (7.3.4, 14:19 boot: `Wi-Fi present (wlxc83a35c254cc)` while the built-in Wi-Fi was still down). Tested live with Wi-Fi up: `Wi-Fi present (wld0)`, exit 0; the device lookup finds `remoteproc0`.

## Audio DSP: wrong reserved memory

2026-10-12: a DTB with the region grown to cover Samsung's layout is armed for a one-time boot; `qcadsp7180.mbn` is now installed. See [DEBIAN.md](DEBIAN.md#audio-test-boot-armed-2026-10-12-1251).

| | Firmware loads at | DTB reserves |
|---|---|---|
| ADSP | `0x90b00000`–`0x93900000` | `adsp@8e400000`, size `0x2800000` (to `0x90c00000`) |
| MPSS | `0x86000000`–`0x88000000` | `mpss@86000000`, size `0x2000000`: matches |

The draft DTB took the Aspire 1's layout. Samsung's ADSP region ends exactly where `wlan@93900000` begins, so the fix is likely `adsp@90b00000` size `0x2e00000`. **Not done:** it needs a DTB change and a reboot, and audio also needs a sound node the DTB doesn't have. `qcadsp7180.mbn` stays out of `/usr/lib/firmware` until then.

## Undo

`sudo gbgo-firmware rollback` moves the files to `/root/gbgo-fw-rollback-<time>/`; `sudo systemctl disable gbgo-wifi-kick`. Reboot.
