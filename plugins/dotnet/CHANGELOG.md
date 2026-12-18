# Changelog

## 1.2.0

- Support `.NET` solutions and projects placed in a direct subfolder of the workspace root.
- Automatically detect a single `.sln`/`.slnx` or project file in direct subfolders for Build,
  Test, Clean and Restore while preserving existing behavior for top-level projects.

## 1.1.1

- Adopt the versioned plugin manifest and repository layout.

## 1.1.0

- Plugin toolbar buttons for Run F# Script in `.fsx` files, and for Build and Test in source and
  project files of .NET projects.

## 1.0.0

- First release.
- Run C# File for single-file apps (.NET 10 and later) and Run F# Script with `dotnet fsi`.
- Run and Watch Run with a remembered project file, Build with diagnostics in the editor, Test,
  Clean and Restore.
