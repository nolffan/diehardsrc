# The modern build

`DIEHARDSRC_MODERN` is the project's define for everything that is
different from the retail game: bug fixes (`docs/RETAIL_BUGS.md`), new
features, and open-source libraries in place of the proprietary ones. Only
the modern build sets it. The legacy build never sets it: the legacy build
stays the retail game as far as it can be rebuilt, and it is the only
build that `make progress` scores. Every change goes behind `#ifdef
DIEHARDSRC_MODERN`, and the retail code stays, unchanged, in the `#else`.
`DIEHARDSRC_DEBUG` (the debug build's logging and checks) is independent
of it.

This file is the inventory: what the modern build changes, what it can
change next, and what was examined and not changed, and why. It follows
the modern builds of nolfsrc, avp2src and tron20src in their rules. Many
items will come from there, because the engine is of their generation, but
each item is made and checked here.

## Rules for this work

* **Reimplement, never copy.** Fan fixes and patches tell *what* is wrong
  and *why*. Do not copy their code. The same applies to the fixes of our
  other projects: the idea often applies, but make and check each change
  here.
* **The original compilers.** The modern build uses the legacy build's
  toolchains (the VC6 revisions of `progress/COMPILERS.md`).
* **No disc check.** The modern build removes the launcher's protection
  wrapper, the disc check and the CD-key check (`engine32.dll`).

## Planned

To add when the game runs (`docs/PLAN.md`, package 10). Examine the game's
code for each item first:

* widescreen support at modern resolutions: menus, HUD and field of view
  at all aspect ratios, with an option to keep the cinematics at 4:3;
* a borderless window mode for full screen;
* frame rates above 60 fps, with limits of 60, 120, 144 and 240 fps and
  no limit, with no effect on physics and animations, in multiplayer too;
* a field-of-view setting;
* up to 16x anisotropic filtering and up to 8x antialiasing;
* 32-bit colour as the default, in place of 16-bit;
* raw mouse input;
* controllers through XInput, in place of DirectInput joysticks;
* multiplayer again, through a service such as 333networks, in place
  of the closed WON servers (333networks does not have this game in its
  list of games: ask its operators to add it);
* open-source libraries in place of the proprietary ones: OpenMiles for
  Miles (`mss32.dll`), our Bink player on FFmpeg for RAD's `binkw32.dll`,
  an open replacement for Smacker's `Smackw32.dll`, and a replacement for
  Staccato's SynthCore (`SoundMAX.dll`);
* the launcher as `NakatomiLauncher.exe`, and `Nakatomi.exe` that starts
  the game directly, as if "Play" was clicked in the launcher. The
  launcher does not exit after it starts the game (for the Steam overlay
  and Remote Play);
* no settings or saves in the registry or in `APPDATA`: the launcher and
  the game write them beside the executable.

## Done

(nothing yet)
