# GitHub

English · [简体中文](README.zh-CN.md)

Work with github.com from Winc: publish a project as a new repository, clone one of your
repositories, open the repository, the current file, its blame, the current commit, pull requests,
issues, actions or releases in the browser, copy a permalink to the current line, check out a pull
request, and share code as a gist.

Only github.com is supported. GitHub Enterprise Server and other hosts are not.

## Requirements

| Program    | Used for                                   | macOS and Linux                         | Windows                          |
| ---------- | ------------------------------------------ | --------------------------------------- | -------------------------------- |
| git        | every command                              | `xcode-select --install` or `brew install git`, `sudo apt install git` | `winget install --id Git.Git` |
| curl       | publishing and gists                       | included in macOS, `sudo apt install curl` | not needed                     |
| gh         | cloning, and optional for the pull request of the current branch and checking out pull requests | `brew install gh`, `sudo apt install gh` | `winget install --id GitHub.cli` |
| sh         | runs the commands                          | included                                | not needed                       |
| PowerShell | runs the commands                          | not needed                              | included in Windows              |

Winc starts `sh` on macOS and Linux and `powershell` on Windows, and these run git, curl and gh. On
Linux, opening the browser uses `xdg-open`. Clone Repository from GitHub needs the GitHub CLI,
signed in with `gh auth login`. For the other commands it is optional: when it is installed and
signed in, two of them use it as described below. It keeps its own sign-in and never sees the
token from the plugin settings.

### Access token

Publishing and gists call the GitHub API with a token saved in the plugin settings. The token is
kept in the system credential store and is passed to curl through standard input, so it never
appears on a command line.

Create a token at <https://github.com/settings/tokens>:

- **Fine-grained token:** repository access "All repositories" with the Administration permission
  set to "Read and write" for publishing, and the Gists account permission set to "Read and write"
  for gists.
- **Classic token:** the `repo` scope for publishing (or `public_repo` for public repositories
  only) and the `gist` scope for gists.

Pushing never uses this token. It uses your own Git credentials, the credential helper for HTTPS
remotes or your SSH key for SSH remotes, so set those up as for any other GitHub repository.

## Commands

The repository commands are available when the project folder contains `.git` and the `origin`
remote, or any remote when there is no `origin`, is on github.com. Publish to GitHub needs an open
project. Clone Repository from GitHub works with or without an open project. The gist commands
work on any saved file.

| Command                    | What it does                                                                 |
| -------------------------- | ---------------------------------------------------------------------------- |
| Publish to GitHub          | Asks for a name, visibility and description, then creates the repository and pushes. See below |
| Clone Repository from GitHub | Asks for one of your repositories and a parent folder, clones the repository there and opens it. See below |
| Open Repository on GitHub  | Opens the repository page                                                   |
| Open File on GitHub        | Opens the current file at the cursor line, linked to the current commit so the link stays valid. Also in the tab and editor menus |
| Copy GitHub Permalink      | Copies the same link to the clipboard instead of opening it. Also in the tab and editor menus |
| Open Blame on GitHub       | Opens the blame view of the current file at the cursor line, for the current commit. Also in the tab and editor menus |
| Open Commit on GitHub      | Opens the current commit                                                    |
| Create Pull Request        | Pushes the current branch when it has no upstream, then opens the compare page for a new pull request. Runs in the terminal so Git can ask for credentials |
| Open Pull Request for Current Branch | Opens the pull request of the current branch with `gh pr view --web`. Without gh, or when gh finds none, opens the pull request list filtered by the branch |
| Open Pull Requests on GitHub | Opens the pull request list                                               |
| Check Out Pull Request     | Asks for a pull request number and checks it out in the terminal with `gh pr checkout`. Without a signed in gh, fetches `pull/<number>/head` from `origin` into a local branch `pr-<number>` and checks it out |
| Open Issues on GitHub      | Opens the issues page                                                       |
| New Issue on GitHub        | Opens the page for a new issue                                              |
| Open Actions on GitHub     | Opens the Actions page                                                      |
| Open Releases on GitHub    | Opens the releases page                                                     |
| Create Gist from Selection | Uploads the selected text as a gist named after the current file. Also in the editor menu when text is selected |
| Create Gist from File      | Uploads the whole file as a gist. Also in the tab and file tree menus       |

