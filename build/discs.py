#!/usr/bin/env python3
"""Install the retail game from your own disc image and patch, and check it.

  build/discs.py install <outdir> [file ...]
  build/discs.py verify  <outdir>
  build/discs.py find    [file ...]
  build/discs.py scan    [file ...]

The retail game is Die Hard: Nakatomi Plaza (USA) with the English 1.04
patch over it. No part of it is in this repository.
build/retail-files.txt is the list of its files: for each file, its size,
its SHA-256, and where its bytes are, on the disc or in the patch. This
script uses that list and nothing else to install the game, as the setup
and the patch do. It runs neither of them.

The files are the ones you give on the command line. If you give no files,
the script looks in $DIEHARDSRC_ISOS, or else in isos/ at the root of the
repository. The disc image can be:

  .7z    the redump archive, which holds the .bin and the .cue (it is read
         in place; nothing is unpacked to the disk)
  .zip   a zip that holds the .bin and the .cue (also read in place)
  .cue   a cue sheet: the .bin it names is used
  .bin   a raw image, 2352-byte sectors (the redump dump; the disc is
         MODE2, XA form 1)
  .iso   a plain image, 2048-byte sectors

The disc is recognised by the volume label and the volume size of its file
system. The image must also be one of the known-good dumps in
isos/SHA256SUMS (the archive, or the .bin and the .cue in it or beside it,
or the .iso made from the .bin): `install` hashes it and stops if it is
not. DIEHARDSRC_IMAGE_CHECK=0 skips that check; then the install is correct
only if every file matches the list, which is always checked.

The patch is the zip that Sierra released, dhnp104en.zip ("Die Hard:
Nakatomi Plaza 1.04", 2,192,345 bytes). Any zip that holds its five files
is good (ModDB's copy, for example): each file that the install takes from
it is checked against the list.

What the setup installs (its Wise script, in SETUP.EXE on the disc):

  SETUP.EXE is a Wise installer. After its PE image come raw deflate
  streams, each followed by the CRC-32 of its data: Wise's own files, the
  installation script, then the files that the script installs. An
  "install file" operation of the script gives the file's stream (start
  and end, from the start of the file data), its size, its CRC-32 and its
  destination. The install takes the files whose destination is
  %MAINDIR%\\ (the game directory). The script also copies Nakatomi2.rez
  from the disc and makes an empty Save folder. The rez repository's
  tools/wiseextract.py reads the same format.

What the patch does: its five files go into the game directory. They are
a new engine (lithtech.exe, over Lithtech.exe), a new launcher
(Nakatomi.exe), a new SoundMAX.dll, a new readme.txt and Nakatomi3.rez
(new CSHELL.dll and OBJECT.lto, and one script), which the new launcher
puts last in the engine's rez list. A file that the patch replaces keeps
the name that setup gave it (Lithtech.exe), as on Windows.

`install` writes the game into <outdir> (the build uses
out/retail/diehard-usa-1.04/). A file that is already correct stays. Each
file is written to <name>.part, checked, and then renamed. At the end the
script writes <outdir>/MANIFEST.txt (each file and where it came from) and
<outdir>/.retail-files, a copy of the list that it installed. `verify`
checks every file of <outdir> against the list: all the files must be
there, with the correct size and SHA-256, and there must be no others.
Exit status 0 if they are, 1 if not. `find` shows which file is the disc
and which is the patch.

Exit status 3 if the disc image or the patch is missing or the image is not
a known-good dump: the message tells you what to supply.
"""
import hashlib
import os
import re
import struct
import sys
import zipfile
import zlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sevenzip  # noqa: E402

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIST = os.path.join(REPO, "build", "retail-files.txt")
SUMS = os.path.join(REPO, "isos", "SHA256SUMS")
SECTOR = 2048
RAW_SECTOR = 2352
RAW_HEAD = {1: 16, 2: 24}                   # sync (12) + header (4), and in MODE2
                                            # (XA form 1) a subheader (8)
