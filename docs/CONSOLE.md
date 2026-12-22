# Console commands

This file lists the console commands of *Die Hard: Nakatomi Plaza*
(USA, 1.04): the engine's commands, the game's, and the cheat codes.
Variables (`Name value`) are listed in [`VARIABLES.md`](VARIABLES.md).
The modern build's changes are described in [`MODERN.md`](MODERN.md).

There is no build yet. The names in this file come from the retail
binaries: the engine's command tables in `Lithtech.exe` (0x4c5228, 40
entries of 12 bytes) and `server.dll` (0x1004b428, 8 entries), and the
console programs that `CShell.dll` registers. The engine is of NOLF's
generation (`docs/PLAN.md`), and 32 of its 40 client commands and all 8
server commands have the names of NOLF's. For those, "What it does" is
what the command does in NOLF's engine (nolfsrc's `docs/CONSOLE.md`). It
is not checked in this engine yet. "Not examined yet" means that only
the name is known.

Commands and variable names are not case-sensitive in NOLF's engine.
Arguments are separated by spaces; quote an argument that contains
spaces.

## Opening the console

| Build | How |
|---|---|
| Retail | Not examined yet. In NOLF's engine, the player cannot open the console. Commands run from the command line (`Lithtech.exe +Name value ...`), from `autoexec.cfg` (run at start-up), or from a file with `Exec`. |
| Modern | Not made yet ([`MODERN.md`](MODERN.md)). |

## 1. Engine client commands

| Command | Arguments | What it does |
|---|---|---|
| `quit` | | Quit the game. |
| `World` | `<name>` | Start a game on a world. |
| `serv` | `<command ...>` | Run the rest of the line on the server's console. |
| `Exec` | `<file>` | Run a file of console commands. |
| `Set` | | Print every client console variable and its value. |
| `ListCommands` | | Print the engine's built-in commands (not the game's). |
| `Bind` | `<device> <trigger> <action> [...]` | Bind a key or button to one or more actions. Clears the trigger's old bindings first. |
| `RangeBind` | `<device> <trigger> <low> <high> <action> [...]` | Bind a range of an axis to actions. The retail `autoexec.cfg` binds the keys with it. |
| `Scale` | `<device> <trigger> <scale>` | Set an axis' scale. |
| `RangeScale` | `<device> <trigger> <scale> <min> <max> <precenter>` | Set an axis' scale and range. (In NOLF's engine, a retail bug: it checks for 5 arguments but reads 6. Not checked here.) |
| `AddAction` | `<name> <number>` | Create an input action. The retail `autoexec.cfg` makes 34. |
| `EnableDevice` | `<device>` | Turn on an input device, e.g. `"##mouse"`. |
| `ListInputDevices` | | List the input devices. |
| `TimeDemo` | `<demo>` | Play a recorded demo as a benchmark. Give the file name without its extension. |
| `SSFile` | `<name>` | Base name for screenshots. |
| `UpdateServer` | `0\|1` | `0` stops updating the local server each frame, which freezes the game world. |
| `RenderCommand`, `RCom` | `<args ...>` | Pass a command to the renderer. In this engine, the renderer is inside `Lithtech.exe`. |
| `RestartRender` | `[dll]` | Restart the renderer. |
| `ResizeScreen` | `<width> <height>` | Change the resolution. Goes back to the old one if the new one fails. |
| `RestartConsole` | | Reset the console's display. |
| `MoveConsole` | `[Top\|Bottom\|Middle\|Full\|l t r b]` | Print or set the engine console's rectangle. |
| `EnvMap` | `<texture>` | Set the environment-map texture. |
| `RebindTextures` | | Free the loaded textures, so they are loaded again. |
| `ModelAdd` | `<r> <g> <b>` | Light added to every model, each 0-250. The retail `autoexec.cfg` sets it. |
| `ModelDirAdd` | `<r> <g> <b>` | Light added to every model's directional lighting, each 0-250. The retail `autoexec.cfg` sets it. |
| `ConsoleHistory` | | Print the command history. |
| `ClearHistory` | | Clear the command history. |
| `WriteHistory` | `<file>` | Save the command history to a file. |
| `ReadHistory` | `<file>` | Load the command history from a file. |
| `HeapCompact` | | Compact the memory heap. |
| `BlastServer` | | Does nothing. |

These 8 commands are not in NOLF's engine. Not examined yet:

| Command | Arguments | What it does |
|---|---|---|
| `ShowVersionInfo` | | Not examined yet. |
| `ShowPerformanceInfo` | | Not examined yet. |
| `DoCPUBenchmarking` | | Not examined yet. |
| `StartGraphicsBenchmarking` | | Not examined yet. |
| `StopGraphicsBenchmarking` | | Not examined yet. |
| `GetGraphicsBenchmarkingInfo` | | Not examined yet. |
| `ClearGraphicsBenchmarkingInfo` | | Not examined yet. |
| `IsGraphicsBenchmarking` | | Not examined yet. |

## 2. Engine server commands

These run on the server. Run them from the client with `serv`, e.g.
`serv objectinfo`.

| Command | Arguments | What it does |
|---|---|---|
| `world` | `<name> [mode]` | Start a world on the server. |
| `SpawnObject` | `<class> ["props"]` | Create an object above the first player. |
| `objectinfo` | | Count the objects by class: total, active, and memory. |
| `ShowGameVars` | | Print every server console variable. |
| `ShowUsedFiles` | | List every file the server has opened. |
| `Portal` | `<name> 0\|1` | Close or open a portal. |
| `DisableWMPhysics` | | Give every object box physics. |
| `ExhaustMemory` | | Does nothing. |

## 3. Game commands

`CShell.dll` registers these console programs. Not examined yet.

| Command | Arguments | What it does |
|---|---|---|
| `cheat` | `<code>` | Run a cheat code (section 5). |
| `Event` | | Not examined yet. |
| `Run` | | Not examined yet. |
| `Stop` | | Not examined yet. |

## 4. Modern-build commands

None yet ([`MODERN.md`](MODERN.md)).

## 5. Cheat codes

Not known yet. Neither `CShell.dll` nor `Object.lto` keeps a cheat code
as plain text: find how the `cheat` program (section 3) compares its
argument (`docs/PLAN.md`, package 4).
