# Meson

[English](README.md) · 简体中文

在 Winc 中配置、编译并测试 Meson 项目，并列出项目的目标。GCC、Clang 与 MSVC 输出的编译错误与警告，以及
Meson 自身的错误，会作为诊断显示在编辑器中。

## 所需程序

本插件启动 `meson`，并在「配置」中启动 `sh`（macOS 与 Linux）或 `powershell`（Windows）。Meson 使用 Ninja
构建，因此还须安装 Ninja 以及 C 或 C++ 编译器。

| 系统    | 安装 Meson 与 Ninja |
| ------- | ------------------- |
| macOS   | 执行 `brew install meson`，同时安装 Ninja。`xcode-select --install` 提供 Clang |
| Linux   | Debian 与 Ubuntu：执行 `sudo apt install meson ninja-build build-essential`。Fedora：执行 `sudo dnf install meson ninja-build gcc gcc-c++` |
| Windows | 使用 GitHub 上 Meson 发布页面提供的 MSI 安装程序（含 Ninja），或执行 `py -m pip install meson ninja`。另须安装 MinGW-w64 GCC 或 LLVM Clang 等编译器 |

发行版的软件包可能低于项目在 `meson_version` 中要求的版本，此时请使用 pip 安装 Meson。「编译」需要 Meson 0.54
或更高版本。

这些程序须位于 Winc 所见的 `PATH` 中。在 macOS 上，Winc 启动之后安装的程序须重新启动 Winc 才能找到。

## 命令

| 命令 | 作用 |
| ---- | ---- |
| Meson：配置 | 保存全部文件，在终端中于项目目录执行 `meson setup <构建目录> --buildtype=<构建类型>`。构建目录已配置时加上 `--reconfigure`，使更改后的构建类型生效。 |
| Meson：编译 | 保存全部文件，在后台于构建目录执行 `meson compile`。 |
| Meson：运行测试 | 保存全部文件，在终端中于构建目录执行 `meson test --print-errorlogs`。Meson 会先编译有改动的部分，再运行测试。 |
| Meson：列出目标 | 在构建目录中执行 `meson introspect --targets --indent`，并将结果作为新的 JSON 文档打开。 |

**可用范围。** 项目目录中含有 `meson.build` 时，这些命令可用。四个命令均位于文件树的目录右键菜单中。在这样的
项目中，`meson.build`、`meson.options` 与 `meson_options.txt` 的插件栏上显示三个按钮：「配置构建目录」对应
「配置」，以及「使用 Meson 编译」与「运行 Meson 测试」。C 与 C++ 文件的插件栏上显示「使用 Meson 编译」按钮。
本插件不提供快捷键。其他命令在构建目录中运行，因此请先运行一次「配置」。

**问题。** 「编译」将形如 `../src/main.c:4:18: error: message` 的编译器信息与形如
`..\src\main.c(4): error C2065: message` 的 MSVC 信息作为诊断显示在相应文件中。形如
`meson.build:4:6: ERROR: Dependency "zlib" not found` 的 Meson 错误同样显示在相应行上。再次运行时替换上一次
的结果。在「配置」与「运行测试」的终端输出中，上述位置、形如 `../tests/test.c:12: Failure` 的测试失败行以及
断言信息会成为链接。按住 ⌘（Windows 与 Linux 上为 Ctrl）点击即可打开文件并跳转到该行。

## 设置

| 设置 | 取值 | 默认值 |
| ---- | ---- | ------ |
| 构建目录 | 项目目录之内的路径，例如 `build` 或 `out/debug` | `build` |
| 构建类型 | 调试、调试（已优化）、发布、最小体积、无附加选项 | 调试 |

「编译」「运行测试」与「列出目标」在构建目录中运行，并按相对于该目录解析输出中的文件路径，因此构建目录须
位于项目目录之内。更改构建类型后，请重新运行「配置」。

## 已知限制

- 设置对全部项目生效。需要其他构建目录或构建类型的项目，须在处理该项目时修改设置。
- 「编译」构建全部默认目标。如需只构建一个目标，请在终端中执行 `meson compile <目标>`。
- 使用 MSVC 时，Meson 需要 Visual Studio 开发者环境。请从 Developer PowerShell 启动 Winc，或改用 MinGW-w64 GCC
  或 Clang。
- 只含文件名的断言信息，例如 macOS C 库输出的 `file unit.c, line 7`，按相对于构建目录解析，通常不会成为链接。
- 在远程项目中，命令在远程主机上运行，远程主机须安装 Meson 与 Ninja。
