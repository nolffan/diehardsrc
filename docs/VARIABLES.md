# Console variables

This file lists the console variables of *Die Hard: Nakatomi Plaza*
(USA, 1.04). Commands and the cheat codes are in
[`CONSOLE.md`](CONSOLE.md).

There is no build yet. The source of this file is the retail game: the
`autoexec.cfg` that the setup installs (78 variables, with their retail
values), and the strings of the retail binaries. "Name in" gives the
binaries that hold the variable's name as a string. That is not proof
that the binary reads the variable (a short name such as `Dev` can be a
part of other text), and the reverse is true too: a binary can make a
name at run time. What each variable does is not examined yet.

## How variables work

This is how NOLF's engine handles variables (nolfsrc's
`docs/VARIABLES.md`). The engine is of NOLF's generation
(`docs/PLAN.md`). These points are not checked in this engine yet.

- **Setting one.** Type `Name value` in the console, put the line
  `"Name" "value"` in `autoexec.cfg` (in the game directory), or give
  `+Name value` on the command line. `Set` shows all the client's
  variables.
- **Names are not case-sensitive.** `ScreenWidth` and `screenwidth` are
  the same variable.
- **Any name makes a variable.** The console makes a new variable for each
  name that it does not know. Thus a spelling error makes a new variable,
  and there is no error message.
- **Values are text.** The engine keeps each value as text and as a
  number. A program that reads the variable as a number gets 0 for text.
- **Saving.** When the game stops, the engine writes `autoexec.cfg` again,
  with each variable that has the save mark.
- **The launcher.** `Nakatomi.exe` keeps its own settings in the registry
  (`ScreenWidth`, `ScreenHeight`, `BitDepth`, `Renderer`, the "Disable"
  options of its advanced dialog, ...) and gives some of them to the
  engine. How it gives them is not examined yet (`docs/PLAN.md`,
  package 7).
- **Server variables.** The server has its own variables. In single
  player or as the host, type `serv Name value`. `serv ShowGameVars`
  shows them.

## The variables of the retail `autoexec.cfg`

The retail `autoexec.cfg` also has commands after the variables: 34
`AddAction`, 31 `rangebind`, 2 `scale`, 2 `enabledevice`, `ModelAdd` and
`ModelDirAdd` ([`CONSOLE.md`](CONSOLE.md)). `enabledevice` is also
there as a variable.

### Display and rendering

| Variable | Retail default | Name in |
|---|---|---|
| `32bittextures` | `0` | `Lithtech.exe`, `CShell.dll` |
| `Bilinear` | `1` | `Lithtech.exe`, `CShell.dll` |
| `bitdepth` | `16` | `Lithtech.exe`, `server.dll`, `Nakatomi.exe` |
| `Decals` | `1` | `CShell.dll` |
| `DetailTextures` | `1` | `Lithtech.exe`, `CShell.dll` |
| `DynamicLight` | `1` | `Lithtech.exe`, `CShell.dll` |
| `FarZ` | `22000` | `Lithtech.exe`, `server.dll`, `CShell.dll` |
| `FastLight` | `0` | `Lithtech.exe`, `CShell.dll` |
| `FogEnable` | `0.000000` | `Lithtech.exe`, `CShell.dll`, `Object.lto` |
| `Force1Pass` | `1` | `Lithtech.exe` |
| `ForceClear` | `1` | `Lithtech.exe`, `server.dll` |
| `ModelWarble` | `0` | `Lithtech.exe` |
| `optimizesurfaces` | `1` | `Lithtech.exe` |
| `PerformanceLevel` | `2` | none of the scored binaries |
| `screenheight` | `480` | `Lithtech.exe`, `server.dll`, `Nakatomi.exe` |
| `screenwidth` | `640` | `Lithtech.exe`, `server.dll`, `Nakatomi.exe` |
| `VS_CANVASES` | `32` | `Lithtech.exe` |
| `VS_CANVASES_TRANSLUCENT` | `128` | `Lithtech.exe` |
| `VS_LIGHTS` | `64` | `Lithtech.exe` |
| `VS_LINESYSTEMS` | `512` | `Lithtech.exe` |
| `VS_MODELS` | `512` | `Lithtech.exe` |
| `VS_MODELS_CHROMAKEY` | `512` | `Lithtech.exe` |
| `VS_MODELS_TRANSLUCENT` | `256` | `Lithtech.exe` |
| `VS_PARTICLESYSTEMS` | `64` | `Lithtech.exe` |
| `VS_POLYGRIDS` | `32` | `Lithtech.exe` |
| `VS_POLYGRIDS_TRANSLUCENT` | `32` | `Lithtech.exe` |
| `VS_SPRITES` | `512` | `Lithtech.exe` |
| `VS_SPRITES_NOZ` | `128` | `Lithtech.exe` |
| `VS_WORLDMODELS` | `128` | `Lithtech.exe` |
| `VS_WORLDMODELS_CHROMAKEY` | `128` | `Lithtech.exe` |
| `VS_WORLDMODELS_TRANSLUCENT` | `128` | `Lithtech.exe` |

