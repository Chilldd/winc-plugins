# Markdown Export

English · [简体中文](README.zh-CN.md)

Export the current Markdown file to HTML, PDF or Word with [pandoc](https://pandoc.org). The
exported file is written next to the source file with the same name and opened when the export
finishes.

## Requirements

The plugin starts only one program, `pandoc`. Version 2.19 or later is required for HTML export.

| Platform | Install pandoc                                                     |
| -------- | ------------------------------------------------------------------ |
| macOS    | `brew install pandoc`, or the installer from pandoc.org            |
| Windows  | `winget install --id JohnMacFarlane.Pandoc`, or the installer      |
| Linux    | the `.deb` or `.tar.gz` from the pandoc releases page. Distribution packages such as `apt install pandoc` are often older than 2.19 |

PDF export also needs a PDF engine, chosen in the plugin settings.

| Engine      | What it needs                                                                                                                                                         |
| ----------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| xelatex     | A TeX distribution. macOS: `brew install --cask mactex` (or the smaller `basictex`). Windows: MiKTeX or TeX Live. Linux: `sudo apt install texlive-xetex texlive-fonts-recommended`, or the TeX Live packages of your distribution |
| lualatex    | The same TeX distributions. On Debian and Ubuntu also install `texlive-luatex`                                                                                        |
| pdflatex    | The same TeX distributions. It cannot typeset Chinese, Japanese or Korean text                                                                                        |
| typst       | pandoc 3.1.2 or later and Typst. macOS: `brew install typst`. Windows: `winget install --id Typst.Typst`. Linux: your package manager or the Typst releases page          |
| weasyprint  | WeasyPrint. macOS: `brew install weasyprint`. Linux: `pip install weasyprint` or your package manager. Windows: the standalone executable from the WeasyPrint releases   |
| wkhtmltopdf | wkhtmltopdf from wkhtmltopdf.org. Linux: `sudo apt install wkhtmltopdf`. The project is no longer maintained                                                         |

The engine program must be on the `PATH` that Winc sees. On macOS, programs installed after Winc
started are found after Winc restarts.

### Chinese, Japanese and Korean text in PDF

xelatex is the default because it can typeset CJK text when a CJK font is named. Add the font to
the front matter of the document:

```yaml
---
CJKmainfont: PingFang SC
---
```

Use `Microsoft YaHei` on Windows and `Noto Sans CJK SC` on Linux, or any installed CJK font. typst
and the HTML based engines (weasyprint, wkhtmltopdf) pick installed system fonts automatically.

## Commands

All commands are available for Markdown files from the command palette and from the context menus
of the file tree, the tab and the editor. Export to PDF and Export to HTML also have buttons on the
plugin toolbar of Markdown files. Each command saves the file first.

| Command        | Output                | Notes                                                                 |
| -------------- | --------------------- | --------------------------------------------------------------------- |
| Export to HTML | `<name>.html`         | A standalone page with images and styles embedded. The browser tab shows the file name |
| Export to PDF  | `<name>.pdf`          | Uses the PDF engine from the settings                                 |
| Export to Word | `<name>.docx`         | Opened with the default program for Word documents                    |

Relative image paths are resolved from the folder of the Markdown file. Front matter such as
`title`, `author` and `date` is used by pandoc as usual.

## Settings

| Setting    | Default | Description                                            |
| ---------- | ------- | ------------------------------------------------------ |
| PDF engine | xelatex | xelatex, lualatex, pdflatex, typst, weasyprint or wkhtmltopdf |

## Known limits

- An existing file with the same name is overwritten without asking.
- Untitled documents cannot be exported. Save the document first.
- In remote and WSL projects, pandoc and the PDF engine must be installed on the remote host.
- HTML export downloads remote images to embed them, so it needs network access when the document
  uses them.
- When an export fails, the notification shows the end of the pandoc output. A missing PDF engine
  shows as an error from pandoc naming the engine.
