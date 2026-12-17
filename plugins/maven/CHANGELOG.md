# Changelog

## 1.1.2

- Adopt the versioned plugin manifest and repository layout.

## 1.1.1

- Commands that run in the terminal on Windows receive their file, setting and input values again.
  Their environment variables now start with `PLUGIN_`, because Winc removes `WINC_` variables
  before it starts the terminal.

## 1.1.0

- Plugin toolbar buttons for Compile, Test and Run Goal in `pom.xml` and the XML, Java, Kotlin,
  Scala and Groovy files of Maven projects.
- Command and menu titles no longer end with an ellipsis.

## 1.0.0

- First release.
- Compile, Test, Package, Install, Clean, Verify, Run Goal…, Test Current Class and Dependency Tree.
- Maven Wrapper used when the project has one, and offline and batch mode settings.
- Compiler errors and warnings in the editor for Compile, Package and Verify.
