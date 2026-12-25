# Installing and playing

This file tells how to install and play the game that this project
builds. To build the game yourself, see [`BUILDING.md`](BUILDING.md).

## What to download

Nothing yet. There is no release, no archive and no install script
(`docs/PLAN.md`, package 11). There is no build of the game yet either
(`docs/PLAN.md`, packages 2 to 8).

**This repository contains no game data.** The build is to take the
game's data, and the third-party runtime (Bink, Smacker, Miles,
SynthCore, WON), from your own image of the disc and your own copy of the
1.04 patch.

## What you need

- Your own image of the disc: redump's `Die Hard - Nakatomi Plaza
  (USA)`, as the redump `.7z`, a `.zip`, a `.bin` with or without its
  `.cue`, or a `.iso` ([`BUILDING.md`](BUILDING.md), "What you need").
- The English 1.04 patch, `dhnp104en.zip`.
- Linux with Docker, for the build.
- Wine, to play on Linux.

## Install

1. Install the retail game: `make retail` ([`BUILDING.md`](BUILDING.md)).
   It installs the game from your disc image and the patch into
   `out/retail/diehard-usa-1.04/`, and checks each file.
2. That directory is the retail game: the retail binaries and the retail
   data. `make` is to make a game directory with our binaries in it
   (`docs/PLAN.md`, package 3). It does not exist yet.

## Linux

Not tested yet. The retail launcher, `Nakatomi.exe`, starts the engine,
`Lithtech.exe`. Its strings give the parts of the engine's command line:
`-rez nakatomi.rez`, the `Nakatomi2.rez` and `Nakatomi3.rez` that it
looks for in the game directory or on the disc, and `-windowtitle "Die
Hard: Nakatomi Plaza"`. The order is not known yet: the code that makes
the line can be in the launcher's encrypted pages (`docs/PLAN.md`,
package 7).

## Windows

Not tested yet.

## Where things are

The legacy build is to be the retail game: it keeps its files where
retail keeps them.

| File | What it holds |
|---|---|
| `autoexec.cfg` | the console variables and the key bindings that are saved ([`VARIABLES.md`](VARIABLES.md)) |
| `Save/` | the saved games (the setup makes the folder empty) |
| `MANIFEST.txt` | the origin of each file of the installed retail game (`make retail`) |

The retail launcher writes its settings to the registry (under `Fox
Interactive`, the setup's `Fox Interactive\DIE HARD : NAKATOMI PLAZA\1.0`
values). The modern build is to keep all settings and saved games in the
game directory ([`MODERN.md`](MODERN.md)).

## Console and cheats

[`CONSOLE.md`](CONSOLE.md) lists the console commands that the retail
binaries have. [`VARIABLES.md`](VARIABLES.md) lists the console
variables.

## Multiplayer

Not tested yet. Internet games used the WON servers (`WONDLL.dll`),
which no longer exist. The modern build is to use a service such as
333networks ([`MODERN.md`](MODERN.md)).
