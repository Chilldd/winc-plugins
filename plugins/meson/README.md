# Meson

English · [简体中文](README.zh-CN.md)

Set up, compile and test Meson projects from Winc, and list their targets. Compiler errors and
warnings from GCC, Clang and MSVC, and Meson's own errors, appear as diagnostics in the editor.

## Requirements

The plugin starts `meson`, and `sh` (macOS and Linux) or `powershell` (Windows) for Setup. Meson
builds with Ninja, so Ninja and a C or C++ compiler must be installed too.

| Platform | Install Meson and Ninja |
| -------- | ----------------------- |
| macOS    | `brew install meson`, which also installs Ninja. `xcode-select --install` provides Clang |
| Linux    | Debian and Ubuntu: `sudo apt install meson ninja-build build-essential`. Fedora: `sudo dnf install meson ninja-build gcc gcc-c++` |
| Windows  | The MSI installer from the Meson releases on GitHub, which includes Ninja, or `py -m pip install meson ninja`. Add a compiler such as MinGW-w64 GCC or LLVM Clang |

Distribution packages may be older than the version a project asks for in `meson_version`. In that
case install Meson with pip. Compile needs Meson 0.54 or newer.

The programs must be on the `PATH` that Winc sees. On macOS, programs installed after Winc started
are found after Winc restarts.

## Commands

| Command | What it does |
| ------- | ------------ |
| Meson: Setup | Saves all files and runs `meson setup <build folder> --buildtype=<build type>` in the terminal, in the project folder. When the build folder is already set up, it adds `--reconfigure`, so a changed build type takes effect. |
| Meson: Compile | Saves all files and runs `meson compile` in the background, in the build folder. |
| Meson: Run Tests | Saves all files and runs `meson test --print-errorlogs` in the terminal, in the build folder. Meson compiles what changed before it runs the tests. |
| Meson: List Targets | Runs `meson introspect --targets --indent` in the build folder and opens the result as a new JSON document. |

**Where they appear.** The commands are available when the project folder contains `meson.build`.
All four are in the folder menu of the file tree. In such a project, `meson.build`,
`meson.options` and `meson_options.txt` show three plugin toolbar buttons: Set Up Build Folder for
Setup, Compile with Meson and Run Meson Tests. C and C++ files show the Compile with Meson button.
The plugin has no key binding. Run Setup once before the other commands, because they run inside
the build folder.

**Problems.** Compile shows compiler messages such as `../src/main.c:4:18: error: message` and
MSVC messages such as `..\src\main.c(4): error C2065: message` as diagnostics in the files. Meson
errors such as `meson.build:4:6: ERROR: Dependency "zlib" not found` appear at that line too. A new
run replaces the previous results. In the terminal output of Setup and Run Tests, the same
locations, test failures such as `../tests/test.c:12: Failure` and assertion messages become links.
Hold ⌘ (Ctrl on Windows and Linux) and click to open the file at that line.

## Settings

| Setting | Values | Default |
| ------- | ------ | ------- |
| Build folder | A path inside the project folder, such as `build` or `out/debug` | `build` |
| Build type | Debug, Debug optimized, Release, Minimum size, Plain | Debug |

The build folder must be inside the project folder, because Compile, Run Tests and List Targets run
in it and read the file paths in the output relative to it. Run Setup again after changing the
build type.

## Known limits

- The settings apply to all projects. A project that needs another build folder or build type
  needs the setting changed while working on it.
- Compile builds all default targets. To build a single target, run `meson compile <target>` in
  the terminal.
- With MSVC, Meson needs the Visual Studio developer environment. Start Winc from a Developer
  PowerShell, or use MinGW-w64 GCC or Clang.
- Assertion messages that name only a file name, such as `file unit.c, line 7` from the macOS C
  library, are read relative to the build folder and usually do not become links.
- In a remote project the commands run on the remote host, which needs Meson and Ninja installed.
