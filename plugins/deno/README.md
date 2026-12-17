# Deno

English · [简体中文](README.zh-CN.md)

Run JavaScript and TypeScript files with Deno, and run `deno test`, tasks, `deno check`,
`deno lint` and `deno fmt` in Deno projects. Winc already chooses a language server and a
formatter for JavaScript and TypeScript, so this plugin declares neither.

## Requirements

The plugin starts these programs:

| Program      | Platform        | Used for |
| ------------ | --------------- | -------- |
| `deno`       | All             | All commands |
| `sh`         | macOS and Linux | Type Check and Lint, which turn Deno's output into editor diagnostics |
| `powershell` | Windows         | Type Check and Lint, as above |

On Windows the plugin starts `deno.exe`. Install Deno:

- **macOS:** `brew install deno`, or the install script from deno.com.
- **Linux:** the install script from deno.com, or the package of your distribution if it has a
  current version.
- **Windows:** `winget install DenoLand.Deno`, or the PowerShell install script from deno.com.

The commands are written for Deno 2.

## Commands

| Command | What it does |
| ------- | ------------ |
| Deno: Run File | Saves the current file and runs `deno run <file>` in the terminal, from the file's folder. With the setting Allow all it runs `deno run --allow-all <file>`. |
| Deno: Test | Runs `deno test` in the terminal. |
| Deno: Run Task | Asks for a task name and runs `deno task <task>` in the terminal. |
| Deno: Type Check | Runs `deno check .` in the background and shows the errors in the editor. |
| Deno: Lint | Runs `deno lint --compact` in the background and shows the problems in the editor. |
| Deno: Format | Runs `deno fmt` in the background, which formats the files of the project. |

The project commands save all files first and run from the project folder.

**Where they appear.** Run File is available for `.js`, `.mjs`, `.cjs`, `.jsx`, `.ts`, `.mts`,
`.cts` and `.tsx` files, in the command palette and in the file, tab and editor menus. The project
commands are available when the project folder contains `deno.json` or `deno.jsonc`, and are in the
folder menu of the file tree. In such a project, JavaScript and TypeScript files also show Run File
and Test buttons on the plugin toolbar. Outside Deno projects the plugin adds no buttons, so the
buttons of the JavaScript & TypeScript plugin stay the only ones there.

**Run Task.** The task name is remembered for the project. Hold ⌥ (Alt on Windows and Linux)
while choosing the command to run another task.

**Type Check and Lint.** Deno prints each problem over several lines, with the location on its own
line. These two commands run Deno through `sh` or `powershell`, which add one line per problem
such as `/home/me/app/main.ts:1:7: error TS2322: Type 'string' is not assignable to type 'number'.`
Winc reads these lines and shows the problems as diagnostics. Type errors are errors, and lint
problems are warnings. The rest of Deno's output is kept, so the failure notification still shows
it.

## Settings

| Setting | Values | Default |
| ------- | ------ | ------- |
| Run File permissions | Prompt, Allow all | Prompt |

- **Prompt** runs the file without permission flags. Deno asks in the terminal the first time the
  program reads files, opens network connections, reads environment variables or starts programs.
- **Allow all** passes `--allow-all`, so the program runs without asking. Use it only for code you
  trust.

The setting applies to Run File only. Deno: Test and Deno: Run Task use the permissions given in
`deno.json` and in the task definitions.

## Problem locations

In the terminal output of Run File, Deno: Test and Deno: Run Task, stack frames such as
`at main (file:///home/me/app/main.ts:3:9)` and test locations such as
`add => ./main_test.ts:3:6` become links. Hold ⌘ (Ctrl on Windows and Linux) and click to open the
file at that line.

## Known limits

- Deno tasks cannot be listed in a menu. Use Run Task and type the name.
- Deno: Format rewrites the files on disk. It saves all files first, so unsaved edits are not
  overwritten.
- Run File needs a terminal for the permission prompts. If the terminal module is off, the command
  runs in the background, where Deno cannot ask and denies the access.
- In a remote project the commands run on the remote host, which needs Deno installed.
