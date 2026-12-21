# What is whose

This repository contains code from different origins, under different
terms. This file tells which is which. It is not legal advice and it
grants nothing.

## In this repository

| Path | Origin | Terms |
|---|---|---|
| `build/`, `docker/`, `progress/`, `isos/SHA256SUMS`, `Makefile`, the documentation | written for this project | no licence is declared |

There is no source code of the game here yet. Package 2 (`docs/PLAN.md`)
is to import it: nolfsrc's reconstruction of NOLF's engine, avp2src's
`cdaudio.dll`, `ltmsg.dll` and launcher, and the game code of
Monolith's source release that is nearer (AvP2's or NOLF's), with the
end-user licence agreement of that release. This file is to give each
one, with its terms, when it comes in.

## Not in this repository, taken from the retail game at build time

`make retail` installs *Die Hard: Nakatomi Plaza* (USA) with the English
1.04 patch from your own image of the disc and your own copy of the patch
(`docs/BUILDING.md`). The build is to take these from it:

| What | Origin | Where it goes |
|---|---|---|
| the game data: `.rez` archives, movies, `autoexec.cfg`, fonts | Piranha Games / Fox Interactive | the game directories in `out/` |
| `binkw32.dll`, `Smackw32.dll` | Bink and Smacker, RAD Game Tools | the game directories |
| `mss32.dll` and its filters, 3D providers and MP3 decoder | Miles Sound System, RAD Game Tools | the game directories |
| `SoundMAX.dll` | SynthCore, Staccato Systems | the game directories |
| `WONDLL.dll` | WON | the game directories |
| `Msvcp60.dll` | Microsoft | the game directories |

`make reference` copies the retail binaries into `out/reference/` to
compare our build with them. They are never run and they never go into a
game directory.

## Not in this repository, provided by you

- Your image of the disc and the 1.04 patch, in `isos/` (not committed).
- The compilers and SDKs in `ext/toolchains/` (Microsoft Visual C++ 6.0 in
  the revisions of `progress/COMPILERS.md`, the DirectX 8.0 SDK;
  `ext/toolchains/README.md`), under their own licences.