SYNC = b"\x00" + b"\xff" * 10 + b"\x00"
CHUNK = 1 << 20
EXTS = (".7z", ".zip", ".cue", ".bin", ".iso")   # the order they are looked at in
DISC = "dh"                                 # the disc's id in the list
PATCH = "p104"                              # the patch's id in the list
RELEASE = "diehard-usa-1.04"
ENV = "DIEHARDSRC_ISOS"


class Disc:
    """The disc image of the list ("D")."""
    def __init__(self, ident, label, blocks, size, sha, name):
        self.id, self.label, self.blocks = ident, label, blocks
        self.size, self.sha, self.name = size, sha, name


class Patch:
    """The patch of the list ("P"): its id, its name, and the members that
    identify it."""
    def __init__(self, ident, name, members):
        self.id, self.name, self.members = ident, name, members


class File:
    """One file of the install ("F"), and its way ("W": kind, where)."""
    def __init__(self, path, size, sha):
        self.path, self.size, self.sha = path, size, sha
        self.kind, self.where = None, []


class List:
    def __init__(self, path=LIST):
        self.discs, self.patches, self.files, self.dirs = {}, {}, [], []
        for line in open(path, encoding="utf-8"):
            line = line.rstrip("\n")
            if not line or line.startswith("#"):
                continue
            f = line.split("\t")
            if f[0] == "D":
                self.discs[f[1]] = Disc(f[1], f[2], int(f[3]), int(f[4]), f[5], f[6])
            elif f[0] == "P":
                self.patches[f[1]] = Patch(f[1], f[2], f[3].split(" "))
            elif f[0] == "F":
                self.files.append(File(f[1], int(f[2]), f[3]))
            elif f[0] == "W":
                self.files[-1].kind = f[1]
                if f[1] == "zip":
                    ident, member = f[2].split(":", 1)
                    self.files[-1].where = [(ident, member)]
                else:
                    for r in f[2].split():
                        ident, off, n = r.split(":")
                        self.files[-1].where.append((ident, int(off), int(n)))
            elif f[0] == "M":
                self.dirs.append(f[1])
            else:
                sys.exit(f"discs.py: {path}: an unknown line: {line[:60]}")


# --- disc images ------------------------------------------------------------

def cue_bin(path):
    """The .bin a cue sheet names (one MODE1 data track)."""
    text = open(path, encoding="latin-1").read()
    return os.path.join(os.path.dirname(path), cue_file(text))


def cue_file(text):
    m = re.search(r'^\s*FILE\s+"([^"]+)"', text, re.M | re.I)
    if not m or not re.search(r"TRACK\s+01\s+MODE[12]/(2352|2048)", text, re.I):
        raise ValueError("not a cue sheet of one data track")
    return m.group(1)


class ZipArchive:
    """A zip that holds the disc image, with the interface of
    sevenzip.Archive that Image uses (names, read)."""
    def __init__(self, path):
        self.z = zipfile.ZipFile(path)

    def names(self):
        return [(i.filename, i.file_size) for i in self.z.infolist() if not i.is_dir()]

    def read(self, name):
        with self.z.open(name) as f:
            for b in iter(lambda: f.read(CHUNK), b""):
                yield b


