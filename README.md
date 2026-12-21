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

This repository holds no part of the game: `make retail` installs it from
your own image of the disc and the patch (`docs/BUILDING.md`).

```sh
git submodule update --init
ln <your disc image> <the patch zip> isos/   # isos/SHA256SUMS
make retail                     # install the retail game into out/retail/
make progress                   # score our build against the retail binaries
make help                       # everything else
```

## Where it stands

Started. `make retail` installs the retail game, and the scoreboard scores
every retail binary against our build: 14,236 functions, none written yet.
The compilers are in `ext/toolchains/` (`progress/COMPILERS.md`).
`docs/PLAN.md` is the plan, package by package.

## Progress

How much of each binary compiles to exactly the bytes of the retail game,
function by function: the table, and how the scoring works and what it
leaves out, are in [`progress/README.md`](progress/README.md). Which
compiler built each binary, and the evidence, is `progress/COMPILERS.md`.

## Layout

* `build/` -- the build scripts (`build/discs.py`: the retail install;
  `build/retail.py`: the retail layout; `build/reference.sh`,
  `build/progress.sh`: the scoreboard).
* `progress/` -- the scoreboard's baseline and evidence
  (`progress/targets.py`: what is scored; `progress/COMPILERS.md`: what
  built each binary).
* `docs/` -- `BUILDING.md`, `PLAN.md`, `MODERN.md`, `RETAIL_BUGS.md`.
* `ext/tools/`, `ext/toolchains/` -- the reconstruction tools and the
  compilers (submodules).
* `isos/` -- your disc image and the patch (not committed;
  `isos/SHA256SUMS` is).
