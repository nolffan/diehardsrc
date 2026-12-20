# The retail game's layout, for ext/tools/retailextract.py (it reads this
# file from build/; see its header): Die Hard: Nakatomi Plaza (USA) with the
# English 1.04 patch, as build/discs.py installs it from your own disc image
# and the patch (out/retail/diehard-usa-1.04, build/retail.sh).

# The archives, under their installed names. The 1.04 launcher puts
# Nakatomi3.rez (the patch's: CSHELL.dll and OBJECT.lto, and one script)
# last in the rez stack; Nakatomi.rez holds the 1.0 game DLLs, which the
# patch's replace, and CRES.dll, SRES.dll, CLIENTFX.fxd and SOUNDMAX.dll,
# which it does not.
REZ = ["Engine.REZ", "Nakatomi.rez", "Nakatomi2.rez", "Nakatomi3.rez"]

DATA_DIRS = ["Movies", "Footsteps"]
RETAIL_COPIES = [("autoexec.cfg", "autoexec.cfg.retail")]

# THIRD-PARTY RUNTIME: Bink and Smacker (the movies); Miles (mss32.dll, its
# filters, 3D providers and MP3 decoder); Staccato Systems' SynthCore 3
# (SoundMAX.dll, the game's music and footstep synthesiser, which CSHELL.dll
# imports); WON's networking DLL (WONDLL.dll, May 2000); the Microsoft C++
# runtime (Msvcp60.dll, which the engine imports); and Wise's uninstaller.
# Licensed middleware with no source: not scored.
THIRD_PARTY_NAMES = {"binkw32.dll", "smackw32.dll", "mss32.dll", "mp3dec.asi", "mssb16.tsk",
                     "soundmax.dll", "wondll.dll", "msvcp60.dll", "unwise.exe",
                     "autopan.flt", "bandpass.flt", "capture.flt", "chorus.flt", "compress.flt",
                     "flange.flt", "highpass.flt", "laginter.flt", "lowpass.flt", "mdelay.flt",
                     "parmeq.flt", "phaser.flt", "reson.flt", "reverb1.flt", "reverb2.flt",
                     "reverb3.flt", "ringmod.flt", "sdelay.flt", "shelfeq.flt",
                     "mssa3d.m3d", "mssa3d2.m3d", "mssdolby.m3d", "mssds3dh.m3d", "mssds3ds.m3d",
                     "mssdx7sh.m3d", "mssdx7sl.m3d", "mssdx7sn.m3d", "msseax.m3d", "msseax2.m3d",
                     "mssfast.m3d", "mssrsx.m3d"}

# The engine's binaries, ours to build: the engine (1.04; its Direct3D 8
# renderer is inside it), its server (1.0: the patch has none), the message
# strings and the CD-audio music driver.
BUILT_ENGINE = ["Lithtech.exe", "server.dll", "ltmsg.dll", "cdaudio.dll"]

# The retail images the checks compare against: the engine; the CD-key
# check engine32.dll (its one export, DoNakatomi, is WONAPI's CDKey); the
# ClientFX DLL (loose, and the same file in Nakatomi.rez); the launcher,
# Nakatomi.exe (1.04); and the game DLLs: CSHELL.dll and OBJECT.lto (1.04)
# out of Nakatomi3.rez, CRES.dll and SRES.dll (1.0) out of Nakatomi.rez.
REFERENCE = BUILT_ENGINE + ["engine32.dll", "clientfx.fxd", "Nakatomi.exe"]
REFERENCE_GAME = [("CSHELL.dll", "CShell.dll", "Nakatomi3.rez"),
                  ("OBJECT.lto", "Object.lto", "Nakatomi3.rez"),
                  ("CRES.dll", "CRes.dll", "Nakatomi.rez"),
                  ("SRES.dll", "SRes.dll", "Nakatomi.rez")]

OPEN_RUNTIME = [
    ("binkw32.dll", "src/modern/binkw32 + ext/ffmpeg: our Bink player"),
    ("mss32.dll", "ext/openmiles: OpenMiles"),
]
