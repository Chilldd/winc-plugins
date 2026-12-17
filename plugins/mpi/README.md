# MPI

English · [简体中文](README.zh-CN.md)

Compile C and C++ files with the MPI compiler wrappers and run them on several processes.

## Requirements

The plugin starts `sh` (macOS and Linux) or `powershell` (Windows), and the MPI programs `mpicc`,
`mpicxx`, `mpirun` (macOS and Linux) and `mpiexec` (Windows).

| Platform | Install MPI                                                                            |
| -------- | -------------------------------------------------------------------------------------- |
| macOS    | `brew install open-mpi`, or `brew install mpich`                                       |
| Linux    | Debian and Ubuntu: `sudo apt install openmpi-bin libopenmpi-dev`, or `sudo apt install mpich libmpich-dev`. Fedora: `sudo dnf install openmpi openmpi-devel`, then `module load mpi/openmpi-x86_64` so the programs are on `PATH` |
| Windows  | Microsoft MPI (MS-MPI) provides `mpiexec`. MS-MPI has no `mpicc` or `mpicxx`, so MPI Compile and Run also needs compiler wrappers with those names on `PATH`, for example from Intel MPI. MPI Run Executable works with MS-MPI alone |

The programs must be on the `PATH` that Winc sees. On macOS, programs installed after Winc started
are found after Winc restarts.

## Commands

| Command             | Where                        | What it does |
| ------------------- | ---------------------------- | ------------ |
| MPI Compile and Run | Plugin toolbar button, file, tab and editor menus for `.c`, `.cpp`, `.cc`, `.cxx` and `.c++` files | Asks for the number of processes, saves the file, compiles it with `mpicc` (`.c`) or `mpicxx` (other extensions) into the system temporary folder (`$TMPDIR/winc-mpi/<name>` or `%TEMP%\winc-mpi\<name>.exe`), then runs `mpirun -np <N>` (`mpiexec -n <N>` on Windows) in the terminal. The program runs in the folder of the source file |
| MPI Run Executable | Folder menu                  | Asks for the number of processes and an existing executable, then runs it with `mpirun -np <N>` (`mpiexec -n <N>` on Windows) in the terminal, in the project folder |

The number of processes starts at the Number of processes setting. Check "Remember these values
for this project" in the dialog to stop asking. Hold Alt (⌥ on macOS) while choosing the command to
change remembered values.

C and C++ files show a Compile and Run with MPI button on the plugin toolbar, after the buttons of
the C & C++ plugin. The plugin has no key binding.

## Settings

| Setting                         | Values         | Default |
| ------------------------------- | -------------- | ------- |
| Number of processes             | 1 or more      | 4       |
| Allow more processes than cores | on or off      | off     |

Open MPI refuses to start more processes than the machine has cores and reports "not enough
slots". Turning on Allow more processes than cores passes `--oversubscribe` to `mpirun`. MPICH
allows this without an option and rejects `--oversubscribe`, so leave the setting off with MPICH.
The setting is not used on Windows.

## Known limits

- Only one source file is compiled, with the default flags of the compiler wrapper. Programs split
  over several files need a build system.
- MPI Compile and Run uses one temporary executable per file name. Running two files with the same
  name at the same time from different folders replaces the first executable.
- Programs run on the local machine only. Host files and other `mpirun` options are not offered.
