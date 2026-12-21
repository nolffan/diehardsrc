# Building

This file tells what the build needs, what `make` does, and how to play
what it builds.

## What you need

* **Linux with Docker.** Each step runs in a container (`docker/Dockerfile`).
  The host needs nothing else.
* **The submodules**: `git submodule update --init`.
  * `ext/toolchains/`, the compilers (`progress/COMPILERS.md` tells which).
  * `ext/tools/`, the reconstruction tools.
* **Your own image of the disc, and the 1.04 patch.** This repository does
  not supply them. Put them in `isos/` at the root of the checkout, or set
  `DIEHARDSRC_ISOS=<directory>` (make mounts that directory read-only in
  the container). The directory must hold the files, not symbolic links to
  files outside it: the container cannot follow those. A hard link is
  good and uses no more disk: `ln <file> isos/`.

  The disc image must be the redump dump `Die Hard - Nakatomi Plaza (USA)`.
  It can be:

  * the redump `.7z`, or a `.zip` that holds the `.bin` and the `.cue`
    (it is read in place; nothing is unpacked to the disk);
  * its `.bin` (2352-byte sectors; the disc is MODE2, XA form 1), with or
    without its `.cue`;
  * a `.iso` made from the `.bin` (2048-byte sectors).

  `isos/SHA256SUMS` gives the SHA-256 of each of these files. `make retail`
  hashes the image that it uses and stops if the image is not in that
  list. An archive that is not in the list is good if the `.bin` and the
  `.cue` in it are (this takes one more pass through the archive).
  `DIEHARDSRC_IMAGE_CHECK=0` accepts a different image; then the install
  is correct only if each installed file is correct, which is always
  checked. To check your files yourself:

  ```sh
  cd isos && sha256sum -c --ignore-missing SHA256SUMS
  ```

  The patch is Sierra's `dhnp104en.zip` ("Die Hard: Nakatomi Plaza 1.04",
  2,192,345 bytes). Any zip that holds its five files (`lithtech.exe`,
  `Nakatomi.exe`, `Nakatomi3.rez`, `readme.txt`, `SoundMAX.dll`) is good,
  also with the files in one folder: each file is checked against the list.
  PCGamingWiki's copy is a RAR (`si_dhnp_en_update_10_1041.rar`), which
  `build/discs.py` cannot read: unpack it and zip the five files.

* **About 4 GB of disk**: 2.6 GB for the docker image, 0.5 GB for the disc
  image in `isos/` (none if it is a hard link), 0.9 GB for the installed
  game in `out/retail/`, and the Wine prefix.

## What `make` does

`make` runs `make retail`. There is no build of the game yet
(`docs/PLAN.md`, packages 2 and 3).

### The retail game: `make retail`

`make retail` installs the retail game into `out/retail/diehard-usa-1.04/`,
which is the game directory. It does this one time; later runs only check
the files.

`build/discs.py` does the install. It does not run the setup or the
patch. It reads the bytes of each file from the disc image or from the
patch, as `build/retail-files.txt` gives them, and checks the size and
SHA-256 of each file. `build/retail-files.txt` holds no game data.
`make retail-list` (`build/discs.py scan`) writes it again from the disc
and the patch: it reads the ISO 9660 file system and the Wise script in
`SETUP.EXE`.

#### What the setup and the patch install

| From | Files |
|---|---|
| `SETUP.EXE` on the disc (a Wise installer) | the files that its script installs into `%MAINDIR%` (72 files: the engine, the launcher, `Engine.REZ`, `Nakatomi.rez`, the movies, the Miles filters, ...), each a raw deflate stream in `SETUP.EXE` |
| the disc | `Nakatomi2.rez`, which the script copies from the disc, and the empty `Save` folder, which it makes |
| the patch | `lithtech.exe` (over `Lithtech.exe`, which keeps its name), `Nakatomi.exe`, `SoundMAX.dll` and `readme.txt` over the disc's, and `Nakatomi3.rez` |

The setup also writes registry values (the launcher's settings, under
`Fox Interactive\DIE HARD : NAKATOMI PLAZA\1.0`) and copies an empty
`dhnp.ist` to `C:\`. The install does neither: the build reads no
registry value.

### The game: `build/all.sh`

This does not exist yet (`docs/PLAN.md`, package 3). As in the other
projects, `build/all.sh` is to make the game directory
`out/diehard-legacy-release/`: the game's data from the retail game, the
third-party runtime from the retail game, each binary that has source
compiled by `build/build.mk` (`build/compile.sh`), the game DLLs
assembled into a rez archive, and an audit of each PE file
(`MANIFEST.txt`).

The compilers are to run under Wine in the container: Visual C++ 6.0 in
the revision that each binary's Rich header names, and the DirectX 8.0
SDK (`progress/COMPILERS.md`). The linker is to run with Microsoft's
`msvcrt.dll`, not Wine's (`docs/PLAN.md`, "3. build").

## Other targets

```sh
make retail       # install the retail game from your disc image and the patch (once), and check it
make retail-list  # build/retail-files.txt again, from the disc image and the patch
make reference    # the retail binaries and their function tables, in out/reference/
make progress     # score the build against the retail binaries, function by
                  #   function; fails if a function recorded as byte-identical
                  #   in progress/identical.txt no longer is
make progress-update   # record the score in progress/ (the table in
                  #   progress/README.md), and the hashes that make
                  #   progress-ci checks in progress/hashes/
make progress-ci  # the check without the retail game, against progress/hashes/
make shell        # a shell in the build container, at /repo
make image        # (re)build the docker image
make clean        # remove out/ (and with it the installed retail game)
make distclean    # clean, and remove the docker image
```

`make progress` scores what the last build left (it compiles nothing).
The first time, it extracts the retail binaries that it compares against
into `out/reference/` (`build/reference.sh`), with the game DLLs out of
`Nakatomi3.rez` and `Nakatomi.rez`. `progress/README.md` describes the
scoring.

## Variant builds: debug and modern

This does not exist yet (`docs/PLAN.md`, package 3). As in the other
projects, `make` is to build the legacy release game, the only build
that `make progress` scores. `make debug` (`DIEHARDSRC_DEBUG`: symbols
and logging), `make modern` (`DIEHARDSRC_MODERN`: the fixes and features
of the modern build) and `make modern-debug` (both) are to build the same
source with those defines, each in a copy of the source
(`build/variant.sh`), so that the outputs of the release build never
change. [`MODERN.md`](MODERN.md) gives what is planned, and
[`RETAIL_BUGS.md`](RETAIL_BUGS.md) the retail bugs that the modern build
is to fix.

## Playing your build

There is no build to play yet. `out/retail/diehard-usa-1.04/` is the
retail game, and [`INSTALL.md`](INSTALL.md) tells what is known of how
the launcher starts the engine. There are no archives and no install
scripts yet (`docs/PLAN.md`, package 11).

## Without the retail game: the CI build

This does not exist yet. There is no `NODISCS=1`, no `make ci` and no CI
workflow. They are planned for the release package (`docs/PLAN.md`,
package 11), as in the other projects: the retail art that the build
needs committed in `assets/art/`, a build without the retail game, and a
CI that builds the variants and runs `make progress-ci`.

What exists now: `make progress-ci` checks a build against the hashes
that `make progress-update` records in `progress/hashes/`, without the
retail binaries (`progress/README.md`, "The check without the retail
game"). With no build, it has nothing to check.
