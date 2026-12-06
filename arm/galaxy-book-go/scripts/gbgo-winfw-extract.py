#!/usr/bin/python3
"""Copy the Book Go's drivers and firmware out of a Windows partition, from Linux:
  gbgo-winfw-extract.py [--all] [--force] <windows-partition> <out-dir>
  gbgo-winfw-extract.py /dev/disk/by-partuuid/<partuuid> /root/gbgo-driverstore

Why not just mount and cp: Windows stores most of the DriverStore "system
compressed" (WOF, XPRESS8K on this laptop). The ntfs3 driver of velvet's
6.12.42 returns WRONG DATA for such files without an error (stale disk
blocks, zeros), or an I/O error: .mbn and .sys files of the right size with
the wrong content. The ntfs driver of Debian's 7.3.4 (no ntfs3 there) refuses
them with "Operation not supported", and ntfs-3g shows them as broken links.
See FIRMWARE.md.

What this does instead:
  * Pass 1, partition mounted read-only with the kernel's driver (ntfs3, or
    ntfs where there is no ntfs3): only the list of files, their sizes and
    mtimes are taken from it. What it returns as content is hashed, for the
    cross-check below, and thrown away.
  * Pass 2, partition unmounted: every file is read with ntfscat. For a
    compressed file that is its WofCompressedData stream, decompressed chunk
    by chunk with libwim.
  * Checks: Windows binaries (.sys, .dll, .exe) carry a checksum of the whole
    file in their PE header, verified on each one that has it; every
    .mbn/.elf must start with an ELF header; a plain file must hash the same
    through the kernel and through ntfscat. If one check fails, nothing goes
    to <out-dir> (the files stay in <out-dir>.new for a look).
  * Prints how many of the compressed files the kernel got right.

Output: <out-dir>/<driver folder>/..., with the files' Windows mtimes, and
<out-dir>/SHA256SUMS.firmware for the .mbn/.elf files. Without --all only the
SoC and Samsung folders are taken (qc*7180*, *sc7180*, *galaxy*book*); --all
takes the whole FileRepository.

The Windows partition is only read. It must not be mounted anywhere else.
If it is marked for a disk check (Windows was not shut down cleanly, or the
partition was resized with ntfsresize), ntfscat refuses it; --force reads it
anyway, and the checks above still apply.
Give it by PARTUUID or UUID (lsblk -o NAME,FSTYPE,SIZE,PARTUUID), not as
/dev/sdX: the UFS LUNs change letters between boots.
Run as root. Needs ntfs-3g (ntfscat) and libwim15t64 (libwim.so.15).
"""
import ctypes
import fnmatch
import hashlib
import os
import shutil
import struct
import subprocess
import sys
import tempfile

REPO = "Windows/System32/DriverStore/FileRepository"
FOLDER_PATTERNS = ["qc*7180*", "*sc7180*", "*galaxy*book*"]
ELF_MAGIC = bytes([0x7F]) + b"ELF"
PE_MAGIC = b"PE" + bytes(2)
# WOF algorithm -> (wimlib compression type, chunk size)
ALGO = {0: (1, 4096), 1: (2, 32768), 2: (1, 8192), 3: (1, 16384)}
ALGO_NAME = {0: "XPRESS4K", 1: "LZX", 2: "XPRESS8K", 3: "XPRESS16K"}
DEV = None
FORCE = []
lib = None
_dec = {}


class NotWof(Exception):
    pass


def decompressor(algo):
    if algo not in _dec:
        ctype, block = ALGO[algo]
        d = ctypes.c_void_p()
        rc = lib.wimlib_create_decompressor(ctype, block, ctypes.byref(d))
        if rc:
            raise RuntimeError("wimlib_create_decompressor failed: %d" % rc)
        _dec[algo] = d
    return _dec[algo]


def ntfscat(path, *args):
    """A stream or attribute of a file, read from the unmounted partition; path is relative to its root."""
    r = subprocess.run(["ntfscat", "-q", *FORCE, *args, DEV, "/" + path], capture_output=True)
    if r.returncode != 0:
        raise RuntimeError("ntfscat %s failed: %s" % (" ".join(args), r.stderr.decode(errors="replace")[:200]))
    return r.stdout


