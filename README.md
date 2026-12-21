# diehardsrc

*Die Hard: Nakatomi Plaza* (Piranha Games for Fox Interactive, 2002),
built from source, for preservation. The legacy build is to compile to
exactly the machine code of the retail game; the modern build is to make
it playable on modern machines.

The game runs on LithTech, of the Talon line of *No One Lives Forever*
and *Aliens versus Predator 2*, with a Direct3D 8 renderer inside the
engine. No source code or SDK of it was ever released. Thus every binary
is reconstructed from the retail game, with the help of
[nolfsrc](https://github.com/nolffan/nolfsrc)'s engine,
[avp2src](https://github.com/nolffan/avp2src) and Monolith's released
game code (`docs/PLAN.md`). There are two builds:

- **legacy**: *Die Hard: Nakatomi Plaza* (USA) with the English 1.04
  patch, rebuilt so that it compiles back to the retail binaries byte for
  byte, as far as that can be done -- with the compilers that built it,
  Visual C++ 6.0 in the revisions each binary's Rich header names, under
  Wine;
- **modern**: the same source with fixes and new features
  (`DIEHARDSRC_MODERN`, `docs/MODERN.md`).

To compile back to the retail bytes is to compile the retail game's bugs
as well. Their fixes go behind `DIEHARDSRC_MODERN`, into the modern build
only (`docs/RETAIL_BUGS.md`), so the legacy build continues to match the
retail one.

The retail game is *Die Hard: Nakatomi Plaza* (USA) with the English
1.04 patch. This repository holds no part of it: `make retail` installs
it from your own image of the disc and the patch.
[`docs/LICENSE_NOTES.md`](docs/LICENSE_NOTES.md) tells which code is
whose.

## Progress

How much of each binary compiles to exactly the bytes of the retail game,
function by function: the table, and how the scoring works and what it
leaves out, are in [`progress/README.md`](progress/README.md). Which
compiler built each binary, and the evidence, is `progress/COMPILERS.md`.

## Build

You need Linux with Docker, the submodules (`git submodule update
--init`), and your own image of the disc, *Die Hard - Nakatomi Plaza
(USA)*, and the English 1.04 patch, `dhnp104en.zip`, in `isos/`. See
[`docs/BUILDING.md`](docs/BUILDING.md), "What you need".

```sh
git submodule update --init
ln <your disc image> <the patch zip> isos/   # isos/SHA256SUMS
make            # now: the retail game, installed into out/retail/diehard-usa-1.04/
make progress   # how much of the build matches the retail binaries
```

There is no build of the game yet: `make` installs the retail game, and
the scoreboard scores each retail binary as unwritten. `make help` lists
the other targets. [`docs/BUILDING.md`](docs/BUILDING.md) explains the
build in detail.

## Play

There is no release to download and no build to play yet. See
[`docs/INSTALL.md`](docs/INSTALL.md) for what there is now. What the
modern build is to change is listed in [`CHANGELOG.md`](CHANGELOG.md),
and in detail in [`docs/MODERN.md`](docs/MODERN.md). The retail bugs that
it is to fix are to go in [`docs/RETAIL_BUGS.md`](docs/RETAIL_BUGS.md).
The console and its commands are in [`docs/CONSOLE.md`](docs/CONSOLE.md),
and the console variables in [`docs/VARIABLES.md`](docs/VARIABLES.md).

## Contributing

All the work is still to do: no function is written yet.
[`docs/PLAN.md`](docs/PLAN.md) gives the plan, package by package, the
sources, and the open questions. `ext/tools/guides/` explains the
method, from reading the retail machine code to the compiler quirks that
decide the last few bytes. `make progress` (after `make`) shows where
things stand, and it fails when a change breaks a function that matched
before. When a change makes more functions identical, run `make
progress-update` and commit `progress/` with the subject `progress: N ->
M identical`. There is no CI yet: `make progress-ci` checks a build
against the hashes that `make progress-update` records, but it finds no
new matches (`progress/README.md`).

## Credits

This project builds on the work of others:

- **Piranha Games** and **Fox Interactive**, for _Die Hard: Nakatomi
  Plaza_.
- **Monolith Productions**, for LithTech, and for releasing the game
  code of _No One Lives Forever_ and _Aliens versus Predator 2_, on which
  the game's code was built.
- **nolfsrc** and **avp2src**, whose reconstructions of the LithTech
  engine of the Talon line this project is to start from.
- **Wine**, which runs the compilers on Linux.
- **redump.org**, for the verified disc image that the install checks
  against.
