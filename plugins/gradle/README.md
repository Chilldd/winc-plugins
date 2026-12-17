# Gradle

English · [简体中文](README.zh-CN.md)

Build, test and run Gradle projects. The commands use the project's Gradle Wrapper when it has one,
and `gradle` otherwise. For running and checking single Java files, install the Java plugin as well.

## Requirements

The plugin starts these programs:

| Program      | Platform        | Used for     |
| ------------ | --------------- | ------------ |
| `sh`         | macOS and Linux | All commands |
| `powershell` | Windows         | All commands |

The script runs `./gradlew` (`gradlew.bat` on Windows) when the project folder contains it and the
Use Gradle Wrapper setting is on, and `gradle` otherwise. Gradle needs a JDK, see the Java plugin for
how to install one. A project with a Gradle Wrapper needs no Gradle installation, but the wrapper
downloads Gradle on its first run. Install Gradle for projects without a wrapper:

- **macOS:** `brew install gradle`.
- **Linux:** the archive from gradle.org, or `sdk install gradle` with SDKMAN. Distribution
  packages are often far older than the current release.
- **Windows:** `scoop install gradle` or `choco install gradle`, or the archive from gradle.org with
  its `bin` folder added to `PATH`.

## Commands

| Command | Runs | Where |
| ------- | ---- | ----- |
| Gradle: Build | `gradle build` | Background |
| Gradle: Test | `gradle test` | Terminal |
| Gradle: Clean | `gradle clean` | Terminal |
| Gradle: Run | `gradle run` | Terminal |
| Gradle: Run Task | `gradle <tasks>`, with tasks you type | Terminal |
| Gradle: Test Current Class | `gradle <project>:test --tests <class>` | Terminal |
| Gradle: Tasks | `gradle tasks` | Terminal |
| Gradle: Dependencies | `gradle dependencies` | Terminal |

All commands save all files first and run in the project folder. The options from the settings
come before the tasks, for example `./gradlew --console=plain build`.

**Where they appear.** The commands are available when the project folder contains `build.gradle`,
`build.gradle.kts`, `settings.gradle` or `settings.gradle.kts`. All except Test Current Class are in
the folder menu of the file tree. Test Current Class is in the file, tab and editor menus of
`.java`, `.kt`, `.groovy` and `.scala` files. Build, Test and Run also have buttons on the plugin
toolbar in build scripts (`.gradle`, `.gradle.kts`) and in `.java`, `.kt`, `.groovy` and `.scala`
files of the project.

**Run.** The `run` task exists in projects that apply the `application` plugin. Gradle does not pass
terminal input to the program unless the build sets `standardInput = System.in` for the task.

**Run Task.** Type tasks and options separated by spaces, for example `:app:assemble -x test`.
Quotes are not interpreted, so a single option cannot contain spaces. The tasks are remembered for
the project. Hold ⌥ (Alt on Windows and Linux) while choosing the command to type other tasks.

**Test Current Class.** The file must be under a `src/test` folder. The command runs the `test` task
of the project that contains the file, for example `:app:test` for `app/src/test/java/AppTest.java`
or `:test` for `src/test/java/AppTest.java`, and names the class by the file name.

**Problems.** Build shows javac errors and warnings such as
`/home/me/app/src/main/java/App.java:12: error: cannot find symbol` and Kotlin errors such as
`e: file:///home/me/app/src/main/kotlin/App.kt:3:5 Unresolved reference 'foo'.` as diagnostics in the
files. A new run replaces the previous results. A failed run shows a notification with the end of
the output. In the terminal output of Test, Run, Run Task and Test Current Class these messages and
Kotlin warnings (`w: …`) become links. Hold ⌘ (Ctrl on Windows and Linux) and click to open the file
at that line.

## Settings

| Setting | Default | Effect |
| ------- | ------- | ------ |
| Use Gradle Wrapper | On | Run `gradlew` from the project folder when it exists. When off, always run `gradle`. |
| Offline | Off | Pass `--offline`, so Gradle uses only cached dependencies and downloads nothing. |
| Plain console output | On | Pass `--console=plain`, which prints each task on its own line without colors or progress bars. |

## Known limits

- Kotlin warnings and javac warnings in languages other than English are not shown as diagnostics,
  because their severity cannot be read from the output. javac errors in Chinese, Japanese and
  German are shown as errors. Kotlin warnings still become links in the terminal.
- Kotlin reports paths as `file://` addresses. A path with spaces or other escaped characters does
  not open.
- Test Current Class assumes that project paths follow the folders, as with
  `include("libs:core")` for `libs/core`. Android projects use other test task names. Run those
  with Run Task.
- Dependencies lists the dependencies of the root project only. Use Run Task with
  `:app:dependencies` for a subproject.
- Only the project folder is checked for the build files and `gradlew`. A Gradle project in a
  subfolder is not detected.
- In a remote project the commands run on the remote host, which needs a JDK and Gradle or a
  wrapper.