### Sound and music

| Variable | Retail default | Name in |
|---|---|---|
| `disablemusic` | `0` | `CShell.dll` |
| `MusicVolume` | `80` | `CShell.dll` |
| `nomovies` | `0` | `CShell.dll` |
| `SFXVolume` | `100` | `CShell.dll` |
| `SoundFiltering` | `1` | `CShell.dll` |
| `SoundFilters` | `1` | none of the scored binaries |

### Input

| Variable | Retail default | Name in |
|---|---|---|
| `enabledevice` | `##mouse` | `Lithtech.exe` |
| `InputRate` | `10` | `Lithtech.exe`, `server.dll`, `CShell.dll` |
| `InvertJoystickYAxis` | `0` | `CShell.dll` |
| `InvertMouse` | `0` | `CShell.dll` |
| `JoystickDeadZoneX` | `0` | `CShell.dll` |
| `JoystickDeadZoneY` | `0` | `CShell.dll` |
| `JoystickEnabled` | `0` | `CShell.dll` |
| `JoystickSensitivityX` | `0` | `CShell.dll` |
| `JoystickSensitivityY` | `0` | `CShell.dll` |
| `JoystickUseWalkMode` | `0` | `CShell.dll` |
| `LookAxisDeadZone` | `0` | `CShell.dll` |
| `LookAxisInvert` | `0` | `CShell.dll` |
| `LookAxisMapping` | `0` | `CShell.dll` |
| `mousesensitivity` | `20` | `CShell.dll` |
| `MoveAxisDeadZone` | `0` | `CShell.dll` |
| `MoveAxisInvert` | `0` | `CShell.dll` |
| `MoveAxisMapping` | `0` | `CShell.dll` |
| `StrafeAxisDeadZone` | `0` | `CShell.dll` |
| `StrafeAxisInvert` | `0` | `CShell.dll` |
| `StrafeAxisMapping` | `0` | `CShell.dll` |
| `TurnAxisDeadZone` | `0` | `CShell.dll` |
| `TurnAxisInvert` | `0` | `CShell.dll` |
| `TurnAxisMapping` | `0` | `CShell.dll` |

### Game and HUD

| Variable | Retail default | Name in |
|---|---|---|
| `AutoDeactivate` | `1` | `Lithtech.exe`, `server.dll` |
| `AutoPickup` | `1` | `CShell.dll` |
| `AutoReload` | `1` | `CShell.dll` |
| `GermanRestrictions` | `0` | none of the scored binaries |
| `ShowCrossHair` | `1` | `CShell.dll` |
| `ShowSubtitles` | `1` | `CShell.dll` |

### Debugging and development

| Variable | Retail default | Name in |
|---|---|---|
| `AITakeDamage` | `1` | `CShell.dll`, `Object.lto` |
| `Dev` | `0` | `CShell.dll` |
| `DevDifficulty` | `0` | `CShell.dll` |
| `m_nDevDifficulty` | `0` | `CShell.dll` |
| `NumConsolelines` | `0` | `Lithtech.exe`, `server.dll` |
| `PlayerClip` | `1` | `CShell.dll` |
| `PlayerTakeDamage` | `1` | `CShell.dll`, `Object.lto` |
| `ShowClientObject` | `0` | `CShell.dll` |
| `ShowScreenVarTrack` | `0` | none of the scored binaries |
| `ShowServerObject` | `0` | `CShell.dll` |
| `VarTrackType` | `0` | `CShell.dll` |
| `VtrActive` | `0` | `CShell.dll` |

## Modern build

None yet ([`MODERN.md`](MODERN.md)). The modern build is to change the
16-bit defaults (`bitdepth 16`, `32bittextures 0`) to 32-bit, and to
add the variables of its new features.
