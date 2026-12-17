# Bun

English · [简体中文](README.zh-CN.md)

Run JavaScript and TypeScript files with Bun, and run `bun test`, `bun install` and package
scripts in Bun projects. Winc already chooses a language server and a formatter for JavaScript and
TypeScript, so this plugin declares neither.

## Requirements

The plugin starts one program, `bun`. On Windows it starts `bun.exe`, which the official installer
provides. A Bun installed with `npm install --global bun` is started through a `bun.cmd` shim,
which this plugin does not use.

Install Bun:

- **macOS:** `brew install oven-sh/bun/bun`, or the install script from bun.sh.
- **Linux:** the install script from bun.sh.
- **Windows:** `winget install Oven-sh.Bun`, or the PowerShell install script from bun.sh.

## Commands

| Command | What it does |
| ------- | ------------ |
| Bun: Run File | Saves the current file and runs `bun run <file>` in the terminal, from the file's folder. |
| Bun: Test | Runs `bun test`, Bun's own test runner. |
| Bun: Install | Runs `bun install`. |
| Bun: Run Script | Asks for a script name and runs `bun run <script>`. |

The project commands save all files first and run in the terminal from the project folder.

**Where they appear.** Run File is available for `.js`, `.mjs`, `.cjs`, `.jsx`, `.ts`, `.mts`,
`.cts` and `.tsx` files, in the command palette and in the file, tab and editor menus. The project
commands are available when the project folder contains `bun.lock` or `bun.lockb`, and are in the
folder menu of the file tree. In such a project, JavaScript and TypeScript files also show Run File
and Test buttons on the plugin toolbar. Outside Bun projects the plugin adds no buttons, so the
buttons of the JavaScript & TypeScript plugin stay the only ones there. In a new project, run
`bun install` or `bun add <package>` once in the terminal. Bun writes `bun.lock` as soon as the
project has a dependency.

**Run Script.** The script name is remembered for the project. Hold ⌥ (Alt on Windows and Linux)
while choosing the command to run another script.

**Bun: Test and the JavaScript plugin.** Bun: Test runs `bun test`, which finds and runs the test
files itself. The JavaScript & TypeScript plugin also picks Bun in projects with `bun.lock`, but its
Test command runs `bun run test`, the `test` script in `package.json`.

## Problem locations

In the terminal output of all commands, stack frames such as
`at main (/home/me/app/index.ts:3:9)` become links. Hold ⌘ (Ctrl on Windows and Linux) and click
to open the file at that line.

## Known limits

- Package scripts cannot be listed in a menu. Use Run Script and type the name.
- In a remote project the commands run on the remote host, which needs Bun installed.
