# Make

English · [简体中文](README.zh-CN.md)

Build, clean and test Makefile projects with `make`. Compiler errors and warnings from GCC and
Clang appear as diagnostics in the editor.

## Requirements

The plugin starts only `make`. GNU Make is expected, and the compilers the Makefile calls must be
installed too.

| Platform | Install make |
| -------- | ------------ |
| macOS    | `xcode-select --install`. This provides GNU Make 3.81 together with Clang. For a newer version, `brew install make` provides `gmake`, which the plugin does not use |
| Linux    | Debian and Ubuntu: `sudo apt install build-essential`. Fedora: `sudo dnf install make gcc` |
| Windows  | `winget install ezwinports.make`, or `pacman -S make` in MSYS2 with its `usr\bin` folder on `PATH`. The program must be named `make.exe`. MinGW's `mingw32-make.exe` is not used |

The programs must be on the `PATH` that Winc sees. On macOS, programs installed after Winc started
are found after Winc restarts.

## Commands

| Command | What it does |
| ------- | ------------ |
| Make: Build | Saves all files and runs `make` in the background, in the project folder. |
| Make: Build Target | Asks for a target, saves all files and runs `make <target>` in the terminal. |
| Make: Clean | Runs `make clean` in the background. |
| Make: Test | Saves all files and runs `make test` in the terminal. |

Build Target and Test run in the terminal because targets such as `run` and test programs may print
output or read input.

**Where they appear.** The commands are available when the project folder contains `GNUmakefile`,
`makefile` or `Makefile`. All four are in the folder menu of the file tree. In such a project,
makefiles show two plugin toolbar buttons: Build Default Target for Build and Build Target. The
plugin has no key binding.

**Target.** Build Target asks for the target the first time and remembers it for the project. Hold
⌥ (Alt on Windows and Linux) while choosing the command to change it. A variable assignment such
as `DEBUG=1` works in place of a target.

**Problems.** Build shows compiler messages such as `src/util.c:3:10: error: message` and make's
own messages such as `Makefile:2: *** missing separator.  Stop.` as diagnostics in the files. A new
run replaces the previous results. Clean shows make's own messages. In the terminal output of Build
Target and Test, the same locations, test failures such as `test.c:12: Failure` and assertion
messages become links. Hold ⌘ (Ctrl on Windows and Linux) and click to open the file at that line.

## Parallel builds

make runs one job at a time by default. To build in parallel, set the environment variable
`MAKEFLAGS`, for example `export MAKEFLAGS=-j8` in your shell configuration. Winc loads the shell
configuration before it runs commands on macOS and Linux. On Windows, set it as a user environment
variable.

## Known limits

- Only the Makefile at the top of the project folder is used. A project whose Makefile is in a
  subfolder needs that subfolder opened as the project.
- File paths in the output are read relative to the project folder. Messages printed by a recursive
  make in a subfolder, after `make[1]: Entering directory`, may point at the wrong file when they
  use paths relative to that subfolder.
- Make: Test needs a `test` target in the Makefile. Projects that call it `check` can run it with
  Build Target.
- GNU Make 3.81 on macOS compares file times to the second, so a file saved within a second of the
  last build may be treated as up to date.
- In a remote project the commands run on the remote host, which needs make installed.