def wof_read(path, size):
    """Return (content, algorithm name) of a WOF-compressed file."""
    try:
        rp = ntfscat(path, "-a", "0xc0")  # the reparse point
    except RuntimeError as e:
        raise NotWof(str(e))
    if len(rp) < 24 or struct.unpack_from("<I", rp, 0)[0] != 0x80000017:
        raise NotWof("no WOF reparse point")
    provider, = struct.unpack_from("<I", rp, 12)
    algo, = struct.unpack_from("<I", rp, 20)
    if provider != 2 or algo not in ALGO:
        raise RuntimeError("unsupported WOF provider %d / algorithm %d" % (provider, algo))
    data = ntfscat(path, "-n", "WofCompressedData")
    chunk = ALGO[algo][1]
    nchunks = (size + chunk - 1) // chunk
    # the stream starts with a table of nchunks - 1 chunk end offsets, then the chunks
    esize = 8 if size > 0xFFFFFFFF else 4
    table = (nchunks - 1) * esize if nchunks > 1 else 0
    ends = list(struct.unpack_from("<%d%s" % (nchunks - 1, "Q" if esize == 8 else "I"), data, 0)) if nchunks > 1 else []
    bounds = [0] + ends + [len(data) - table]
    dec = decompressor(algo)
    out = bytearray()
    for i in range(nchunks):
        c = data[table + bounds[i]: table + bounds[i + 1]]
        want = min(chunk, size - i * chunk)
        if len(c) == want:  # stored, not compressed
            out += c
            continue
        buf = ctypes.create_string_buffer(want)
        if lib.wimlib_decompress(c, len(c), buf, want, dec):
            raise RuntimeError("chunk %d of %d failed to decompress (%s)" % (i, nchunks, ALGO_NAME[algo]))
        out += buf.raw
    return bytes(out), ALGO_NAME[algo]