The project menu, opened from the project name, has Publish to GitHub, Open Repository, Create
Pull Request, Open Pull Request for Current Branch, Open Issues and Open Actions, grouped under
GitHub. The other commands are in the command palette.

Owner and repository are read from the `origin` remote. HTTPS, `git@github.com:owner/repo` and
`ssh://` forms are understood, with or without `.git`. Any other remote gives a clear error.

### Publish to GitHub

Runs in the terminal after a confirmation:

1. Stops if the project already has an `origin` remote.
2. Runs `git init` when the project has no `.git`.
3. Commits all files as "Initial commit" when there is no commit yet. Check `.gitignore` before
   publishing so that secrets and build output stay out.
4. Creates the repository. An empty name uses the project folder name, with characters GitHub
   does not allow replaced by `-`.
5. Adds `origin` with an HTTPS or SSH URL, following the Remote protocol setting, and runs
   `git push -u origin HEAD`.

Name, visibility and description are asked every time. If GitHub refuses the request, the message
from GitHub is shown, for example "Bad credentials" or "name already exists on this account".

### Clone Repository from GitHub

Runs in the background:

1. The Repository menu lists your own repositories with `gh repo list`, the 200 most recently
   pushed, each with its description when that is short. Repositories of organizations are not
   listed.
2. The parent folder starts at your home folder and is remembered for the project.
3. Stops if the parent folder already has a file or folder with the name of the repository.
4. Clones with `gh repo clone` into a new folder named after the repository, over the Git protocol
   chosen for gh (`gh config get git_protocol`, HTTPS unless changed). Over HTTPS gh signs in for
   Git itself, so private repositories need no other Git credentials. A fork also gets an `upstream`
   remote for its parent.
5. Opens the clone in this window when no folder is open, otherwise in a new window.

Over SSH, your SSH key must already work with github.com, because a background run cannot answer
a passphrase or host key prompt.

### Gists

Both gist commands ask whether the gist is public and confirm before uploading. Secret gists are
unlisted, but anyone with the link can open them. When the gist is created, its link is copied to
the clipboard and opened in the browser.

## Settings

| Setting                       | Default | Description                                         |
| ----------------------------- | ------- | --------------------------------------------------- |
| Access token                  | not set | The token described above                           |
| Default repository visibility | Private | Preselected when publishing                         |
| Remote protocol               | HTTPS   | HTTPS or SSH URL for the `origin` of a published project |

## Known limits

- github.com only.
- Open File, Copy Permalink and Open Blame need the file to be committed and the current commit to
  be on a remote branch, otherwise GitHub would show a missing page. The commands say so instead.
  The same holds for Open Commit.
- The links point to the cursor line. A range of lines from a selection is not linked.
- Open Pull Request for Current Branch and Check Out Pull Request use the branch and pull request
  of `origin`. For a fork, gh may pick the parent repository, as `gh pr view` does in the terminal.
- Check Out Pull Request without gh cannot update an existing `pr-<number>` branch that has
  diverged. Delete or rename that branch first.
- Create Pull Request compares the branch with the default branch of the repository. Pushing new
  commits to a branch that already has an upstream is left to you.
- Gist content drops control characters other than tab, form feed and line breaks. Binary files
  cannot be uploaded.
- Clone Repository from GitHub lists only repositories you own, not those of organizations or
  other users.
- In remote and WSL projects, git and curl must be installed on the remote host, and the browser
  opens on that host, so the browser commands are meant for local projects. Cloning runs gh there
  too, and the clone opens on that host. The parent folder does not start at the home folder there,
  so choose one.
- PowerShell 5.1 or later is required on Windows.
