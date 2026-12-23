# .NET

English · [简体中文](README.zh-CN.md)

Run, build, test, publish and watch C#, F# and Visual Basic projects with the `dotnet` command,
and run single C# files and F# scripts. Winc already chooses a language server and a formatter for
C# and F#, so this plugin declares neither.

## Requirements

The plugin starts `dotnet` (via `sh` on macOS and Linux, or `powershell` on Windows, for project
target auto-detection). Install the .NET SDK (not only the runtime):

- **macOS:** the installer from dot.net, or `brew install --cask dotnet-sdk`.
- **Linux:** the distribution package, for example `sudo apt install dotnet-sdk-10.0` on Ubuntu or
  `sudo dnf install dotnet-sdk-10.0` on Fedora, or the `dotnet-install.sh` script from dot.net.
- **Windows:** the installer from dot.net, or `winget install Microsoft.DotNet.SDK.10`.

Run C# File needs .NET 10 or later. The other commands work with any supported SDK.

## Commands

| Command | What it does |
| ------- | ------------ |
| .NET: Run C# File | Saves the current file and runs `dotnet run <file>` in the terminal, from the file's folder. |
| .NET: Run F# Script | Saves the current file and runs `dotnet fsi <file>` in the terminal, from the file's folder. |
| .NET: Run | Saves all files and runs `dotnet run --project <project file>` in the terminal, in the project folder. |
| .NET: Watch Run | Saves all files and runs `dotnet watch run --project <project file>` in the terminal, in the project folder. It restarts the app or applies hot reload when files change. |
| .NET: Build | Saves all files and runs `dotnet build` in the background, in the project folder or the detected subfolder. |
| .NET: Test | Saves all files and runs `dotnet test` in the terminal, in the project folder or the detected subfolder. |
| .NET: Clean | Runs `dotnet clean` in the background, in the project folder or the detected subfolder. |
| .NET: Restore | Saves all files and runs `dotnet restore` in the terminal, in the project folder or the detected subfolder. |
| .NET: Publish | Saves all files and runs `dotnet publish <project file> -c Release` in the terminal, in the project folder. |
| .NET: Publish to Folder | Saves all files and runs `dotnet publish <project file> -c Release -o <output folder>` in the terminal, in the project folder. |
| .NET: Publish with Profile | Saves all files and runs `dotnet publish <project file> -c Release -p:PublishProfileFullPath=<profile.pubxml>` in the terminal, in the project folder. |

**Where they appear.** Run C# File is available for `.cs` files. It has a button on the plugin
toolbar, the key binding `ctrl+alt+n` in C# documents, and an entry in the file, tab and editor
menus. Run F# Script is available for `.fsx` files, with a plugin toolbar button, `ctrl+alt+n` in
F# documents and the same menus. The project commands need a `.csproj`, `.fsproj`, `.vbproj`,
`.sln` or `.slnx` file in the project folder or a direct subfolder; Run, Build, Test, Clean,
Restore, Watch Run and Publish are in the folder menu of the file tree, while Publish to Folder
and Publish with Profile are available from the command palette.
In such a project, source files (`.cs`, `.fs`, `.fsi`, `.vb`, `.razor`) and project and solution
files also show Build and Test buttons on the plugin toolbar.

**Project file and publish inputs.** Run, Watch Run and the Publish commands ask for the project
file the first time. The default is the first `.csproj`, `.fsproj` or `.vbproj` file in the project
folder, then in `src/*/`, then in the other subfolders. Publish to Folder also asks for the target
output folder, and Publish with Profile asks for an existing `.pubxml` file (defaulting to the first
match in `Properties/PublishProfiles/`, `src/*/Properties/PublishProfiles/`, or
`*/Properties/PublishProfiles/`). Each choice is remembered for the project. Hold ⌥ (Alt on Windows
and Linux) while choosing the command to change it. This also works when the project folder holds
only a solution file.

**Problems.** Build shows compiler errors and warnings such as
`Program.cs(7,9): error CS0103: The name 'missing' does not exist in the current context` as
diagnostics in the files, for C#, F# and Visual Basic. A new run replaces the previous results. In
the terminal output of the other commands, these messages and stack trace lines such as
`at App.Program.Main() in /src/App/Program.cs:line 12` become links. Hold ⌘ (Ctrl on Windows and
Linux) and click to open the file at that line.

## Known limits

- Run C# File is meant for a standalone `.cs` file outside a project folder. For the files of a
  project, use Run.
- Build, Test, Clean and Restore run in the project folder. When the project folder has no
  solution or project file directly, they automatically detect a single `.sln`/`.slnx` (or, if
  none exists, a single `.csproj`/`.fsproj`/`.vbproj`) in a direct subfolder and run in that
  subfolder, so its `global.json` applies. When multiple project or solution files match at the top
  level or across direct subfolders, open one subfolder directly or run the command in the terminal
  with the file name.
- Stack trace links need English output. Localized .NET messages use other words.
- Restore and the first build may download NuGet packages.
- Publish commands always pass `-c Release`, and `dotnet publish` does not read `<Configuration>`
  from a `.pubxml` file. If you need another configuration, run `dotnet publish` in the terminal
  with an explicit `-c` option, for example
  `dotnet publish MyApp.csproj -c Debug -p:PublishProfile=FolderProfile`.
- In a remote project the commands run on the remote host, which needs the .NET SDK installed.
