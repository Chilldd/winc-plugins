# Docker

English · [简体中文](README.zh-CN.md)

Build, check and run Docker images, manage Docker Compose services and containers, and write
Dockerfiles and Compose files faster with snippets. The plugin uses the `docker` command. Dockerfiles
get Build and Build and Run buttons on the plugin toolbar, and Compose files get Compose Up and
Compose Down buttons.

## Requirements

The plugin starts these programs:

| Program      | Platform        | Used for                                               |
| ------------ | --------------- | ------------------------------------------------------ |
| `docker`     | all             | Every command                                          |
| `sh`         | macOS and Linux | Build and Run Dockerfile, Check Dockerfile, Run Image  |
| `powershell` | Windows         | Build and Run Dockerfile, Check Dockerfile, Run Image  |

`sh` and Windows PowerShell come with the system. Install Docker with Compose v2, the
`docker compose` subcommand. The old standalone `docker-compose` program is not used.

- **macOS:** Docker Desktop (`brew install --cask docker`), or another engine that provides the
  `docker` command, such as OrbStack or Colima.
- **Linux:** Docker Engine and the Compose plugin from docs.docker.com/engine/install, for example
  the `docker-ce`, `docker-buildx-plugin` and `docker-compose-plugin` packages. Add your user to the
  `docker` group so that `docker` works without `sudo`.
- **Windows:** Docker Desktop, for example `winget install Docker.DockerDesktop`.

The Docker daemon must be running before you use the commands. Check Dockerfile needs the BuildKit
builder with build checks, which Docker Desktop and Docker Engine 27 or later with Buildx provide.

## Commands

| Command | What it does |
| ------- | ------------ |
| Docker: Build Image | Saves all files and runs `docker build -t <tag> .` in the terminal, in the project folder. |
| Docker: Build Current Dockerfile | Saves the current file and runs `docker build -f <file> -t <tag> <context>` in the terminal. The build context is the Dockerfile's folder unless you choose another one. |
| Docker: Build and Run Dockerfile | Saves the current file, builds an image from it with the file's folder as the build context, then runs the image with `docker run --rm -it`. |
| Docker: Check Dockerfile | Saves the current file and runs `docker build --check` in the background. Build check warnings and syntax errors are shown in the editor. |
| Docker: Run Image | Runs `docker run --rm -it` in the terminal with the image and the ports you enter, each port as `-p`. The container is removed when it stops. |
| Docker: Compose Up | Saves all files and runs `docker compose up -d` in the terminal, in the project folder. |
| Docker: Compose Up (Attached) | Saves all files and runs `docker compose up` in the terminal, showing the services' output. Press Ctrl+C to stop them. |
| Docker: Compose Down | Runs `docker compose down`, which stops and removes the services' containers and networks. Volumes are kept. |
| Docker: Compose Logs | Runs `docker compose logs -f`. Press Ctrl+C to stop following. |
| Docker: Compose Restart Service | Asks for a service and runs `docker compose restart <service>`. |
| Docker: Compose Status | Runs `docker compose ps`. |
| Docker: List Containers | Runs `docker ps`, which lists the running containers. |
| Docker: Open Shell in Container | Asks for a container and runs `docker exec -it <container>` with `bash`, or `sh` when the image has no bash. |
| Docker: Prune Unused Data | Asks for confirmation, then runs `docker system prune` in the terminal, which lists what it removes and asks again. Volumes and tagged images that are not in use are kept. |

All commands except Check Dockerfile run in the terminal, so you can see the progress and type into
a running container.

**Where they appear.** Build Image needs `Dockerfile` in the project folder. The Compose commands
need `compose.yaml`, `compose.yml`, `docker-compose.yml` or `docker-compose.yaml` in the project
folder. Run Image needs any of these files. Build Current Dockerfile, Build and Run Dockerfile and
Check Dockerfile are available for Dockerfile documents (`Dockerfile`, `Containerfile`,
`Dockerfile.*`, `Containerfile.*` and `*.dockerfile`) and are in the file, tab and editor menus.
Compose Up, Compose Down and Compose Logs are in the same menus for Compose files. Build Image,
Compose Up and Compose Down are also in the folder menu of the file tree. List Containers, Open
Shell in Container and Prune Unused Data are always in the command palette.

**Toolbar.** A Dockerfile shows Build Image from Dockerfile and Build and Run Dockerfile on the plugin
toolbar. A Compose file in the project folder shows Compose Up and Compose Down.

**Inputs.** The image tag, build context, image, ports, service and container are asked when a
command needs them and remembered for the project. Hold ⌥ (Alt on Windows and Linux) while choosing
a command to change them.

**Problems.** When a build fails, Docker prints the Dockerfile and line of the failing instruction,
for example `Dockerfile:3`. In the terminal these lines become links. Hold ⌘ (Ctrl on Windows and
Linux) and click to open the Dockerfile at that line. Check Dockerfile turns each build check
warning, such as `JSONArgsRecommended`, and each Dockerfile syntax error into a diagnostic at its
line. A new run replaces the previous results.

## Snippets

Type a prefix and pick the snippet from the completion list, or use Insert Snippet in the command
palette.

**Dockerfile:** `syntax`, `multistage`, `node`, `python`, `go`, `rust`, `java`, `nginx` (static site),
`healthcheck`, `user` (Debian non-root user), `user-alpine`, `apt`, `apk`, `cache` (cache mount),
`secret` (secret mount), `copy-chown`, `entrypoint`, `arg`, `env` and `labels` (OCI labels).

**Compose files:** `compose` (a whole file), `compose-build`, `compose-image`, `compose-postgres`,
`compose-redis`, `compose-volume`, `compose-network`, `compose-healthcheck`, `compose-depends`
(`depends_on` with a condition), `compose-env`, `compose-bind`, `compose-watch`, `compose-resources`,
`compose-secret` and `compose-profiles`. The service snippets are meant to be inserted under
`services:`.

## Known limits

- Build Image always builds `Dockerfile` in the project folder, with the project folder as the
  build context. Use Build Current Dockerfile for other Dockerfiles.
- Build and Run Dockerfile and Check Dockerfile use the Dockerfile's own folder as the build
  context.
- Run Image and Build and Run Dockerfile do not mount volumes or set environment variables, and
  Build and Run Dockerfile publishes no ports. Describe those in a Compose file, or run `docker run`
  in the terminal.
- The image built by Build and Run Dockerfile has no tag. It is listed as `<none>` by
  `docker images`, and `docker image prune` removes it.
- Compose files must be in the project folder and use one of the four standard names. Other file
  names and profiles are not supported by the commands.
- The Compose snippets appear in every YAML file, since snippets cannot be limited to Compose
  files. Their prefixes all start with `compose`.
- In a remote project the commands run on the remote host, which needs Docker installed.
