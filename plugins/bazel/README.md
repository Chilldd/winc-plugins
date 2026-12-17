# Bazel

English · [简体中文](README.zh-CN.md)

Build, test and run Bazel targets from Winc. Compiler errors and warnings from GCC, Clang and MSVC,
and Bazel's own errors in `BUILD` files, appear as diagnostics in the editor.

## Requirements

The plugin starts `sh` (macOS and Linux) or `powershell` (Windows), which runs `bazelisk` when it
is installed and `bazel` otherwise. Bazelisk is the recommended launcher: it reads the Bazel version
from the project's `.bazelversion` file and downloads that version on first use.

| Platform | Install Bazelisk |
| -------- | ---------------- |
| macOS    | `brew install bazelisk`. Homebrew installs it as both `bazelisk` and `bazel` |
| Linux    | Download the `bazelisk-linux-amd64` or `bazelisk-linux-arm64` binary from the Bazelisk releases on GitHub, make it executable and put it on `PATH` as `bazelisk` |
| Windows  | `winget install Bazel.Bazelisk`, or download `bazelisk-windows-amd64.exe` from the Bazelisk releases and put it on `PATH` as `bazelisk.exe` |

A plain Bazel installation named `bazel` works too. Projects with C or C++ targets also need a
compiler, as for the C & C++ plugin.

The programs must be on the `PATH` that Winc sees. On macOS, programs installed after Winc started
are found after Winc restarts.

## Commands

| Command | What it does |
| ------- | ------------ |
| Bazel: Build All | Saves all files and runs `bazel build //...` in the background. |
| Bazel: Test All | Saves all files and runs `bazel test --test_output=errors //...` in the terminal, which prints the log of each failing test. |
| Bazel: Build Target | Asks for a label or target pattern, saves all files and builds it in the background. |
| Bazel: Run Target | Asks for an executable target, saves all files and runs `bazel run <target>` in the terminal, where the program can read input. |

All commands run in the project folder, which must be the Bazel workspace root.

**Where they appear.** The commands are available when the project folder contains `MODULE.bazel`,
`WORKSPACE` or `WORKSPACE.bazel`. All four are in the folder menu of the file tree. Build All and
Test All also have buttons on the plugin toolbar in `BUILD`, `BUILD.bazel`, `WORKSPACE`,
`MODULE.bazel` and `.bzl` files of the workspace.

**Targets.** Build Target and Run Target ask for a label such as `//src:app` the first time and
remember it for the project, each separately. Hold ⌥ (Alt on Windows and Linux) while choosing the
command to change it.

**Problems.** Build All and Build Target show compiler messages such as
`src/main.cc:4:18: error: message`, MSVC messages such as `src/main.cc(4): error C2065: message`,
javac messages such as `src/Main.java:5: error: message`, and Bazel messages such as
`ERROR: /path/src/BUILD.bazel:8:8: no such target '//lib:nope'` as diagnostics in the files. A new
run replaces the previous results. In the terminal output of Test All and Run Target, the same
locations, test failures such as `src/math_test.cc:9: Failure` and assertion messages become links.
Hold ⌘ (Ctrl on Windows and Linux) and click to open the file at that line.

## Known limits

- The project folder must be the workspace root. Workspaces in subfolders are not detected.
- Bazel prints paths relative to the workspace root for files of the main repository. Messages
  about files in external repositories, under `external/`, do not open a file.
- The first build in a project downloads Bazel through Bazelisk and the project's dependencies, so
  it may take a long time.
- Bazel keeps a server process running in the background after a command, as it does in a terminal.
  Run `bazel shutdown` in the terminal to stop it.
- In a remote project the commands run on the remote host, which needs Bazelisk or Bazel installed.
