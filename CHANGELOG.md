# Changelog

What the modern build changes from the retail game: _Die Hard: Nakatomi
Plaza_ (USA) with the English 1.04 patch.

The legacy build is the retail game rebuilt from source, unchanged, bugs
included; none of this applies to it. [`docs/MODERN.md`](docs/MODERN.md)
keeps the inventory of the modern build. [`docs/RETAIL_BUGS.md`](docs/RETAIL_BUGS.md)
describes the retail bugs.

## Unreleased

There is no release, no build and no modern build yet. No code is
behind `DIEHARDSRC_MODERN`. The work is on the legacy build
(`docs/PLAN.md`, packages 2 to 9). The modern build is package 10.

## The modern build, compared with retail

This is the plan ([`docs/MODERN.md`](docs/MODERN.md), "Planned";
[`docs/PLAN.md`](docs/PLAN.md), package 10). None of it is done. Each
item is to be checked against the game's code before it is made.

### Launcher and settings

- **`Nakatomi.exe` is to start the game at once**, as if the launcher's
  play button had been clicked. The launcher is to be
  `NakatomiLauncher.exe`.
- **The launcher is to stay open until the game stops**, so that Steam's
  overlay and Remote Play continue to work.
- **No registry and no APPDATA.** The settings (the launcher's registry
  values under `Fox Interactive`, `autoexec.cfg`) and the saved games
  are to go beside the executable.
- **No disc check and no CD-key check.** The launcher's protection
  wrapper, its disc check and `engine32.dll`'s CD-key check are to go.
- **32-bit colour by default**, in place of the 16-bit defaults
  (`bitdepth 16` in the retail `autoexec.cfg`).

### Display

- **Widescreen**, with modern resolutions: the menus, the HUD and the
  field of view at all aspect ratios.
- **A borderless window** at the desktop's resolution, in place of the
  full screen mode.
- **Field of view**: a setting.
- **4:3 cinematics**: an option to keep the cinematics at 4:3 on a wide
  screen.
- **Antialiasing up to 8x and anisotropic filtering up to 16x**, in the
  engine's Direct3D 8 renderer.

### Frame rate

- **Frame rates above 60**, with a limit of 60, 120, 144, 240 or none,
  in single player and multiplayer.
- **Physics and animation are not to change with the frame rate.**

### Input

- **Raw mouse input**, with no pointer acceleration.
- **Controllers through XInput**, in place of the DirectInput joysticks.

### Sound, music and movies

- **Open-source middleware** in place of the proprietary libraries:
  Miles (`mss32.dll`; OpenMiles, as in nolfsrc), Bink (`binkw32.dll`; a
  player on FFmpeg), Smacker (`Smackw32.dll`) and Staccato's SynthCore
  (`SoundMAX.dll`).

### Multiplayer

- **Internet play through a service such as 333networks**, in place of the
  WON servers (`WONDLL.dll`), which no longer exist.

### Bug fixes

- **The retail bugs are to be fixed.** [`docs/RETAIL_BUGS.md`](docs/RETAIL_BUGS.md)
  lists none yet: an entry needs a function of ours that is
  byte-identical to the retail one.