def pe_checksum_ok(data):
    """True/False if data is a PE file with a stored checksum, None if it is not one."""
    if len(data) < 0x200 or data[:2] != b"MZ":
        return None
    lfanew, = struct.unpack_from("<I", data, 0x3C)
    if lfanew + 92 > len(data) or data[lfanew:lfanew + 4] != PE_MAGIC:
        return None
    pos = lfanew + 24 + 64
    stored, = struct.unpack_from("<I", data, pos)
    if stored == 0:
        return None
    padded = data[:pos] + bytes(4) + data[pos + 4:]
    if len(padded) % 2:
        padded += bytes(1)
    total = sum(struct.unpack("<%dH" % (len(padded) // 2), padded))
    while total >> 16:
        total = (total & 0xFFFF) + (total >> 16)
    return (total + len(data)) & 0xFFFFFFFF == stored


def mounted_at(dev):
    real = os.path.realpath(dev)
    with open("/proc/mounts") as f:
        return [l.split()[1] for l in f if l.startswith("/") and os.path.realpath(l.split()[0]) == real]


def main():
    global DEV, lib
    args = sys.argv[1:]
    if "-h" in args or "--help" in args:
        print(__doc__.strip())
        return 0
    everything = "--all" in args
    if "--force" in args:
        FORCE.append("-f")
    args = [a for a in args if a not in ("--all", "--force")]
    if len(args) != 2:
        print(__doc__.strip(), file=sys.stderr)
        return 1
    DEV, dst = args[0], args[1].rstrip("/")
    where = mounted_at(DEV)
    if where:
        print("%s is mounted at %s: unmount it first" % (DEV, ", ".join(where)), file=sys.stderr)
        return 1
    r = subprocess.run(["ntfsinfo", "-m", *FORCE, DEV], capture_output=True)
    if r.returncode != 0:
        print("ntfs-3g's tools refuse %s:" % DEV, r.stderr.decode(errors="replace").strip(), sep=chr(10), file=sys.stderr)
        if b"scheduled for check" in r.stderr:
            print("--force reads it anyway", file=sys.stderr)
        return 1
    lib = ctypes.CDLL("libwim.so.15")
    lib.wimlib_create_decompressor.argtypes = [ctypes.c_int, ctypes.c_size_t, ctypes.POINTER(ctypes.c_void_p)]
    lib.wimlib_decompress.argtypes = [ctypes.c_char_p, ctypes.c_size_t, ctypes.c_char_p, ctypes.c_size_t,
                                      ctypes.c_void_p]
    tmp = dst + ".new"
    shutil.rmtree(tmp, ignore_errors=True)
    stats, failed, sums, todo, mtimes = {}, [], {}, [], {}
    pe = {"ok": 0, "bad": 0}
    kern = {"right": 0, "wrong": 0, "unreadable": 0}
    count = [0]

    def store(rel, data, how):
        out = os.path.join(tmp, os.path.relpath(rel, REPO))
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "wb") as f:
            f.write(data)
        os.utime(out, (mtimes[rel], mtimes[rel]))
        stats[how] = stats.get(how, 0) + 1
        count[0] += 1
        check = pe_checksum_ok(data)
        if check is True:
            pe["ok"] += 1
        elif check is False:
            pe["bad"] += 1
            failed.append("%s: PE checksum is wrong (%s)" % (rel, how))
        if rel.lower().endswith((".mbn", ".elf")):
            if data[:4] == ELF_MAGIC:
                sums[os.path.relpath(out, tmp)] = hashlib.sha256(data).hexdigest()
            else:
                failed.append("%s: does not start with an ELF header (%s)" % (rel, how))

    # Pass 1: mounted. Names, sizes and mtimes; the content the kernel returns is only hashed.
    # -i: no mount helper, so "ntfs" is the kernel's driver and not ntfs-3g
    mnt = tempfile.mkdtemp(prefix="gbgo-win-", dir="/run")
    fstype = None
    for t in "ntfs3", "ntfs":
        if subprocess.run(["mount", "-i", "-t", t, "-o", "ro", DEV, mnt], capture_output=True).returncode == 0:
            fstype = t
            break
    if not fstype:
        os.rmdir(mnt)
        print("cannot mount %s read-only with the kernel's ntfs3 or ntfs driver" % DEV, file=sys.stderr)
        return 1
    try:
        repo = os.path.join(mnt, REPO)
        for folder in sorted(os.listdir(repo)):
            if not everything and not any(fnmatch.fnmatch(folder.lower(), p) for p in FOLDER_PATTERNS):
                continue
            for root, dirs, files in os.walk(os.path.join(repo, folder)):
                dirs.sort()
                for name in sorted(files):
                    full = os.path.join(root, name)
                    rel = os.path.relpath(full, mnt)
                    st = os.stat(full)
                    mtimes[rel] = st.st_mtime
                    ksum = None
                    try:
                        h, n = hashlib.sha256(), 0
                        with open(full, "rb") as f:
                            for block in iter(lambda: f.read(1 << 20), b""):
                                h.update(block)
                                n += len(block)
                        if n == st.st_size:
                            ksum = h.hexdigest()
                    except OSError:
                        pass
                    todo.append((rel, st.st_size, ksum))
    finally:
        subprocess.run(["umount", mnt])
        os.rmdir(mnt)

    # Pass 2: unmounted, ntfscat reads the partition itself.
    for rel, size, ksum in todo:
        try:
            try:
                data, algo = wof_read(rel, size)
                kern["unreadable" if ksum is None else "right" if ksum == hashlib.sha256(data).hexdigest() else "wrong"] += 1
                store(rel, data, "decompressed " + algo)
            except NotWof:
                data = ntfscat(rel)
                if len(data) != size:
                    raise RuntimeError("ntfscat returned %d of %d bytes" % (len(data), size))
                if ksum is not None and ksum != hashlib.sha256(data).hexdigest():
                    raise RuntimeError("plain file, but the kernel and ntfscat read different content")
                store(rel, data, "plain file" if ksum is not None else "plain file the kernel could not read")
        except (RuntimeError, OSError, struct.error) as e:
            failed.append("%s: %s" % (rel, e))

    os.makedirs(tmp, exist_ok=True)
    with open(os.path.join(tmp, "SHA256SUMS.firmware"), "w") as f:
        for k, v in sorted(sums.items()):
            f.write(v + "  " + k + chr(10))
    print("copied %d files: %s" % (count[0], ", ".join("%s %d" % kv for kv in sorted(stats.items()))))
    print("PE checksums verified: %d ok, %d wrong" % (pe["ok"], pe["bad"]))
    print(".mbn/.elf files with a valid ELF header: %d" % len(sums))
    print("the %s driver of kernel %s on the %d compressed files: %d right, %d wrong data, %d unreadable"
          % (fstype, os.uname().release, sum(kern.values()), kern["right"], kern["wrong"], kern["unreadable"]))
    for line in failed[:30]:
        print("FAILED " + line)
    print("failures: %d" % len(failed))
    if count[0] and not failed and pe["ok"] >= 5:
        old = dst + ".old"
        shutil.rmtree(old, ignore_errors=True)
        if os.path.exists(dst):
            os.rename(dst, old)
        os.rename(tmp, dst)
        shutil.rmtree(old, ignore_errors=True)
        print("RESULT: OK -> %s" % dst)
        return 0
    print("RESULT: INCOMPLETE, left in %s" % tmp)
    return 1


if __name__ == "__main__":
    sys.exit(main())