class Image:
    """The 2048-byte user data of a disc image, read from any of the
    accepted formats. Reads that go forward are cheap in all of them; an
    archive starts to decompress again for a read that goes back."""

    def __init__(self, path):
        self.path, self.label = path, os.path.basename(path)
        self.archive = self.member = self.stream = self.f = None
        src = path
        low = path.lower()
        if low.endswith(".cue"):
            src = cue_bin(path)
        if low.endswith((".7z", ".zip")):
            self.archive = sevenzip.Archive(path) if low.endswith(".7z") else ZipArchive(path)
            bins = [(n, s) for n, s in self.archive.names()
                    if n.lower().endswith((".bin", ".iso"))]
            if len(bins) != 1:
                raise ValueError("not one .bin or .iso in the archive")
            self.member, self.length = bins[0]
        else:
            self.f = open(src, "rb")
            self.length = os.path.getsize(src)
        self.pos, self.buf, self.tail = 0, b"", None
        self._rewind()
        head = self._read(16)
        self.raw = head[:len(SYNC)] == SYNC and self.length % RAW_SECTOR == 0
        if self.raw:
            if head[15] not in RAW_HEAD:
                raise ValueError(f"a data track of mode {head[15]}")
            self.head = RAW_HEAD[head[15]]
        self._rewind()

    def _rewind(self):
        if self.archive:
            self.stream = self.archive.read(self.member)
            self.buf = b""
        else:
            self.f.seek(0)
        self.pos = 0

    def _seek(self, raw_off):
        if raw_off < self.pos:
            self._rewind()
        if self.archive:
            while self.pos < raw_off:      # forward: read and drop
                if not self.buf:
                    self.buf = next(self.stream, b"")
                    if not self.buf:
                        raise EOFError
                n = min(len(self.buf), raw_off - self.pos)
                self.buf = self.buf[n:]
                self.pos += n
        else:
            self.f.seek(raw_off)
            self.pos = raw_off

    def _read(self, n):
        if not self.archive:
            b = self.f.read(n)
            self.pos += len(b)
            return b
        out = []
        while n:
            if not self.buf:
                self.buf = next(self.stream, b"")
                if not self.buf:
                    break
            piece, self.buf = self.buf[:n], self.buf[n:]
            out.append(piece)
            n -= len(piece)
            self.pos += len(piece)
        return b"".join(out)

    def chunks(self, off, n):
        """The user data bytes off .. off + n, in chunks."""
        if not self.raw:
            self._seek(off)
            while n:
                b = self._read(min(CHUNK, n))
                if not b:
                    raise EOFError
                n -= len(b)
                yield b
            return
        sec, within = divmod(off, SECTOR)
        per = CHUNK // SECTOR
        while n:
            if self.tail and self.tail[0] == sec:
                # the last sector read before: consecutive files share
                # sectors, and going back to it would make an archive
                # decompress again from its start
                data = self.tail[1]
            else:
                count = min(per, (within + n + SECTOR - 1) // SECTOR)
                self._seek(sec * RAW_SECTOR)
                buf = self._read(RAW_SECTOR * count)
                if len(buf) < RAW_SECTOR:
                    raise EOFError
                buf = buf[:len(buf) - len(buf) % RAW_SECTOR]
                data = b"".join(buf[i + self.head:i + self.head + SECTOR]
                                for i in range(0, len(buf), RAW_SECTOR))
                self.tail = (sec + len(data) // SECTOR - 1, data[-SECTOR:])
            sec += len(data) // SECTOR
            piece = data[within:within + n]
            within = 0
            n -= len(piece)
            yield piece

    def read(self, off, n):
        return b"".join(self.chunks(off, n))

    def volume(self):
        """(volume label, volume size in blocks) of its ISO 9660 file system."""
        pvd = self.read(16 * SECTOR, SECTOR)
        if pvd[1:6] != b"CD001" or pvd[0] != 1:
            return None
        return pvd[40:72].decode("ascii", "replace").rstrip(), struct.unpack_from("<I", pvd, 80)[0]

    def hashes(self):
        """[(name, SHA-256)] of what the image is: the archive, else each
        file it is made of (the .cue and its .bin, or one file)."""
        if self.path.lower().endswith(".cue"):
            return [(os.path.basename(p), sha256_file(p)) for p in (self.path, cue_bin(self.path))]
        return [(os.path.basename(self.path), sha256_file(self.path))]

    def member_hashes(self):
        """[(name, SHA-256)] of the files in an archive (the .bin and .cue)."""
        out = []
        for n, _size in self.archive.names():
            h = hashlib.sha256()
            for b in self.archive.read(n):
                h.update(b)
            out.append((n, h.hexdigest()))
        return out


def stream_chunks(gen):
    """One raw deflate stream (a file of the Wise installer), inflated."""
    z = zlib.decompressobj(-15)
    for b in gen:
        out = z.decompress(b)
        if out:
            yield out
        if z.eof:
            break
    tail = z.flush()
    if tail:
        yield tail
    if not z.eof:
        raise EOFError


# --- the patch ----------------------------------------------------------------

class PatchZip:
    """The patch: a zip with its files, at the top or in one folder."""
    def __init__(self, path):
        self.path = path
        self.z = zipfile.ZipFile(path)
        self.by = {}
        for i in self.z.infolist():
            if not i.is_dir():
                self.by.setdefault(i.filename.replace("\\", "/").rsplit("/", 1)[-1].lower(), i)

    def has(self, members):
        return all(m.lower() in self.by for m in members)

    def chunks(self, member):
        with self.z.open(self.by[member.lower()]) as f:
            for b in iter(lambda: f.read(CHUNK), b""):
                yield b


def file_data(found, f):
    if f.kind == "zip":
        ident, member = f.where[0]
        return found[ident].chunks(member)
    gen = (b for ident, off, n in f.where for b in found[ident].chunks(off, n))
    return gen if f.kind == "copy" else stream_chunks(gen)


# --- finding the disc and the patch -------------------------------------------

def candidates(args):
    """The files to look at: the arguments, or the files in $DIEHARDSRC_ISOS
    or isos/ (and the directories given)."""
    if args:
        out = []
        for a in args:
            out += candidates_in(a) if os.path.isdir(a) else [a]
        return out
    return candidates_in(os.environ.get(ENV) or os.path.join(REPO, "isos"))


def candidates_in(d):
    if not os.path.isdir(d):
        return []
    order = {e: i for i, e in enumerate(EXTS)}
    names = [n for n in os.listdir(d) if os.path.splitext(n)[1].lower() in order]
    names.sort(key=lambda n: (order[os.path.splitext(n)[1].lower()], n))
    return [os.path.join(d, n) for n in names]


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(CHUNK), b""):
            h.update(b)
    return h.hexdigest()


def known_sums():
    """{SHA-256: name} of the known-good dumps (isos/SHA256SUMS)."""
    sums = {}
    if os.path.isfile(SUMS):
        for line in open(SUMS, encoding="utf-8"):
            m = re.match(r"([0-9a-f]{64}) [ *](.+)$", line.strip())
            if m:
                sums[m.group(1)] = m.group(2)
    return sums


def check_image(img, sums, say):
    """None if the image is a known-good dump, or else the reason. An
    archive that is not itself in the list is good if every file in it is
    (that takes one pass through the archive)."""
    bad = None
    for name, h in img.hashes():
        if h not in sums:
            bad = f"{name} (SHA-256 {h}) is not in isos/SHA256SUMS"
            break
        say(f"      {name}: SHA-256 OK ({sums[h]})")
    if bad is None or not img.archive:
        return bad
    say(f"      {os.path.basename(img.path)}: not in isos/SHA256SUMS; checking the files in it")
    for name, h in img.member_hashes():
        if h not in sums:
            return f"{name} in {os.path.basename(img.path)} (SHA-256 {h}) is not in isos/SHA256SUMS"
        say(f"      {name}: SHA-256 OK ({sums[h]})")
    return None


def identify(lst, paths, quiet=False, check=False):
    """({id: image or patch} of the disc and the patch among `paths`, the
    first found for each; {id: reason} of a disc found that is not a
    known-good dump)."""
    say = (lambda s: None) if quiet else print
    found, bad, seen = {}, {}, set()
    sums = known_sums() if check else None
    want = set(lst.discs) | set(lst.patches)
    for p in paths:
        if want <= set(found):
            break
        try:
            real = os.path.realpath(cue_bin(p) if p.lower().endswith(".cue") else p)
        except (OSError, ValueError):
            real = p
        if real in seen:
            continue
        seen.add(real)
        if p.lower().endswith(".zip"):
            try:
                pz = PatchZip(p)
            except (OSError, zipfile.BadZipFile) as e:
                say(f"   {os.path.basename(p)}: not read ({e})")
                continue
            hit = [pa for pa in lst.patches.values() if pa.id not in found and pz.has(pa.members)]
            if hit:
                say(f"   {os.path.basename(p)}: {hit[0].name}")
                found[hit[0].id] = pz
                continue
        try:
            img = Image(p)
            vol = img.volume()
        except (OSError, ValueError, EOFError, KeyError, zipfile.BadZipFile) as e:
            say(f"   {os.path.basename(p)}: not read ({e})")
            continue
        for i, d in lst.discs.items():
            if i not in found and vol == (d.label, d.blocks):
                say(f"   {os.path.basename(p)}: {d.name}")
                why = check_image(img, sums, say) if check else None
                if why:
                    bad[i] = why
                    say(f"      {why}")
                    break
                bad.pop(i, None)
                found[i] = img
                break
        else:
            say(f"   {os.path.basename(p)}: not the disc or the patch of this release")
    return found, bad


def missing_message(lst, found, bad):
    lines = ["error: the retail game's disc image or patch is missing, or the image is not a known-good dump."]
    for i, d in lst.discs.items():
        if i in found:
            continue
        if i in bad:
            lines.append(f"  {d.name}: {bad[i]}")
        else:
            lines.append(f"  {d.name} (volume label \"{d.label}\", {d.blocks} blocks): not found")
    for i, pa in lst.patches.items():
        if i not in found:
            lines.append(f"  {pa.name}: not found (a zip that holds {', '.join(pa.members)})")
    lines += [
        "Put your image of the disc (the redump .7z, its .bin with its .cue, or a .iso",
        "of it) and the 1.04 patch (dhnp104en.zip) in isos/ at the root of the repository",
        f"(a hard link is good: ln <file> isos/), or set {ENV}=<directory>.",
        "isos/SHA256SUMS lists the known-good files. DIEHARDSRC_IMAGE_CHECK=0 accepts",
        "another image whose files are correct. See docs/BUILDING.md, \"What you need\".",
    ]
    return "\n".join(lines)


# --- install and verify -----------------------------------------------------

def correct(path, f):
    return os.path.isfile(path) and os.path.getsize(path) == f.size and \
        sha256_file(path) == f.sha


def origin_of(lst, f):
    if f.kind == "zip":
        return f"{lst.patches[f.where[0][0]].name}[{f.where[0][1]}]"
    return lst.discs[f.where[0][0]].name


def install(outdir, args):
    lst = List()
    check = os.environ.get("DIEHARDSRC_IMAGE_CHECK", "1") != "0"
    found, bad = identify(lst, candidates(args), check=check)
    if any(i not in found for i in list(lst.discs) + list(lst.patches)):
        print(missing_message(lst, found, bad), file=sys.stderr)
        return 3
    os.makedirs(outdir, exist_ok=True)
    stamp = os.path.join(outdir, ".retail-files")
    if os.path.exists(stamp):
        os.unlink(stamp)                   # not whole until the end
    written = kept = 0
    # in the order of their data: one pass forward through the image
    files = sorted(lst.files, key=lambda f: (f.kind == "zip", f.where[0][1:]))
    origin = {}
    for f in files:
        origin[f.path] = origin_of(lst, f)
        dest = os.path.join(outdir, f.path)
        if correct(dest, f):
            kept += 1
            continue
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        part = dest + ".part"
        h, size = hashlib.sha256(), 0
        try:
            with open(part, "wb") as out:
                for b in file_data(found, f):
                    h.update(b)
                    size += len(b)
                    out.write(b)
        except (EOFError, ValueError, zlib.error, zipfile.BadZipFile) as e:
            os.unlink(part)
            print(f"error: {f.path}: cannot read it from {origin[f.path]} ({e or 'it ends too soon'}): "
                  f"the image or the patch is not a whole, correct copy", file=sys.stderr)
            return 1
        if size != f.size or h.hexdigest() != f.sha:
            os.unlink(part)
            print(f"error: {f.path} from {origin[f.path]} is not the retail file "
                  f"(SHA-256 {h.hexdigest()}, the list has {f.sha}): the image or the "
                  f"patch is not a correct copy", file=sys.stderr)
            return 1
        os.replace(part, dest)
        written += 1
    for d in lst.dirs:
        os.makedirs(os.path.join(outdir, d), exist_ok=True)
    with open(os.path.join(outdir, "MANIFEST.txt"), "w") as m:
        m.write(f"# {RELEASE}: where each file came from (build/discs.py)\n")
        for p in sorted(origin, key=str.lower):
            m.write(f"{p}\t{origin[p]}\n")
    with open(LIST, "rb") as src, open(stamp, "wb") as out:
        out.write(src.read())
    print(f"   {written} files written, {kept} already correct -> {outdir}")
    return 0


def verify(outdir):
    lst = List()
    bad = []
    want = {f.path for f in lst.files} | {"MANIFEST.txt", ".retail-files"}
    for f in lst.files:
        p = os.path.join(outdir, f.path)
        if not os.path.isfile(p):
            bad.append(f"missing  {f.path}")
        elif os.path.getsize(p) != f.size or sha256_file(p) != f.sha:
            bad.append(f"changed  {f.path}")
    for d in lst.dirs:
        if not os.path.isdir(os.path.join(outdir, d)):
            bad.append(f"missing  {d}/")
    for top, _dirs, names in os.walk(outdir):
        for n in names:
            rel = os.path.relpath(os.path.join(top, n), outdir).replace(os.sep, "/")
            if rel not in want:
                bad.append(f"extra    {rel}")
    for line in bad:
        print(f"   {line}")
    if bad:
        return 1
    print(f"   all {len(lst.files)} files match build/retail-files.txt")
    return 0


# --- scan: the list, written again from the disc and the patch -----------------

class Iso:
    """The ISO 9660 file system of an image: {path: (extent, size)}."""
    def __init__(self, img):
        self.img, self.files = img, {}
        pvd = img.read(16 * SECTOR, SECTOR)
        root = pvd[156:190]
        self._walk(*struct.unpack_from("<I4xI", root, 2), "")

    def _walk(self, extent, size, prefix):
        data = self.img.read(extent * SECTOR, size)
        p = 0
        while p < len(data):
            n = data[p]
            if n == 0:                      # the rest of the sector is empty
                p = (p // SECTOR + 1) * SECTOR
                continue
            ext, sz = struct.unpack_from("<I4xI", data, p + 2)
            flags, nl = data[p + 25], data[p + 32]
            name = data[p + 33:p + 33 + nl]
            p += n
            if name in (b"\0", b"\1"):
                continue
            name = name.decode("latin-1").split(";")[0]
            if flags & 2:
                self._walk(ext, sz, prefix + name + "/")
            else:
                self.files[prefix + name] = (ext, sz)

    def find(self, path):
        for k, v in self.files.items():
            if k.lower() == path.lower():
                return k, v
        raise KeyError(path)


DEST = re.compile(rb"%[A-Z0-9_]+%\\[\x20-\x7e]+?(?=\x00)")


def wise_stream(d, off, limit=None):
    """(inflated bytes, input bytes taken) of a stream at `off` that ends
    with the CRC-32 of its data, or None."""
    z = zlib.decompressobj(-15)
    try:
        out = z.decompress(memoryview(d)[off:off + limit] if limit else memoryview(d)[off:])
    except zlib.error:
        return None
    if not z.eof:
        return None
    used = (limit or len(d) - off) - len(z.unused_data)
    if d[off + used:off + used + 4] != struct.pack("<I", zlib.crc32(out)):
        return None
    return out, used


def wise_files(d):
    """[(destination, offset of its deflate stream in SETUP.EXE, length of
    the stream, size, CRC-32)] of the files that the Wise script installs,
    in the order of the script."""
    pe, = struct.unpack_from("<I", d, 0x3c)
    ns, = struct.unpack_from("<H", d, pe + 6)
    opt, = struct.unpack_from("<H", d, pe + 20)
    o = max(sum(struct.unpack_from("<II", d, pe + 24 + opt + 40 * i + 16)) for i in range(ns))
    script = None
    tries = 0
    while script is None:                   # Wise's own files, then the script
        s = wise_stream(d, o, 1 << 22)
        if s is None:
            o, tries = o + 1, tries + 1
            if tries > 1 << 16:
                raise ValueError("no Wise installation script found")
            continue
        tries = 0
        out, used = s
        if wise_entries(out):
            script = out
        o += used + 4
    entries = wise_entries(script)
    first = min(entries, key=lambda e: e[1])
    base = None
    for p in range(o, min(o + (1 << 24), len(d))):
        s = wise_stream(d, p, first[2] - first[1] + 8)
        if s and len(s[0]) == first[3] and zlib.crc32(s[0]) == first[4]:
            base = p - first[1]
            break
    if base is None:
        raise ValueError("the start of the file data was not found")
    # Other operations (copying a file from the disc, ...) can look like
    # install-file ones; their "data" lies outside the installer.
    return [(dest, base + start, end - start, size, crc)
            for dest, start, end, size, crc in entries if base + end <= len(d)]


def wise_entries(script):
    """The "install file" operations of a script: opcode 0x00, 3 bytes of
    flags, u32 start, u32 end, u16 date, u16 time, u32 size, 20 bytes of
    version information, u32 CRC-32, then the destination."""
    out = []
    for m in DEST.finditer(script):
        i = m.start()
        if i < 44 or script[i - 44] != 0x00:
            continue
        start, end, _date, _time, size = struct.unpack_from("<IIHHI", script, i - 40)
        crc, = struct.unpack_from("<I", script, i - 4)
        if end <= start or not size:
            continue
        out.append((m.group().decode("latin-1"), start, end, size, crc))
    return out


# The release: the disc, its setup, what the script copies off the disc and
# the folders it makes, and the patch.
DISC_NAME = "Die Hard - Nakatomi Plaza (USA)"
SETUP = "SETUP.EXE"
COPIES = ["Nakatomi2.rez"]
FOLDERS = ["Save"]
PATCH_NAME = "Die Hard: Nakatomi Plaza 1.04 (dhnp104en.zip)"
PATCH_FILES = ["lithtech.exe", "Nakatomi.exe", "Nakatomi3.rez", "readme.txt", "SoundMAX.dll"]
HEAD = """\
## The retail game the build takes its data from: Die Hard: Nakatomi Plaza
## (USA), as its setup installs it, with the English 1.04 patch over it.
## This list holds no game data. It tells build/discs.py (`make retail`)
## which bytes of the disc image, or which file of the patch, make each
## file, and what each file must be (its size and SHA-256).
## `build/discs.py scan` writes it again from the disc and the patch.
##
## D <id> <volume label> <volume blocks> <image size> <image SHA-256> <redump name>
##   The disc image. It is recognised by its volume label and its volume
##   size (blocks of 2048 bytes). The image size and SHA-256 are those of
##   the .iso made from the redump .bin (2048-byte sectors).
## P <id> <name> <members>
##   The patch: a zip that holds these files.
## F <path> <size> <SHA-256>
##   One installed file: its path in the install (the game directory),
##   its size and SHA-256.
## W copy|wise <id>:<offset>:<length>
##   How to read the file before it: those bytes of the disc image (of its
##   2048-byte-sector form) are the file (copy), or the raw deflate stream
##   that the Wise installer SETUP.EXE stores it as (wise).
## W zip <id>:<member>
##   The file is that file of the patch.
## M <path>
##   An empty folder that setup makes.
## The fields are separated by one TAB.
"""


def scan(args):
    """Write build/retail-files.txt again from the disc image and the patch."""
    img = vol = pz = None
    for p in candidates(args):
        if pz is None and p.lower().endswith(".zip"):
            try:
                z = PatchZip(p)
                if z.has(PATCH_FILES):
                    pz = z
                    print(f"   {os.path.basename(p)}: {PATCH_NAME}")
                    continue
            except (OSError, zipfile.BadZipFile):
                pass
        if img is None:
            try:
                i = Image(p)
                v = i.volume()
                if v:
                    Iso(i).find(SETUP)
                    img, vol = i, v
                    print(f"   {os.path.basename(p)}: {DISC_NAME}")
            except (OSError, ValueError, EOFError, KeyError, zipfile.BadZipFile):
                continue
    if img is None or pz is None:
        sys.exit("discs.py scan: give the disc image and the patch")
    label, blocks = vol
    h, size = hashlib.sha256(), 0
    for b in img.chunks(0, blocks * SECTOR):
        h.update(b)
        size += len(b)
    lines = [HEAD, f"D\t{DISC}\t{label}\t{blocks}\t{size}\t{h.hexdigest()}\t{DISC_NAME}\n",
             f"P\t{PATCH}\t{PATCH_NAME}\t{' '.join(PATCH_FILES)}\n"]
    iso = Iso(img)
    _, (sext, ssize) = iso.find(SETUP)
    setup = img.read(sext * SECTOR, ssize)
    files = {}                              # lower-case path -> (path, kind, where)
    for dest, off, n, _size, _crc in wise_files(setup):
        var, _, rel = dest.partition("\\")
        if var != "%MAINDIR%":
            continue                        # setup's own temporary files
        path = rel.replace("\\", "/")
        files[path.lower()] = (path, "wise", [(DISC, sext * SECTOR + off, n)])
    for name in COPIES:
        _, (ext, sz) = iso.find(name)
        path = name
        files[path.lower()] = (path, "copy", [(DISC, ext * SECTOR, sz)])
    for name in PATCH_FILES:
        path = name
        # a file that the patch replaces keeps the name setup gave it
        path = files.get(path.lower(), (path,))[0]
        files[path.lower()] = (path, "zip", [(PATCH, name)])
    found = {DISC: img, PATCH: pz}
    for _k, (path, kind, where) in sorted(files.items()):
        f = File(path, 0, "")
        f.kind, f.where = kind, where
        h, size = hashlib.sha256(), 0
        for b in file_data(found, f):
            h.update(b)
            size += len(b)
        if kind == "zip":
            ws = f"{where[0][0]}:{where[0][1]}"
        else:
            ws = " ".join(f"{i}:{o}:{n}" for i, o, n in where)
        lines.append(f"F\t{path}\t{size}\t{h.hexdigest()}\n")
        lines.append(f"W\t{kind}\t{ws}\n")
        print(f"   {size:11} {path}")
    for d in FOLDERS:
        lines.append(f"M\t{d}\n")
    with open(LIST, "w", encoding="utf-8") as out:
        out.writelines(lines)
    print(f"   {len(files)} files -> {os.path.relpath(LIST, REPO)}")
    return 0


def main():
    a = sys.argv[1:]
    if a[:1] == ["install"] and len(a) >= 2:
        return install(a[1], a[2:])
    if a[:1] == ["verify"] and len(a) == 2:
        return verify(a[1])
    if a[:1] == ["scan"]:
        return scan(a[1:])
    if a[:1] == ["find"]:
        lst = List()
        found, bad = identify(lst, candidates(a[1:]), check=True)
        if any(i not in found for i in list(lst.discs) + list(lst.patches)):
            print(missing_message(lst, found, bad), file=sys.stderr)
            return 3
        return 0
    sys.exit(__doc__)


if __name__ == "__main__":
    sys.exit(main())
