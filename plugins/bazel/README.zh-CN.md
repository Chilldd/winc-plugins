# Bazel

[English](README.md) · 简体中文

在 Winc 中构建、测试并运行 Bazel 目标。GCC、Clang 与 MSVC 输出的编译错误与警告，以及 Bazel 对 `BUILD` 文件
报告的错误，会作为诊断显示在编辑器中。

## 所需程序

本插件启动 `sh`（macOS 与 Linux）或 `powershell`（Windows），由其在已安装 `bazelisk` 时运行 `bazelisk`，否则
运行 `bazel`。推荐使用 Bazelisk 启动器：它从项目的 `.bazelversion` 文件中读取 Bazel 版本，并在首次使用时下载
该版本。

| 系统    | 安装 Bazelisk |
| ------- | ------------- |
| macOS   | 执行 `brew install bazelisk`。Homebrew 会同时以 `bazelisk` 与 `bazel` 两个名称安装 |
| Linux   | 从 GitHub 上 Bazelisk 的发布页面下载 `bazelisk-linux-amd64` 或 `bazelisk-linux-arm64`，添加可执行权限，并以 `bazelisk` 为名放入 `PATH` |
| Windows | 执行 `winget install Bazel.Bazelisk`，或从 Bazelisk 的发布页面下载 `bazelisk-windows-amd64.exe`，并以 `bazelisk.exe` 为名放入 `PATH` |

以 `bazel` 为名安装的普通 Bazel 同样可用。含有 C 或 C++ 目标的项目还需要编译器，安装方式与 C 与 C++ 插件
相同。

这些程序须位于 Winc 所见的 `PATH` 中。在 macOS 上，Winc 启动之后安装的程序须重新启动 Winc 才能找到。

## 命令

| 命令 | 作用 |
| ---- | ---- |
| Bazel：构建全部 | 保存全部文件，在后台执行 `bazel build //...`。 |
| Bazel：测试全部 | 保存全部文件，在终端中执行 `bazel test --test_output=errors //...`，输出每个失败测试的日志。 |
| Bazel：构建目标 | 询问标签或目标模式，保存全部文件，在后台构建。 |
| Bazel：运行目标 | 询问可执行目标，保存全部文件，在终端中执行 `bazel run <目标>`，程序可以读取输入。 |

全部命令均在项目目录中运行，项目目录须为 Bazel 工作区的根目录。

**可用范围。** 项目目录中含有 `MODULE.bazel`、`WORKSPACE` 或 `WORKSPACE.bazel` 时，这些命令可用。四个命令均
位于文件树的目录右键菜单中。在工作区的 `BUILD`、`BUILD.bazel`、`WORKSPACE`、`MODULE.bazel` 与 `.bzl` 文件中，
插件栏上还有「构建全部」与「测试全部」按钮。

**目标。** 「构建目标」与「运行目标」在首次运行时询问 `//src:app` 这样的标签，并按项目分别记住。选择命令时
按住 ⌥（Windows 与 Linux 上为 Alt）即可修改。

**问题。** 「构建全部」与「构建目标」将形如 `src/main.cc:4:18: error: message` 的编译器信息、形如
`src/main.cc(4): error C2065: message` 的 MSVC 信息、形如 `src/Main.java:5: error: message` 的 javac 信息，以及
形如 `ERROR: /path/src/BUILD.bazel:8:8: no such target '//lib:nope'` 的 Bazel 信息作为诊断显示在相应文件中。
再次运行时替换上一次的结果。在「测试全部」与「运行目标」的终端输出中，上述位置、形如
`src/math_test.cc:9: Failure` 的测试失败行以及断言信息会成为链接。按住 ⌘（Windows 与 Linux 上为 Ctrl）点击
即可打开文件并跳转到该行。

## 已知限制

- 项目目录须为工作区的根目录。不识别子目录中的工作区。
- 对于主仓库中的文件，Bazel 输出相对于工作区根目录的路径。涉及外部仓库（位于 `external/` 下）中文件的信息
  无法打开文件。
- 项目中的首次构建会通过 Bazelisk 下载 Bazel 以及项目的依赖，可能耗时较长。
- 与在终端中使用时相同，Bazel 在命令结束后保留一个在后台运行的服务器进程。如需停止，请在终端中执行
  `bazel shutdown`。
- 在远程项目中，命令在远程主机上运行，远程主机须安装 Bazelisk 或 Bazel。
