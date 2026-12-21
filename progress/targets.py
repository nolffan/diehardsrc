"""What the scoreboard scores: the binaries of Die Hard: Nakatomi Plaza
(USA) with the English 1.04 patch -- its engine, launcher and game DLLs --
and where each one's own code, and ours, is.

ext/tools/progress.py and ext/tools/ratchet.py read this file and nothing
else about the project, so they know no binary by name: a binary is added
here, not in the tools. Plain data, with the evidence for every address
beside it.

TARGETS, one dict per shipped binary, in the README's order:

  label      the binary's name, as the README and functions.csv show it
  what       what it is, for the README
  kind       "image": scored function by function against the shipped
             image's code; "resources": a resource-only image, scored
             resource by resource and left out of the total
  shipped    the retail binary, extracted by build/reference.sh
  stem       the prefix of its files here and in out/reference/
             (<stem>-functions.csv)
  built      our build of it: a path or glob under the repository, or None
             while it has no source. Its link is read from the response
             file beside it (<built>.rsp): every object and library of ours
             it names is scored, and its .map places our functions. A
             target without a build scores as all unwritten
  optional   True: a missing build is expected (no source yet)
  app        [(lo, hi)]: the image's own code -- everything the scoreboard
             counts. Above it is the C runtime (the static parts of
             libcmt.lib, msvcrt.lib or libcmtd.lib, libcpmt.lib, MFC's
             nafxcw.lib, the import thunks): status `crt`, listed, not
             counted
  middleware [(lo, hi)]: third-party code linked inside `app`: status
             `middleware`, listed, not counted
  encrypted  [(lo, hi)]: code the retail image keeps encrypted: status
             `encrypted`, listed, not counted -- nothing can be compared
             there

The reconstruction tools (ext/tools/tgt.py) read the same entries: a tool
is given a target by label or stem (`Lithtech.exe`, `lithtech`).

How the ranges were found: `ext/tools/libscan.py <image> <lib>...` puts
each library's functions in the image. The libraries are those of the
toolchain the Rich header names (COMPILERS.md). The engine (Lithtech.exe)
and server.dll link the DLL C runtime (they import MSVCRT.dll and
MSVCP60.dll): only msvcrt.lib's static members are in them, at the end of
.text, after the import thunks. Every other image links the C runtime
statically. The tree each image's runtime comes from follows from the
build of its runtime objects: 8047 is msvc-6.00-8966's (and -9044's), 8168
is msvc-6.00-8168's and -8447's libcmt.lib, 8447 is msvc-6.00-8447's
msvcrt.lib, 8797 is msvc-6.00-8799's. The image's own code ends where the
runtime's first unique hit starts, or at the run of import thunks (`jmp
[IAT]`, 6 bytes each) just before it. Until a binary has a link of ours,
that boundary is "provisional", to be pinned from our .map (which names
the library of every function) once there is one, as nolfsrc did.

The engine links code of the DirectX 8.0 SDK (ext/toolchains/dxsdk-8.0;
COMPILERS.md): its Rich header's cl 13.00.8830 objects are those of
d3dx8.lib, and its tool 0x25 build 8755 objects are the SDK's import
libraries. `libscan.py` with the 8.0 SDK's d3dx8.lib finds 153 functions at
exactly one address (51 with the 8.1 SDK's). They make two blocks of D3DX,
each with import thunks at its two ends (the order of the link):

  0x4797be..0x479d7a  d3dxmath.obj: D3DXMatrixMultiply to
                      D3DXMatrixLookAtLH, 10 functions. Before it, the
                      thunk of DDRAW.dll's DirectDrawCreateEx; after it,
                      the thunk of DINPUT.dll's DirectInputCreateA.
                      Inside `app`
  0x4b0352..0x4b7d20  d3dx8tex.obj (D3DXLoadSurfaceFromMemory),
                      cd3dxblt.obj, cd3dxcodec.obj, s3tchelp.obj, s3tc.obj:
                      111 hits. Before it, the thunks of WSOCK32.dll; after
                      it, the thunk of d3d8.dll's Direct3DCreate8. Above
                      `app`, after msvcrt.lib's static members
  0x4b8cfc..0x4b8d9c  the unwind funclets and handlers of that block (the
                      handlers that cd3dxcodec.obj's functions give to
                      __EH_prolog), at the end of .text with those of the
                      engine's own code

The other unique hits are not D3DX's code: the inline members of
D3DXVECTOR3 and D3DXCOLOR (d3dx8math.inl) and the vector constructor
iterator, which the engine's own objects compile (0x401c9b, 0x415b8f,
0x441e8c, 0x4592e4), and two 48-byte destructors (??1CD3DXEffectCompiler,
??1CD3DXDeclarationCompiler) that match one destructor of the renderer at
0x4ad115 by chance. The code from 0x4b7d26 to 0x4b8008, after the thunk of
Direct3DCreate8, is not identified: it uses C++ exception handling, as
D3DX and the renderer do (the engine's other code does not), and its
handler (0x4b8da6) is the last one of .text. It stays `crt`.
"""

