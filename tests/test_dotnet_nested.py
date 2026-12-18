import json
import os
import shutil
import stat
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOTNET_DIR = ROOT / "plugins" / "dotnet"
EXPECTED_PROJECT_FILES = [
    "*.csproj",
    "*.fsproj",
    "*.vbproj",
    "*.sln",
    "*.slnx",
    "*/*.csproj",
    "*/*.fsproj",
    "*/*.vbproj",
    "*/*.sln",
    "*/*.slnx",
]
AUTO_DETECT_COMMANDS = {
    "build": ["build", "--nologo", "-clp:NoSummary"],
    "test": ["test"],
    "clean": ["clean", "--nologo"],
    "restore": ["restore"],
}


class DotnetNestedProjectsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.manifest = json.loads((DOTNET_DIR / "plugin.json").read_text(encoding="utf-8"))
        cls.contributes = cls.manifest["contributes"]
        cls.commands = {cmd["id"]: cmd for cmd in cls.contributes["commands"]}
        cls.inputs = {inp["key"]: inp for inp in cls.contributes["inputs"]}
        cls.buttons = cls.contributes["buttons"]

    def test_project_commands_and_buttons_match_direct_subfolders(self) -> None:
        for cmd_id in ("run", "watch", "build", "test", "clean", "restore"):
            with self.subTest(command=cmd_id):
                self.assertEqual(
                    self.commands[cmd_id]["when"]["projectFiles"],
                    EXPECTED_PROJECT_FILES,
                )

        project_buttons = [
            btn for btn in self.buttons if btn["command"] in ("winc.dotnet.build", "winc.dotnet.test")
        ]
        self.assertEqual(len(project_buttons), 2)
        for btn in project_buttons:
            self.assertEqual(btn["when"]["projectFiles"], EXPECTED_PROJECT_FILES)

    def test_project_input_defaults_include_nested_candidates(self) -> None:
        defaults = self.inputs["project"]["default"]
        for pattern in ("*/*/*.csproj", "*/*/*.fsproj", "*/*/*.vbproj"):
            self.assertIn(pattern, defaults)

    def test_permissions_declare_sh_powershell_and_dotnet(self) -> None:
        self.assertEqual(
            self.manifest["permissions"],
            [
                {"kind": "process", "command": "sh"},
                {"kind": "process", "command": "powershell"},
                {"kind": "process", "command": "dotnet"},
            ],
        )

    def test_auto_detect_commands_have_cross_platform_scripts(self) -> None:
        for cmd_id in AUTO_DETECT_COMMANDS:
            with self.subTest(command=cmd_id):
                cmd = self.commands[cmd_id]
                self.assertIs(cmd["shell"], False)
                self.assertEqual(cmd["command"], {"default": "sh", "windows": "powershell"})
                self.assertIn("default", cmd["args"])
                self.assertIn("windows", cmd["args"])
                self.assertIn('"./$t"', cmd["args"]["default"][1])

    def _run_command_script(
        self,
        cmd_id: str,
        workdir: Path,
        exit_code: int = 0,
    ) -> subprocess.CompletedProcess[str]:
        cmd = self.commands[cmd_id]
        fake_bin = workdir / "_fake_bin"
        fake_bin.mkdir(exist_ok=True)
        env = os.environ.copy()

        if sys.platform == "win32":
            mock_dotnet = fake_bin / "dotnet.cmd"
            mock_dotnet.write_text(
                "@echo off\r\n"
                ":loop\r\n"
                "if \"%~1\"==\"\" goto :done\r\n"
                "echo ARG:%~1\r\n"
                "shift\r\n"
                "goto loop\r\n"
                ":done\r\n"
                f"exit /b {exit_code}\r\n",
                encoding="utf-8",
            )
            env["PATH"] = f"{fake_bin};{env.get('PATH', '')}"
            exe = shutil.which("powershell") or "powershell"
            argv = [exe, *cmd["args"]["windows"]]
        else:
            mock_dotnet = fake_bin / "dotnet"
            mock_dotnet.write_text(
                "#!/bin/sh\n"
                "for a in \"$@\"; do printf 'ARG:%s\\n' \"$a\"; done\n"
                f"exit {exit_code}\n",
                encoding="utf-8",
            )
            mock_dotnet.chmod(mock_dotnet.stat().st_mode | stat.S_IXUSR)
            env["PATH"] = f"{fake_bin}:{env.get('PATH', '')}"
            argv = ["sh", *cmd["args"]["default"]]

        return subprocess.run(
            argv,
            cwd=workdir,
            env=env,
            capture_output=True,
            text=True,
            check=False,
        )

    def _parse_args(self, stdout: str) -> list[str]:
        return [line.removeprefix("ARG:") for line in stdout.splitlines() if line.startswith("ARG:")]

    def test_all_auto_detect_commands_preserve_subcommand_and_args(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "nested_all_commands"
            sub = root / "Backend"
            sub.mkdir(parents=True)
            sln = sub / "Backend.sln"
            sln.write_text("", encoding="utf-8")

            for cmd_id, expected in AUTO_DETECT_COMMANDS.items():
                with self.subTest(command=cmd_id):
                    res = self._run_command_script(cmd_id, root)
                    self.assertEqual(res.returncode, 0, res.stderr)
                    args = self._parse_args(res.stdout)
                    self.assertEqual(args[0], expected[0])
                    self.assertEqual(Path(args[1]).resolve(), sln.resolve())
                    self.assertEqual(args[2:], expected[1:])

    def test_detect_script_behavior_and_edge_cases(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "top_level_wins_over_nested_sln"
            root.mkdir()
            (root / "Root.csproj").write_text("", encoding="utf-8")
            (root / "Backend").mkdir()
            (root / "Backend" / "Backend.sln").write_text("", encoding="utf-8")
            res = self._run_command_script("build", root)
            self.assertEqual(res.returncode, 0, res.stderr)
            self.assertEqual(self._parse_args(res.stdout), ["build", "--nologo", "-clp:NoSummary"])

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "nested_single_sln_with_spaces"
            sub = root / "My Api"
            sub.mkdir(parents=True)
            sln = sub / "My Api.sln"
            sln.write_text("", encoding="utf-8")
            (sub / "A.csproj").write_text("", encoding="utf-8")
            (sub / "B.csproj").write_text("", encoding="utf-8")
            res = self._run_command_script("build", root)
            self.assertEqual(res.returncode, 0, res.stderr)
            args = self._parse_args(res.stdout)
            self.assertEqual(args[0], "build")
            self.assertEqual(Path(args[1]).resolve(), sln.resolve())
            self.assertEqual(args[2:], ["--nologo", "-clp:NoSummary"])

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "nested_multiple_slns"
            (root / "Api").mkdir(parents=True)
            (root / "Web").mkdir(parents=True)
            (root / "Api" / "Api.sln").write_text("", encoding="utf-8")
            (root / "Web" / "Web.slnx").write_text("", encoding="utf-8")
            res = self._run_command_script("build", root)
            self.assertNotEqual(res.returncode, 0)
            self.assertIn("Multiple solution files", res.stderr)

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "nested_single_proj_ignores_hidden"
            (root / ".hidden").mkdir(parents=True)
            (root / ".hidden" / "Hidden.csproj").write_text("", encoding="utf-8")
            proj_dir = root / "Service"
            proj_dir.mkdir(parents=True)
            proj = proj_dir / "Service.csproj"
            proj.write_text("", encoding="utf-8")
            res = self._run_command_script("build", root)
            self.assertEqual(res.returncode, 0, res.stderr)
            args = self._parse_args(res.stdout)
            self.assertEqual(args[0], "build")
            self.assertEqual(Path(args[1]).resolve(), proj.resolve())
            self.assertEqual(args[2:], ["--nologo", "-clp:NoSummary"])

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "nested_multiple_projs"
            (root / "A").mkdir(parents=True)
            (root / "B").mkdir(parents=True)
            (root / "A" / "A.csproj").write_text("", encoding="utf-8")
            (root / "B" / "B.fsproj").write_text("", encoding="utf-8")
            res = self._run_command_script("build", root)
            self.assertNotEqual(res.returncode, 0)
            self.assertIn("Multiple project files", res.stderr)

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "no_matches_falls_back"
            root.mkdir()
            res = self._run_command_script("test", root)
            self.assertEqual(res.returncode, 0, res.stderr)
            self.assertEqual(self._parse_args(res.stdout), ["test"])

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "exit_code_propagates"
            sub = root / "App"
            sub.mkdir(parents=True)
            (sub / "App.csproj").write_text("", encoding="utf-8")
            res = self._run_command_script("restore", root, exit_code=37)
            self.assertEqual(res.returncode, 37)


if __name__ == "__main__":
    unittest.main()
