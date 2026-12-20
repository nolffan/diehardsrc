# What built each binary

This file gives the toolchain of each retail binary. The evidence is the
Rich header of each image (`ext/tools/richhdr.py`) and the `@comp.id` of
the static libraries that the images link (`ext/tools/compid.py`). The
toolchains are in `ext/toolchains/` (`ext/toolchains/README.md`).

A Rich header row is a tool, its build number and a count of objects. The
row with the most objects of the image's own code names the compiler. The
rows that match a library that the image links (the C runtime, MFC, the
DirectX SDK) are that library's. The C runtime objects tell which VC6 tree
the image was linked with (`ext/tools/compid.py` on each tree's libraries):

| C runtime objects | Library | Tree |
|---|---|---|
| cl 12.00.8168 | `libcmt.lib`, `libcmtd.lib` | `msvc-6.00-8168` and `msvc-6.00-8447` (the same objects) |
| cl 12.00.8447 | `msvcrt.lib` | `msvc-6.00-8447` |
| cl 12.00.8797 | `libcmt.lib`, `msvcrt.lib` | `msvc-6.00-8799` |
| cl 12.00.8047 | `libcmt.lib`, `msvcrt.lib` | `msvc-6.00-8966` and `msvc-6.00-9044` |

## Summary

| Binary | Version | Linked | Compiler (Rich header) | Runtime | Toolchain | Status |
|---|---|---|---|---|---|---|
| `Lithtech.exe` | 1.04 | 2002-05-02 | cl 12.00 + Processor Pack **9044** C++ ×254; C 8799 ×1 | `msvcrt.lib` (8047) | `msvc-6.00-9044` | Provisional |
| `server.dll` | 1.0 | 2001-03-26 | cl 12.00.**8447** C++ ×114 | `msvcrt.lib` (8447) | `msvc-6.00-8447` | Provisional |
| `ltmsg.dll` | 1.0 | 2001-03-07 | cl 12.00.**8799** C++ ×1 | `libcmt.lib` (8797) | `msvc-6.00-8799` | Provisional |
| `cdaudio.dll` | 1.0 | 2001-03-07 | cl 12.00.**8799** C++ ×4; C++ 8569 ×38 (MFC) | `libcmt.lib` (8797), `nafxcw.lib` | `msvc-6.00-8799` | Provisional |
| `engine32.dll` | 1.0 | 2001-11-02 | cl 12.00.**8168** C++ ×24, C ×116 | `libcmt.lib`, `libcpmt.lib` (8168) | `msvc-6.00-8168` | Provisional |
| `clientfx.fxd` | 1.0 | 2002-01-08 | cl 12.00.**8447** C++ ×18 | `libcmt.lib` (8168) | `msvc-6.00-8447` | Provisional |
| `Nakatomi.exe` | 1.04 | 2002-06-11 | cl 12.00.**8447** C++ ×56 | `libcmt.lib` (8168) | `msvc-6.00-8447` | Provisional |
| `CShell.dll` | 1.04 | 2002-04-19 | cl 12.00 + Processor Pack **9044** C++ ×120 | `libcmt.lib`, `libcpmt.lib` (8047) | `msvc-6.00-9044` | Provisional |
| `Object.lto` | 1.04 | 2002-04-19 | cl 12.00.**8168** C++ ×135 | `libcmt.lib`, `libcpmt.lib` (8168) | `msvc-6.00-8168` | Provisional |
| `CRes.dll` | 1.0 | 2001-08-30 | cl 12.00.**8447** C++ ×1 | `libcmtd.lib` (8168) | `msvc-6.00-8447` | Provisional |
| `SRes.dll` | 1.0 | 2001-08-30 | cl 12.00.**8447** C++ ×1 | `libcmtd.lib` (8168) | `msvc-6.00-8447` | Provisional |

"Provisional" means that the Rich header names the toolchain, and no
function has been compiled with it yet. A row becomes "proven" when the
build matches functions with it. Every toolchain in this table is in
`ext/toolchains/`, and so is the DirectX 8.0 SDK, whose libraries the
engine links (`dxsdk-8.0`, below).

The linker rows are `link 6.00.8447`, which `msvc-6.00-8447`,
`msvc-6.00-8966` and `msvc-6.00-9044` all hold, and `link 6.00.8168`
(`engine32.dll`, `Object.lto`, and two rows of `server.dll`).
`ltmsg.dll`, `CRes.dll`, `SRes.dll` and `Nakatomi.exe` have no linker
row.

Not scored (third-party, no source): `binkw32.dll` and `Smackw32.dll`
(RAD), `mss32.dll` with its filters (`*.flt`), 3D providers (`*.m3d`),
`Mp3dec.asi` and `mssb16.tsk` (Miles), `SoundMAX.dll` (Staccato Systems'
SynthCore 3; cl 9044 C ×211), `WONDLL.dll` (WON's networking DLL,
2000-05-09), `Msvcp60.dll` (Microsoft) and `Unwise.exe` (Wise). The modern
build replaces `binkw32.dll` and `mss32.dll` with open-source players
(`docs/MODERN.md`).

## The engine: `Lithtech.exe`, `server.dll`

The 1.04 patch replaced `Lithtech.exe` (2002-03-17 in 1.0, 2002-05-02 in
1.04). It did not replace `server.dll` (2001-03-26). The two engines have
different compilers:

| Rows | 1.0 `Lithtech.exe` | 1.04 `Lithtech.exe` | `server.dll` |
|---|---|---|---|
| the engine's own code | cl 8447 C++ ×256, C ×11 | cl 9044 C++ ×254 | cl 8447 C++ ×114 |
| the C runtime (`msvcrt.lib`'s static part) | 8168 link ×2 | cl 8047 C++ ×2, C ×11, link ×4 | cl 8447 C ×5, link ×2 |
| masm 6.13.7299, AliasObj 6.0.7291 | ×4, ×4 | ×5, ×4 | ×5, ×2 |
| cl 12.00.8799 C | ×1 | ×1 | -- |
| objects without `@comp.id` | ×5 | ×5 | ×1 |
| cl 13.00.**8830** C++, C | ×58, ×1 | ×58, ×1 | ×1, -- |
| tool **0x25** build **8755** | ×9 | ×9 | ×5 |
| linker 5.12.8034 (VC6's Platform SDK import libraries) | ×12 | ×12 | ×11 |
| link 6.00.8447 | ×95 | ×93 | ×3 |
| cvtres 5.00.1735 | ×1 | ×1 | ×1 |

The 1.04 engine was compiled with Visual C++ 6.0 SP5 and the Processor
Pack (`msvc-6.00-9044`). Its C runtime objects are 8047 (SP5's). The 1.0
engine was compiled with SP3 (`msvc-6.00-8447`), as NOLF's engine was.

The cl 13.00.8830 and 0x25/8755 rows are the rows that avp2src's `d3d.ren`
also has (avp2src `progress/COMPILERS.md`). Build 8830 is a Visual C++ 7.0
beta; tool 0x25 is not named by `richhdr.py`. They are the libraries of
the DirectX 8.0 SDK (November 2000, `ext/toolchains/dxsdk-8.0`):

* `compid.py` gives the 8.0 SDK's `d3dx8.lib` and `dxguid.lib` as
  cl 13.00.8830, and its import libraries `d3d8.lib`, `dinput.lib` and
  `dplayx.lib` as tool 0x25 build 8755 (`dinput.lib` has 8830 objects
  too). `ddraw.lib` has no `@comp.id`. The 8.1 SDK's libraries are
  cl 13.00.9178 and implib 7.00.9210.
* `libscan.py` with the 8.0 SDK's `d3dx8.lib` finds 153 functions at
  exactly one address in the 1.04 engine. The 8.1 SDK's finds 51 (19 of
  them D3DX's matrix code). They make two blocks: the matrix code of
  `d3dxmath.obj` (0x4797be to 0x479d7a, 10 functions), and the texture
  code of `d3dx8tex.obj`, `cd3dxblt.obj`, `cd3dxcodec.obj`, `s3tchelp.obj`
  and `s3tc.obj` (0x4b0352 to 0x4b7d20, 111 hits), which is after
  `msvcrt.lib`'s static members. `progress/targets.py` makes both blocks,
  and the EH funclets of the second one, `middleware`.
* The engine has the message table of the IJG JPEG library, which D3DX
  carries (`jerror.obj` and the other `j*.obj` members of `d3dx8.lib`).
  `libscan.py` finds no function of the JPEG library in the engine. Where
  the table comes from is not known yet.

The images have no PDB path and no source-file names.

## `ltmsg.dll`, `cdaudio.dll`

`ltmsg.dll` is the engine's message strings: a resource DLL with the
static C runtime of `msvc-6.00-8799` and one C++ object (`DllMain`).

`cdaudio.dll` (2001-03-07) is the engine's CD-audio music driver, with MFC
linked statically. Its own code is compiled with `msvc-6.00-8799` (C++
8799 ×4), and its runtime is that tree's. Its sections have the sizes of
the sections of Primal Hunt's `cdaudio.dll` (2002-05-07), which avp2src
rebuilds. Six objects have no `@comp.id`.

## `engine32.dll`

The CD-key check (2001-11-02): one export, `DoNakatomi`, with WONAPI's
`CDKey`, `RegKey` and `ByteBuffer` classes. Visual C++ 6.0 RTM
(`msvc-6.00-8168`), and its static runtime.

## The game DLLs

The 1.04 patch replaced `CSHELL.dll` and `OBJECT.lto` (both linked
2002-04-19, in `Nakatomi3.rez`). It did not replace `CRES.dll`, `SRES.dll`
or `CLIENTFX.fxd` (in `Nakatomi.rez`; `clientfx.fxd` is also loose in the
game directory, the same file).

| Rows | 1.0 `CSHELL.dll` | 1.04 `CSHELL.dll` | 1.0 `OBJECT.lto` | 1.04 `OBJECT.lto` |
|---|---|---|---|---|
| own code | cl 8168 C++ ×134, 8447 C++ ×1 | cl **9044** C++ ×120 | cl 8168 C++ ×134, 8447 C++ ×1 | cl 8168 C++ ×135 |
| runtime | cl 8168 C ×126 | cl 8047 C ×127, C++ ×15 | cl 8168 C ×136 | cl 8168 C ×136 |
| link | 6.00.8447 ×3, 8168 ×1 | 6.00.8447 ×4 | 6.00.8168 ×1 | 6.00.8168 ×1 |

Thus the client of 1.04 was compiled again with a newer compiler
(`msvc-6.00-9044`), and the server objects with the compiler of 1.0
(`msvc-6.00-8168`). Each 1.0 image is a second witness for its source.

`clientfx.fxd` is cl 8447 (C++ ×18) with `msvc-6.00-8447`'s runtime.

`CRES.dll` and `SRES.dll` are Debug builds (`libcmtd.lib`, incremental
link). They have no resource section: their own code is `DllMain`. Their
PDB paths are `D:\projects\Assets\PROGRAMMING\ClientRes\Debug\CRes.pdb`
and `D:\projects\Assets\PROGRAMMING\ServerRes\Debug\SRes.pdb`. One assert
in `OBJECT.lto` names `D:\Projects\assets\programming\ObjectDLL\Attachments.cpp`.
These are the names of Monolith's game source tree (NOLF's and AvP2's:
`ClientRes`, `ServerRes`, `ObjectDLL`, `Attachments.cpp`).

## The launcher: `Nakatomi.exe`

1.04 (2002-06-11): cl 8447 C++ ×56 and the static runtime of
`msvc-6.00-8447` (8168 C ×135). It has 17 objects without `@comp.id`. Its
entry point is in `.cms_t`, a section that a protection wrapper added
along with `.cms_d` (the rez repository's README calls it SecuROM). Five
pages of `.text` are encrypted (`progress/targets.py`). The 1.0 launcher
(2002-02-22) has the same rows, with one C object fewer.
