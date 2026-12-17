# GitLab

English · [简体中文](README.zh-CN.md)

Work with GitLab.com or a self-managed GitLab from Winc: publish a project as a new GitLab project,
clone one of your projects, open the project, the current file, its blame, the current commit,
merge requests, issues, pipelines or releases in the browser, copy a permalink to the current line,
check out a merge request, and share code as a snippet.

## Requirements

| Program    | Used for                                   | macOS and Linux                         | Windows                          |
| ---------- | ------------------------------------------ | --------------------------------------- | -------------------------------- |
| git        | every command                              | `xcode-select --install` or `brew install git`, `sudo apt install git` | `winget install --id Git.Git` |
| curl       | publishing and snippets                    | included in macOS, `sudo apt install curl` | not needed                     |
| glab       | cloning, and optional for the merge request of the current branch and checking out merge requests | `brew install glab`, the packages listed at gitlab.com/gitlab-org/cli | `winget install --id GLab.GLab` |
| sh         | runs the commands                          | included                                | not needed                       |
| PowerShell | runs the commands                          | not needed                              | included in Windows              |

Winc starts `sh` on macOS and Linux and `powershell` on Windows, and these run git, curl and glab.
On Linux, opening the browser uses `xdg-open`. Clone Project from GitLab needs the GitLab CLI,
signed in with `glab auth login` to the instance URL. For the other commands it is optional: when it
is installed and signed in, two of them use it as described below. It keeps its own sign-in and
never sees the token from the plugin settings.

### Instance URL

The GitLab instance URL setting is `https://gitlab.com` by default. For a self-managed GitLab, set
it to the address you open in the browser, for example `https://gitlab.example.com`, including the
path when GitLab runs under one, such as `https://example.com/gitlab`.

- Publishing, snippets and cloning always use this address.
- The browser commands read the host of the `origin` remote. A remote on the same host as the
  instance URL uses the instance URL, with its port and path. A remote on another host whose name
  contains `gitlab`, such as `gitlab.example.org`, opens `https://<host>`. Other hosts give a clear
  error.

### Access token

Publishing and snippets call the GitLab API with a token saved in the plugin settings. The token is
kept in the system credential store and is passed to curl through standard input, so it never
appears on a command line. It is only sent to the instance URL, never to a host taken from a
remote, and only over HTTPS. Redirects are not followed.

Create a personal access token under **Edit profile > Access tokens** with the `api` scope, for
example at <https://gitlab.com/-/user_settings/personal_access_tokens>. Creating a project in a
group needs at least the Developer role in that group, or whatever the group allows for project
creation.

Pushing never uses this token. It uses your own Git credentials, the credential helper for HTTPS
remotes or your SSH key for SSH remotes, so set those up as for any other GitLab project.

## Commands

The project commands are available when the project folder contains `.git` and the `origin`
remote, or any remote when there is no `origin`, is on the host of the instance URL or on a host
whose name contains `gitlab`. Publish to GitLab needs an open project. Clone Project from GitLab
works with or without an open project. The snippet commands work on any saved file.

| Command                              | What it does                                                       |
| ------------------------------------ | ------------------------------------------------------------------ |
| Publish to GitLab                    | Asks for a name, group, visibility and description, then creates the project and pushes. See below |
| Clone Project from GitLab            | Asks for one of your projects and a parent folder, clones the project there and opens it. See below |
| Open Project on GitLab               | Opens the project page                                             |
| Open File on GitLab                  | Opens the current file at the cursor line, linked to the current commit so the link stays valid. Also in the tab and editor menus |
| Copy GitLab Permalink                | Copies the same link to the clipboard instead of opening it. Also in the tab and editor menus |
| Open Blame on GitLab                 | Opens the blame view of the current file at the cursor line, for the current commit. Also in the tab and editor menus |
| Open Commit on GitLab                | Opens the current commit                                           |
| Create Merge Request                 | Pushes the current branch when it has no upstream, then opens the new merge request page with the branch as the source. Runs in the terminal so Git can ask for credentials |
| Open Merge Request for Current Branch | Opens the merge request of the current branch with `glab mr view --web`. Without glab, or when glab finds none, opens the merge request list filtered by the branch |
| Open Merge Requests on GitLab        | Opens the merge request list                                       |
| Check Out Merge Request              | Asks for a merge request number and checks it out in the terminal with `glab mr checkout`. Without a signed in glab, fetches `merge-requests/<number>/head` from `origin` into a local branch `mr-<number>` and checks it out |
| Open Issues on GitLab                | Opens the issues page                                              |
| New Issue on GitLab                  | Opens the page for a new issue                                     |
| Open Pipelines on GitLab             | Opens the CI/CD pipelines page                                     |
| Open Releases on GitLab              | Opens the releases page                                            |
| Create Snippet from Selection        | Uploads the selected text as a personal snippet named after the current file. Also in the editor menu when text is selected |
| Create Snippet from File             | Uploads the whole file as a personal snippet. Also in the tab and file tree menus |

