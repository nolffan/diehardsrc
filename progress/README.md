# progress/ -- how much of the build is byte-identical to the retail game

The legacy build must compile to exactly the machine code of the retail
game: *Die Hard: Nakatomi Plaza* (USA) with the English 1.04 patch. This
directory holds the record of the work, the description of what is
scored, and the evidence that the scoring needs. The scoreboard writes
the table in the top-level `README.md` from it.

```sh
make                       # build (the scoring reads its output)
make progress              # score it; fails on a regression
make progress-update       # record the score here and in README.md
make progress-ci           # the check without the retail game
```

The tools are in `ext/tools/` (`progress.py`, `ratchet.py`, ...). The
walk-through is `ext/tools/guides/14_progress.md`.

## What is scored

`targets.py` gives each shipped binary, where its own code is, and where
our build of it is. `ext/tools/progress.py` and `ext/tools/ratchet.py`
know no binary by name. To add a binary, add it in `targets.py`, with the
evidence for its ranges.

| Binary | Compared against | Our side |
|---|---|---|
| `Lithtech.exe`, `server.dll`, `ltmsg.dll`, `cdaudio.dll`, `engine32.dll`, `clientfx.fxd`, `Nakatomi.exe`, `CShell.dll`, `Object.lto`, `CRes.dll`, `SRes.dll` | the retail binaries, copied from the installed game into `out/reference/` (the game DLLs extracted from `Nakatomi3.rez` and `Nakatomi.rez`: `build/reference.sh`) and checked against `reference.sha256` | the image that the build makes, and each object and library of ours that its link reads (the response file beside the image). A binary with no build yet scores as all unwritten, and is counted |

The retail images have no symbols. Thus the scoreboard finds their
functions from the code (call targets, vtables, callbacks, exports, ...)
and searches for each of our compiled functions in the image. A function
is **identical** when our bytes are the retail bytes at all locations,
except where the linker writes an address (relocations).

Each retail function gets one status (`out/progress/functions.csv`):

| Status | Meaning |
|---|---|
| `identical` | our code is the retail code, relocations aside |
| `near` | we have the function, but the bytes are different |
| `small` | we have it, but it is almost all relocations: reconstructed, not verified |
| `attempted` | no match, but the source cites the address |
| `todo` | we have no code for it yet |
| `crt` | outside the binary's own code (`app` in `targets.py`): the static C runtime and C++ library, the import thunks. Listed, not counted |
| `middleware` | third-party code inside the binary's own code. Listed, not counted |
| `encrypted` | code the retail image keeps encrypted (the launcher's five pages). Listed, not counted |

Three more statuses are for functions of OURS. They are not counted:

| Status | Meaning |
|---|---|
| `unplaced` | written and linked, but no shipped function is placed for it |
| `unlinked` | compiled, but our link does not use it |
| `driver` | emitted only by a scoring driver (none here) |

The bars in `README.md` are identical bytes divided by all counted bytes.

### What is not counted

* **The C runtime.** `Lithtech.exe` and `server.dll` link the DLL runtime
  (`msvcrt.lib`): only its static members are at the end of `.text`. The
  other binaries link the runtime statically (`libcmt.lib`, `libcpmt.lib`,
  MFC's `nafxcw.lib` in `cdaudio.dll`, the debug `libcmtd.lib` in
  `CRes.dll` and `SRes.dll`). It is after the binary's own code.
  `targets.py` gives the boundary of each binary and how it was found
  (`ext/tools/libscan.py`). Each boundary is provisional until our `.map`
  gives it.
* **D3DX** (`middleware`). The engine links D3DX of the DirectX 8.0 SDK:
  its matrix code inside the engine's own code, and its texture code after
  the C runtime (`targets.py`).
* **The encrypted pages** of the launcher (`encrypted`): five pages of
  `.text` that its protection wrapper keeps encrypted.
* **The third-party DLLs**: Bink, Smacker, Miles, SynthCore
  (`SoundMAX.dll`), `WONDLL.dll`, `Msvcp60.dll`, `Unwise.exe` are not
  scored (`COMPILERS.md`).
* **`ltmsg.dll`** is resources only: it is scored resource by resource and
  is not in the total.

## The files

| File | What it is |
|---|---|
| `targets.py` | the scored binaries and their regions, with the evidence |
| `COMPILERS.md` | the toolchain of each binary, from its Rich header |
| `identical.txt` | each function verified identical (`target<TAB>function`); `make progress` fails if one stops matching |
| `summary.json` | the figures of the recorded run, from which `README.md`'s table is made |
| `reference.sha256` | the retail images that are scored |
| `hashes/` | what `make progress-ci` checks against, without the retail game |
| `evidence.json` | what the recorded run used (the retail images, the builds, the toolchains) |

## The first baseline

The first baseline has no build: 14,238 functions, all unwritten, in
2,022,063 bytes of counted code (and the 8 resources of `ltmsg.dll`).
