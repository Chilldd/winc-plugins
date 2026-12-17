# Gradle

[English](README.md) · 简体中文

构建、测试与运行 Gradle 项目。项目含有 Gradle Wrapper 时命令使用该 Wrapper，否则使用 `gradle`。运行与检查单个
Java 文件请同时安装 Java 插件。

## 所需程序

本插件会启动以下程序：

| 程序         | 系统           | 用途     |
| ------------ | -------------- | -------- |
| `sh`         | macOS 与 Linux | 全部命令 |
| `powershell` | Windows        | 全部命令 |

项目目录中含有 `./gradlew`（Windows 上为 `gradlew.bat`）且开启了「使用 Gradle Wrapper」时，脚本运行该文件，否则
运行 `gradle`。Gradle 需要 JDK，安装方式见 Java 插件。含有 Gradle Wrapper 的项目不需要安装 Gradle，但 Wrapper
首次运行时会下载 Gradle。没有 Wrapper 的项目须安装 Gradle：

- **macOS：** 执行 `brew install gradle`。
- **Linux：** 使用 gradle.org 提供的压缩包，或通过 SDKMAN 执行 `sdk install gradle`。发行版的软件包往往远低于
  当前版本。
- **Windows：** 执行 `scoop install gradle` 或 `choco install gradle`，或使用 gradle.org 提供的压缩包，并将其中
  的 `bin` 目录加入 `PATH`。

## 命令

| 命令 | 运行 | 方式 |
| ---- | ---- | ---- |
| Gradle：构建 | `gradle build` | 后台 |
| Gradle：测试 | `gradle test` | 终端 |
| Gradle：清理 | `gradle clean` | 终端 |
| Gradle：运行 | `gradle run` | 终端 |
| Gradle：运行任务 | `gradle <任务>`，任务由用户输入 | 终端 |
| Gradle：测试当前类 | `gradle <项目>:test --tests <类>` | 终端 |
| Gradle：列出任务 | `gradle tasks` | 终端 |
| Gradle：依赖 | `gradle dependencies` | 终端 |

全部命令先保存全部文件，再在项目目录中运行。设置对应的选项位于任务之前，例如 `./gradlew --console=plain build`。

**可用范围。** 项目目录中含有 `build.gradle`、`build.gradle.kts`、`settings.gradle` 或 `settings.gradle.kts`
时命令可用。除「测试当前类」外，命令均位于文件树的目录右键菜单中。「测试当前类」位于 `.java`、`.kt`、`.groovy`
与 `.scala` 文件的文件、标签与编辑区右键菜单中。在项目的构建脚本（`.gradle`、`.gradle.kts`）以及 `.java`、`.kt`、
`.groovy` 与 `.scala` 文件中，插件栏上还有「构建」「测试」与「运行」按钮。

**运行。** 应用了 `application` 插件的项目才有 `run` 任务。除非构建脚本为该任务设置了
`standardInput = System.in`，Gradle 不会将终端中的输入传给程序。

**运行任务。** 输入以空格分隔的任务与选项，例如 `:app:assemble -x test`。引号不会被解析，因此单个选项中不能
含有空格。任务按项目记住。选择命令时按住 ⌥（Windows 与 Linux 上为 Alt）即可输入其他任务。

**测试当前类。** 文件须位于 `src/test` 目录下。该命令运行文件所属项目的 `test` 任务，例如
`app/src/test/java/AppTest.java` 对应 `:app:test`，`src/test/java/AppTest.java` 对应 `:test`，并以文件名作为
类名。

**问题。** 「构建」将形如 `/home/me/app/src/main/java/App.java:12: error: cannot find symbol` 的 javac 错误与警告，
以及形如 `e: file:///home/me/app/src/main/kotlin/App.kt:3:5 Unresolved reference 'foo'.` 的 Kotlin 错误作为诊断
显示在相应文件中，再次运行时替换上一次的结果。运行失败时显示通知，内容为输出的末尾部分。在「测试」「运行」
「运行任务」与「测试当前类」的终端输出中，这类信息以及 Kotlin 警告（`w: …`）会成为链接。按住 ⌘（Windows 与
Linux 上为 Ctrl）点击即可打开文件并跳转到该行。

## 设置

| 设置 | 默认值 | 作用 |
| ---- | ------ | ---- |
| 使用 Gradle Wrapper | 开启 | 项目目录中存在 `gradlew` 时运行该文件。关闭时始终运行 `gradle`。 |
| 离线 | 关闭 | 传递 `--offline`，Gradle 只使用已缓存的依赖，不下载任何内容。 |
| 纯文本输出 | 开启 | 传递 `--console=plain`，每个任务单独占一行，不显示颜色与进度条。 |

## 已知限制

- 无法从输出中读出 Kotlin 警告以及非英文 javac 警告的级别，因此不将其显示为诊断。中文、日文与德文的 javac
  错误按错误显示。Kotlin 警告在终端中仍会成为链接。
- Kotlin 以 `file://` 地址报告路径。含有空格或其他转义字符的路径无法打开。
- 「测试当前类」假定项目路径与目录一致，例如 `include("libs:core")` 对应 `libs/core`。Android 项目的测试任务
  名称不同，请使用「运行任务」运行。
- 「依赖」只列出根项目的依赖。子项目请使用「运行任务」并输入 `:app:dependencies`。
- 只在项目目录中查找构建文件与 `gradlew`。不识别子目录中的 Gradle 项目。
- 在远程项目中，命令在远程主机上运行，远程主机须安装 JDK，以及 Gradle 或 Wrapper。
