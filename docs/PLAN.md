# The plan

*Die Hard: Nakatomi Plaza* from source, split into packages that can each
be picked up again after an interruption. The first aim is **a game that
runs** with every binary built here. The second aim is **byte-identity**
with the retail game, USA with the 1.04 patch (the legacy build), which
`make progress` ratchets. The modern build (`DIEHARDSRC_MODERN`) comes
after.

Piranha Games made the game for Fox Interactive, and Sierra (Vivendi
Universal) published it in 2002. It is a licensed LithTech game: Monolith
made the engine, Piranha made the game. No source code, SDK or map file of
the game was ever released; none could be found (2026-12). Thus
everything here is a reconstruction from the binaries, with the help of
our other LithTech projects.

## Which LithTech

The engine is of the Talon line, as NOLF's and AvP2's are, between the
two, with parts that NOLF and AvP2 do not have:

* The worlds (`.dat`) are version 66, the same as NOLF's. AvP2's are 70.
  The 2024 fan editing package (ModDB, "Die Hard: Nakatomi Plaza Editing
  Package", `NakatomiLevel.zip`) uses NOLF's DEdit for this reason.
* `server.dll` (2001-03-26, cl 8447) is a month older than NOLF GOTY's
  (2001-04-25, cl 8447), and smaller (340 KB against 381 KB).
* The renderer is Direct3D 8, and it is in `Lithtech.exe`. There is no
  `d3d.ren` (NOLF's and AvP2's renderers are DirectDraw/Direct3D 7, in
  `d3d.ren`). The engine imports `d3d8.dll` and links D3DX of the
  DirectX 8.0 SDK (`progress/COMPILERS.md`).
* The models are `.ltb` files (the chunked ABC format, with an
  `LTBHeader` chunk). NOLF and AvP2 use `.abc`.
* The engine has interfaces that NOLF and AvP2 do not have:
  `ILTDrawPrim`, `ILTTexInterface` and `ILTFontManager` (their error
  strings). It does not have the render styles of Jupiter (NOLF2).
* The engine exports `SetMasterDatabase`, as NOLF's does. The install has
  `lithtech.lib` and `lithtech.exp` (2002-02-17), the import library of
  that export, which the 1.0 link left beside the image.

This is probably the "LithTech 2.4" that Monolith licensed: Talon with a
Direct3D 8 renderer. The nearest engine that we have reconstructed is
nolfsrc's (NOLF GOTY). It is the base for `server.dll` and for the core
of `Lithtech.exe`. nolf2src and cjacksrc (Jupiter) have the nearest
Direct3D 8 renderer in an engine.

## What there is

| Source | What it is | For |
|---|---|---|
| nolfsrc's engine (`../nolfsrc/src/engine`) | NOLF's engine (`lithtech.exe`, `server.dll`, `d3d.ren`), reconstructed to compile to NOLF GOTY's retail bytes, with VC6 SP3 (8447) | the base of `server.dll` (the same compiler, a month apart) and of the core of `Lithtech.exe`: the client, the file manager, the console, the sound and input code |
| avp2src (`../avp2src`) | AvP2's engine, built from nolfsrc's, and its `cdaudio.dll`, `ltmsg.dll` and launcher | `cdaudio.dll`: its sections have the sizes of Primal Hunt's, which avp2src rebuilds. The launcher: AvP2's has the same protection wrapper (`.cms_t`, `.cms_d`) and five encrypted pages too |
| The AvP2 source release (`../avp2/proj`) and NOLF's game source (nolfsrc's `src/game/`) | Monolith's game code: `ClientShellDLL`, `ObjectDLL`, `ClientRes`, `ServerRes`, `ClientFxDLL` (AvP2), the shared code, and the `lithshared` libraries (`ButeMgr`, `StdLith`, `RezMgr`, `WONAPI`, ...) | the game DLLs. Piranha's tree has Monolith's names (`D:\projects\Assets\PROGRAMMING\ClientRes`, `ObjectDLL\Attachments.cpp`): the game was built on Monolith's game code. Which game's code is the nearer one must be found (package 4). `engine32.dll` uses WONAPI's `CDKey` |
| nolf2src and cjacksrc (`../nolf2src`, `../cjacksrc`) | Jupiter: NOLF2's and Contract J.A.C.K.'s engines, with the Direct3D 8 renderer in `Lithtech.exe`, and the Jupiter SDK headers | the Direct3D 8 renderer, `ILTDrawPrim`, `ILTTexInterface` and `ILTFontManager`, which Jupiter has too |
| The 1.0 release (`rez`'s `diehard-usa`) | the disc's engine, launcher and game DLLs, which the patch replaced | a second witness for each function: the 1.0 engine is cl 8447, as NOLF's; the 1.0 `CSHELL.dll` is cl 8168 |
| The German 1.02.3 patch (`dhcpptc080802de.zip`, 1,228,772 bytes) | the same `lithtech.exe` as 1.04, a German `Nakatomi.exe` (2002-08-06) and a German `Nakatomi3.rez` (388,804 bytes) | the German release, if it is ever wanted |
| The demo (archive.org `diehardnp`, `diehardnp.exe`, 87,799,828 bytes) | the official demo's installer | not examined. A demo can have debug data or other builds of the binaries |
| lithtools (`../lithtools`) | the Talon tools (DEdit, ModelEdit), rebuilt | the world and model formats. No tool of Die Hard's was ever released |

The other archive.org item, "Nakatomi Plaza Lobby demo"
(`nakatomi-plaza-lobby-demo`), is a Duke Nukem 3D level of 2002, not this
game.

## The retail game

The USA release with the English 1.04 patch, the last patch
(`build/discs.py`; `docs/BUILDING.md`). There was no GOTY edition. A
European disc exists (redump: "Die Hard - Nakatomi Plaza (Europe)",
612,126,816 bytes, SHA-1 21017be4f233b4faed60ee5a531a8770eba1c025), but we
do not have it: archive.org's copy (`redump_pc_D`) is not public, and the
rez repository has only the USA disc. Thus the build uses the USA disc.
Look again for the European disc. When it is available, compare its files
with the USA ones: if its binaries are the same, change to it.

The patch is `dhnp104en.zip` (2,192,345 bytes, SHA-256
ab994d62...7d22): a zip of five files that go into the game directory. It
updates 1.0 to 1.04 in one step; the readme in it gives the changes of
1.01 (2002-05-01) and 1.02 (2002-06-11). PCGamingWiki's copy
(`si_dhnp_en_update_10_1041.rar`, "Patch from version 1.00 to version
1.04") has the same five files. ModDB's copy
(`Die-Hard-Nakatomi-Plaza_Patch_Win_EN_Patch-104.zip`, 2,255,840 bytes,
MD5 60224b45772ab74a23f4cf4c348ac17a) was not examined (Cloudflare).

| Binary | Version | Size of its code | Functions (own code, enumerated) | What |
|---|---|--:|--:|---|
| `Lithtech.exe` | 1.04 | 715 KB | 6,084 | the engine, with the Direct3D 8 renderer, DirectInput and Miles |
| `server.dll` | 1.0 | 271 KB | 2,609 | the engine's server |
| `ltmsg.dll` | 1.0 | resources | 8 resources | the engine's messages |
| `cdaudio.dll` | 1.0 | 6 KB | 84 | the engine's CD-audio music driver (MFC) |
| `engine32.dll` | 1.0 | 26 KB | 177 | the CD-key check (`DoNakatomi`, WONAPI's `CDKey`) |
| `clientfx.fxd` | 1.0 | 94 KB | 222 | the client special effects |
| `Nakatomi.exe` | 1.04 | 24 KB | 213 | the launcher; protection wrapper, five pages encrypted |
| `CShell.dll` | 1.04 | 370 KB | 1,970 | the game: client (`CSHELL.dll` in `Nakatomi3.rez`) |
| `Object.lto` | 1.04 | 516 KB | 2,875 | the game: server objects (`OBJECT.lto` in `Nakatomi3.rez`) |
| `CRes.dll`, `SRes.dll` | 1.0 | 17 bytes each | 2 each | the game's resource DLLs: Debug builds with no resources (in `Nakatomi.rez`) |

14,236 functions in 2,021,634 bytes of counted code. Every binary is VC6,
in four revisions: 8168, 8447, 8799, and SP5 with the Processor Pack
(9044) for the 1.04 engine and client (`progress/COMPILERS.md`). Every
toolchain is in `ext/toolchains/`, with the DirectX 8.0 SDK, whose
libraries the engine links.

The 19 Miles filters (`.flt`) are the same files, byte for byte, as those
of NOLF. They are already decompiled, in nolfsrc (`src/engine/filters/`):
use that source here, for the legacy and the modern build. The game needs
them: `Lithtech.exe` puts them on the sounds, the sound filters are in
`Nakatomi.rez`, and `autoexec.cfg` has `SoundFilters` at 1. In the modern
build, OpenMiles runs our filters from `filters/`, as in nolfsrc
(its `docs/MODERN.md`, M-P1-39).

Third-party, and not built here: Bink and Smacker, Miles (with its
3D providers and MP3 decoder), Staccato Systems' SynthCore 3
(`SoundMAX.dll`, the music and the footsteps; `CShell.dll` imports it),
WON's `WONDLL.dll`, Microsoft's `Msvcp60.dll` and Wise's `Unwise.exe`.

## Ground rules (every package)

- **Source.** Where Monolith's code exists (nolfsrc's engine, the AvP2 and
  NOLF game sources), start from it, and change it to what the retail
  binaries do. Mark each change `RETAIL:` with the retail address
  (`0x...`). Where nothing exists, write the code from the retail
  disassembly, and cite the address.
- **Compiler.** The revision that each binary's Rich header names
  (`progress/COMPILERS.md`). Prove the flags per binary, as nolfsrc did.
- **Legacy and modern.** `DIEHARDSRC_MODERN` gates every fix and feature,
  and `DIEHARDSRC_DEBUG` the debug build's logging. The legacy build must
  continue to compile to the retail bytes.
- **Retail bugs.** Every bug found goes into `docs/RETAIL_BUGS.md`. Fix it
  (if at all) only behind `DIEHARDSRC_MODERN`.
- **Commits.** Small commits. Each commit leaves the tree building.

## Packages

| # | Package | Depends on | Status |
|---|---|---|---|
| 1 | `scaffold`: submodules (`ext/tools`, `ext/toolchains`), the retail install from the disc and the patch (`build/discs.py`), the build image, `make retail`/`reference`/`progress`, `progress/targets.py` | -- | done |
| 2 | `import`: the code we start from into `src/`: nolfsrc's engine, avp2src's `cdaudio.dll`, `ltmsg.dll` and launcher, the game source that is nearer (AvP2's or NOLF's), with its EULA, and `docs/LICENSE_NOTES.md` | 1 | |
| 3 | `build`: `build/env.sh`, `build/build.mk` and `build/compile.sh` (nolfsrc's, with each binary's revision), `build/all.sh` to assemble a game directory from the retail data (`ext/tools/retailextract.py resources`), `build/variant.sh` (debug, modern) | 2 | |
| 4 | `game`: `CShell.dll` (9044), `Object.lto` (8168), `clientfx.fxd` (8447), `CRes.dll` and `SRes.dll` (Debug, 8447). Find which game's code Piranha started from, from the strings, the class layouts and the vtables | 3 | |
| 5 | `small`: `ltmsg.dll`, `cdaudio.dll` (from avp2src's), `engine32.dll` (WONAPI's `CDKey`) | 3 | |
| 6 | `engine`: `server.dll` (8447) from nolfsrc's; `Lithtech.exe` (9044): the client from nolfsrc's, the Direct3D 8 renderer from the disassembly, with Jupiter's as a guide | 3 | |
| 7 | `launcher`: `Nakatomi.exe` from the retail disassembly, without the wrapper. The five encrypted pages must be read from the running launcher (the wrapper decrypts them) | 3 | |
| 8 | `boot`: the built binaries in the game under Wine, to the menu, a level, saving and loading (`make test`, `ext/tools/playtest.sh`) | 4-7 | |
| 9 | `match`: byte-matching, module by module, ratcheted by `make progress` | 4-7 | |
| 10 | `modern`: the modern build (`DIEHARDSRC_MODERN`, `docs/MODERN.md`) | 8 | |
| 11 | `release`: the `-private` and `-public` archives, install scripts that install from the player's own disc and patch (`ext/tools/mkinstall.py`), and the GitHub Actions workflow that builds the public archives and runs `make progress-ci` on the legacy release | 8, 10 | |

## Notes per package

### 1. scaffold

Done.

- `build/discs.py` installs the release from the disc image and the patch
  zip in `isos/`, and checks every file against `build/retail-files.txt`
  (74 files, and the empty `Save` folder). It reads the Wise installer
  `SETUP.EXE` on the disc itself; it runs no setup.
- `make reference` extracts the 11 scored binaries (the game DLLs out of
  `Nakatomi3.rez` and `Nakatomi.rez`) and enumerates them.
- `make progress` scores 14,238 functions, all unwritten.
- Every `app` boundary in `progress/targets.py` is provisional (the first
  runtime member that `libscan.py` finds). Pin each one from our own
  `.map` when the binary links, as nolfsrc did.

### 3. build

- **Run `link.exe` and `lib.exe` with Microsoft's `msvcrt.dll`, not
  Wine's.** The linker uses the `qsort` of `MSVCRT.dll` to sort the
  COMDATs that `/OPT:ICF` folds. Wine's builtin `qsort` puts equal
  elements in a different order. Thus, under Wine's `msvcrt.dll`, the
  folded functions go to different addresses, and the code after them
  moves. To prevent this, run the linker from a directory that holds
  Microsoft's `msvcrt.dll`, with `WINEDLLOVERRIDES='msvcrt=n'`. shogosrc
  (`build/build.mk`, `out/linkbin/`) and avp2src (`build/build.mk`,
  `out/native-link/`) do this.

## The tree

* `build/` -- the build scripts (`build/discs.py`: the retail install;
  `build/retail.py`, `build/retail.sh`: the retail layout;
  `build/reference.sh`, `build/progress.sh`: the scoreboard).
* `progress/` -- the scoreboard's baseline and evidence
  (`progress/README.md`; `progress/targets.py`: what is scored;
  `progress/COMPILERS.md`: what built each binary).
* `docs/` -- `BUILDING.md`, `INSTALL.md`, `PLAN.md`, `MODERN.md`,
  `RETAIL_BUGS.md`, `CONSOLE.md`, `VARIABLES.md`, `LICENSE_NOTES.md`.
* `ext/tools/`, `ext/toolchains/` -- the reconstruction tools and the
  compilers (submodules).
* `isos/` -- your disc image and the patch (not committed;
  `isos/SHA256SUMS` is).

## Open questions

- **The European release.** The redump dump exists (above). Get it, and
  compare its binaries with the USA ones. Is there a European English
  patch, or does `dhnp104en.zip` apply to it?
- **The end of the engine's `.text`.** After the D3DX texture block and
  the thunk of `Direct3DCreate8`, the code from 0x4b7d26 to 0x4b8008 is
  not identified: it uses C++ exception handling, as D3DX and the
  renderer do, and the engine's other code does not. After it, from
  0x4b8008 to 0x4b8cfc, are the EH funclets and handlers of the
  renderer's own functions (0x47a1ec to 0x4ae3d4). Both are above `app`,
  thus `crt`, and not counted. Find what the first one is, and put the
  funclets of the renderer in `app` when our link gives their place.
- **The IJG JPEG library.** The engine has its message table, as D3DX
  does, but `libscan.py` finds none of its functions. Find where the
  table comes from.
- **The objects without `@comp.id`**: 5 in `Lithtech.exe`, 1 in
  `server.dll`, 6 in `cdaudio.dll`, 17 in `Nakatomi.exe`, 1 in
  `CShell.dll`. Identify them (an assembler other than MASM, or a library
  made without `@comp.id`).
- **The cl 12.00.8799 C object** in `Lithtech.exe` (1.0 and 1.04), and
  the 8569 C++ objects of `cdaudio.dll` (MFC, as in avp2src's). Which
  libraries are they?
- **Which game code.** Is Piranha's game code AvP2's (Talon, 2001) or
  NOLF's (2000)? Compare the class layouts, the message IDs and the
  attribute files (`ATTRIBUTES/` in `Nakatomi.rez`).
- **The demo** (`diehardnp.exe`): look at its binaries for debug data,
  other builds and the version of its engine.
- **SoundMAX.dll** has the version string "Evaluation Version. Times out
  on 1 April, 2002." in both the 1.0 and the 1.04 copies. Find out if the
  library checks the date, and what the game does after it (a possible
  retail bug for `docs/RETAIL_BUGS.md`).