The project menu, opened from the project name, has Publish to GitLab, Open Project, Create Merge
Request, Open Merge Request for Current Branch, Open Issues and Open Pipelines, grouped under
GitLab. The other commands are in the command palette.

The project path is read from the `origin` remote, with any number of groups, for example
`group/subgroup/project`. HTTPS, `git@host:group/project` and `ssh://` forms are understood, with or
without `.git`, including `altssh.gitlab.com` on port 443.

### Publish to GitLab

Runs in the terminal after a confirmation:

1. Stops if the project already has an `origin` remote.
2. Runs `git init` when the project has no `.git`.
3. Commits all files as "Initial commit" when there is no commit yet. Check `.gitignore` before
   publishing so that secrets and build output stay out.
4. Creates the project in the group you enter, or in your personal namespace when the group is
   empty. An empty name uses the project folder name, with characters GitLab does not allow
   replaced by `-`. The name is also the project path.
5. Adds `origin` with the HTTPS or SSH URL that GitLab reports, following the Remote protocol
   setting, and runs `git push -u origin HEAD`.

Name, group, visibility and description are asked every time. If GitLab refuses the request, the
message from GitLab is shown, for example "401 Unauthorized" or "has already been taken".

### Clone Project from GitLab

Runs in the background:

1. The Project menu lists the projects you own on the instance with
   `glab repo list --mine --output json`, the 100 most recently active, each with its description
   when that is short. Projects of groups you are only a member of are not listed.
2. The parent folder starts at your home folder and is remembered for the project.
3. Stops if the parent folder already has a file or folder with the path name of the project.
4. Clones with `glab repo clone` into a new folder named after the project path, over the Git
   protocol chosen for glab (`glab config get git_protocol`). Over HTTPS, Git signs in through
   glab for this clone, so private projects need no other Git credentials. A fork of yours also
   gets an `upstream` remote for its parent.
5. Opens the clone in this window when no folder is open, otherwise in a new window.

Over SSH, your SSH key must already work with the instance, because a background run cannot
answer a passphrase or host key prompt.

### Snippets

Both snippet commands ask for the visibility, private, internal or public, and confirm before
uploading. When the snippet is created, its link is copied to the clipboard and opened in the
browser.

## Settings

| Setting                    | Default              | Description                                          |
| -------------------------- | -------------------- | ---------------------------------------------------- |
| Access token               | not set              | The token described above                            |
| GitLab instance URL        | `https://gitlab.com` | The GitLab used for publishing, snippets, cloning and remotes on its host |
| Default project visibility | Private              | Preselected when publishing                          |
| Remote protocol            | HTTPS                | HTTPS or SSH URL for the `origin` of a published project |

## Known limits

- Open File, Copy Permalink and Open Blame need the file to be committed and the current commit to
  be on a remote branch, otherwise GitLab would show a missing page. The commands say so instead.
  The same holds for Open Commit.
- The links point to the cursor line. A range of lines from a selection is not linked.
- A self-managed GitLab whose SSH host differs from its web host, and whose name does not contain
  `gitlab`, is not recognized from an SSH remote. Use an HTTPS remote for such a project.
- Create Merge Request targets the default branch of the project. Pushing new commits to a branch
  that already has an upstream is left to you.
- Check Out Merge Request without glab cannot update an existing `mr-<number>` branch that has
  diverged. Delete or rename that branch first.
- Snippet content drops control characters other than tab, form feed and line breaks. Binary files
  cannot be uploaded. Creating snippets needs GitLab 13.5 or later.
- Clone Project from GitLab needs a GitLab CLI whose `repo list` has `--output json`. It lists only
  the 100 most recently active projects you own.
- In remote and WSL projects, git and curl must be installed on the remote host, and the browser
  opens on that host, so the browser commands are meant for local projects. Cloning runs glab there
  too, and the clone opens on that host. The parent folder does not start at the home folder there,
  so choose one.
- PowerShell 5.1 or later is required on Windows.