REFERENCE = "out/reference"     # build/reference.sh writes it
OUT = "out/progress"            # each run's functions.csv and summary.json
DATA = "progress"               # the recorded baseline and the evidence
README = "progress/README.md"   # the file holding the progress table (ratchet.py)

# Every hex address cited in these source trees marks the address
# `attempted` in a target with `cites`.
CITED_SRC = []

# No prebuilt static library of the game's ships: every library is built
# from source and scored inside the binaries that link it.
LIBS = []
SHIPPED_LIB = None
SHIPPED_AS = {}
SHIPPED_ENV = None

DRIVER_OBJS = set()

TARGETS = [
    # ---- the engine ----------------------------------------------------
    # The 1.04 engine (Lithtech.exe 2002-05-02, the patch's) and the 1.0
    # server (server.dll 2001-03-26: the patch has none). LithTech of the
    # Talon line, between NOLF and AvP2 (docs/PLAN.md): its Direct3D 8
    # renderer is inside Lithtech.exe; there is no .ren. No section is
    # protected or encrypted.
    dict(label="Lithtech.exe", what="the engine (1.04), with its Direct3D 8 renderer",
         kind="image",
         shipped=REFERENCE + "/Lithtech.exe", stem="lithtech",
         built="src/engine/lithtech/Release/Lithtech.exe", optional=True,
         # provisional: msvcrt.lib (msvc-6.00-8966's) from atonexit.obj's
         # __onexit (0x4afdec) to ehvecdtr.obj (0x4b028e); below it the
         # import thunks from 0x4afdd0 (mss32.dll's AIL_shutdown, then
         # MSVCRT.dll's _ftol and _purecall)
         app=[(0x00401000, 0x004afdd0)],
         # D3DX (the DirectX 8.0 SDK's d3dx8.lib): the matrix code, the
         # texture code above `app`, and the texture code's EH funclets
         # (the docstring above)
         middleware=[(0x004797be, 0x00479d7a),
                     (0x004b0352, 0x004b7d20),
                     (0x004b8cfc, 0x004b8d9c)]),
    dict(label="server.dll", what="the engine's server (1.0)", kind="image",
         shipped=REFERENCE + "/server.dll", stem="server",
         built="src/engine/server/Release/server.dll", optional=True,
         # provisional: msvcrt.lib (msvc-6.00-8447's) from chkstk.obj
         # (0x10043970) to ehvecdtr.obj; below it the import thunks from
         # 0x10043940
         app=[(0x10001000, 0x10043940)]),
    dict(label="ltmsg.dll", what="the engine's messages", kind="resources",
         shipped=REFERENCE + "/ltmsg.dll", stem="ltmsg",
         built="src/engine/ltmsg/Release/ltmsg.dll", optional=True),
    dict(label="cdaudio.dll", what="the engine's CD-audio music driver", kind="image",
         shipped=REFERENCE + "/cdaudio.dll", stem="cdaudio",
         built="src/engine/cdaudio/Release/cdaudio.dll", optional=True,
         # 2001-03-07; MusicDLLSetup and CRedMgr over MCI, MFC linked
         # statically (nafxcw.lib). Its sections have the sizes of Primal
         # Hunt's cdaudio.dll (2002-05-07), which avp2src builds, and the
         # same layout: provisional, by that analogy, to nafxcw.lib's
         # except.obj (0x10002a50, CMemoryException's constructor), whose
         # packed inline members run to fixalloc.obj (0x10002aeb, the first
         # unique hit of msvc-6.00-8799's nafxcw.lib); libcmt.lib from
         # onexit.obj (0x10003123), nafxcw.lib again from 0x10008b5e
         app=[(0x10001000, 0x10002a50)]),
    # ---- the CD-key check and ClientFX ---------------------------------
    dict(label="engine32.dll", what="the CD-key check", kind="image",
         shipped=REFERENCE + "/engine32.dll", stem="engine32",
         built="src/engine32/Release/engine32.dll", optional=True,
         # 2001-11-02; one export, DoNakatomi; WONAPI's CDKey, RegKey and
         # ByteBuffer classes, and SOFTWARE\\Sierra\\CDKeys. Provisional:
         # libcmt.lib (msvc-6.00-8168's) from trnsctrl.obj (0x10007860);
         # below it, from 0x10007555, six members of libcpmt.lib's ios.obj
         # and string.obj (runtime_error, logic_error), which may be the
         # C++ library's or COMDATs of the image's own objects
         app=[(0x10001000, 0x10007860)]),
    dict(label="clientfx.fxd", what="the client special effects", kind="image",
         shipped=REFERENCE + "/clientfx.fxd", stem="clientfx",
         built="src/game/ClientFxDLL/Release/clientfx.fxd", optional=True,
         # 2002-01-08; loose in the game directory, and the same file in
         # Nakatomi.rez. Provisional: libcmt.lib (msvc-6.00-8447's) from
         # trnsctrl.obj (0x10018389)
         app=[(0x10001000, 0x10018389)]),
    # ---- the launcher --------------------------------------------------
    dict(label="Nakatomi.exe", what="the launcher (1.04)", kind="image",
         shipped=REFERENCE + "/Nakatomi.exe", stem="Nakatomi",
         built="src/launcher/Release/Nakatomi.exe", optional=True,
         # 2002-06-11, the patch's. Its entry point (0x44254c) is in .cms_t
         # (0x42b000..0x44c000), a section a protection wrapper added along
         # with .cms_d, as in AvP2's launcher (avp2src). The wrapper keeps
         # five pages of .text encrypted, 0x407000..0x40c000: they
         # disassemble to noise ((bad), in/out, iret: 175 to 199 such
         # instructions a page, where the other pages have none or one).
         # Listed, not counted. Provisional: libcmt.lib (msvc-6.00-8447's)
         # from output.obj (0x40c2aa) to mbtoupr.obj (0x412433); the start
         # of the runtime is in the encrypted pages
         app=[(0x00401000, 0x0040c2aa)],
         encrypted=[(0x00407000, 0x0040c000)]),
    # ---- the game ------------------------------------------------------
    dict(label="CShell.dll", what="the game: client (1.04)", kind="image",
         shipped=REFERENCE + "/CShell.dll", stem="CShell",
         built="src/game/ClientShellDLL/Release/CShell.dll", optional=True,
         # 2002-04-19, out of Nakatomi3.rez. Provisional: libcmt.lib
         # (msvc-6.00-8966's) from mbscat.obj (0x1005b4a0) to throw.obj;
         # libcpmt.lib's members from 0x10067fa0. Below the runtime,
         # 0x1005941d..0x10059dac, 18 of libcpmt.lib's std::basic_string
         # members: template instances, which are COMDATs of the image's
         # own objects as often as the library's
         app=[(0x10001000, 0x1005b4a0)]),
    dict(label="Object.lto", what="the game: server objects (1.04)", kind="image",
         shipped=REFERENCE + "/Object.lto", stem="Object",
         built="src/game/ObjectDLL/Release/Object.lto", optional=True,
         # 2002-04-19, out of Nakatomi3.rez. Provisional: libcmt.lib
         # (msvc-6.00-8168's) from ftol.obj's __ftol (0x1007ee4c);
         # libcpmt.lib's members from 0x10089140. The 55 std::basic_string
         # members libcpmt.lib also matches at 0x10011c9b..0x10012a0a are
         # COMDATs of the image's own objects
         app=[(0x10001000, 0x1007ee4c)]),
    dict(label="CRes.dll", what="the game: client resources", kind="image",
         shipped=REFERENCE + "/CRes.dll", stem="CRes",
         built="src/game/ClientRes/Debug/CRes.dll", optional=True,
         # 1.0, out of Nakatomi.rez. A Debug build (incremental link,
         # libcmtd.lib) with no resource section: its own code is DllMain
         # and the incremental-link thunk before it. libcmtd.lib
         # (msvc-6.00-8447's, objects of 8168) from dllcrt0.obj's
         # _CRT_INIT (0x10001020)
         app=[(0x10001000, 0x10001020)]),
    dict(label="SRes.dll", what="the game: server resources", kind="image",
         shipped=REFERENCE + "/SRes.dll", stem="SRes",
         built="src/game/ServerRes/Debug/SRes.dll", optional=True,
         # as CRes.dll: a Debug build with no resources
         app=[(0x10001000, 0x10001020)]),
]
