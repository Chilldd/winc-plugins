import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOTNET_DIR = ROOT / "plugins" / "dotnet"
PROJECT_FILES = ["*.csproj", "*.fsproj", "*.vbproj", "*.sln", "*.slnx"]
LOCALE_REF_RE = re.compile(r"^%([A-Za-z][A-Za-z0-9._-]*)%$")


def collect_locale_keys(value, keys: set[str]) -> None:
    if isinstance(value, str):
        match = LOCALE_REF_RE.match(value)
        if match:
            keys.add(match.group(1))
    elif isinstance(value, list):
        for item in value:
            collect_locale_keys(item, keys)
    elif isinstance(value, dict):
        for item in value.values():
            collect_locale_keys(item, keys)


class DotnetPluginTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.manifest = json.loads((DOTNET_DIR / "plugin.json").read_text(encoding="utf-8"))
        cls.contributes = cls.manifest["contributes"]
        cls.commands = {cmd["id"]: cmd for cmd in cls.contributes["commands"]}
        cls.inputs = {inp["key"]: inp for inp in cls.contributes["inputs"]}
        cls.menus = cls.contributes["menus"]

    def test_publish_commands_use_release_configuration_without_shell(self) -> None:
        expected_args = {
            "publish": ["publish", "${input:project}", "-c", "Release"],
            "publish-to-folder": [
                "publish",
                "${input:project}",
                "-c",
                "Release",
                "-o",
                "${input:publishDir}",
            ],
            "publish-profile": [
                "publish",
                "${input:project}",
                "-c",
                "Release",
                "-p:PublishProfileFullPath=${input:publishProfile}",
            ],
        }

        for cmd_id, args in expected_args.items():
            with self.subTest(command=cmd_id):
                self.assertIn(cmd_id, self.commands)
                cmd = self.commands[cmd_id]
                self.assertEqual(cmd["command"], "dotnet")
                self.assertIs(cmd["shell"], False)
                self.assertEqual(cmd["args"], args)
                self.assertEqual(cmd["cwd"], "${project:root}")
                self.assertEqual(cmd["in"], "terminal")
                self.assertEqual(cmd["save"], "all")
                self.assertEqual(cmd["when"], {"projectFiles": PROJECT_FILES})
                self.assertEqual(cmd["problemPattern"], "run")

    def test_publish_inputs_are_cross_platform(self) -> None:
        publish_dir = self.inputs["publishDir"]
        self.assertEqual(publish_dir["type"], "folder")
        self.assertNotIn("default", publish_dir)

        publish_profile = self.inputs["publishProfile"]
        self.assertEqual(publish_profile["type"], "file")
        self.assertEqual(publish_profile["extensions"], ["pubxml"])
        self.assertTrue(publish_profile["default"])
        for candidate in publish_profile["default"]:
            self.assertNotIn("\\", candidate)
            self.assertTrue(candidate.endswith(".pubxml"))

    def test_publish_entry_exists_in_folder_menu(self) -> None:
        folder_commands = {
            menu["command"] for menu in self.menus if "folder" in menu.get("where", [])
        }
        self.assertIn("winc.dotnet.publish", folder_commands)
        self.assertNotIn("winc.dotnet.publish-to-folder", folder_commands)
        self.assertNotIn("winc.dotnet.publish-profile", folder_commands)

        plugin_id = self.manifest["id"]
        for menu in self.menus:
            prefix = f"{plugin_id}."
            self.assertTrue(menu["command"].startswith(prefix))
            self.assertIn(menu["command"].removeprefix(prefix), self.commands)

    def test_permissions_stay_limited_to_dotnet(self) -> None:
        self.assertEqual(
            self.manifest["permissions"],
            [{"kind": "process", "command": "dotnet"}],
        )

    def test_all_locale_keys_exist_in_en_and_zh(self) -> None:
        referenced: set[str] = set()
        collect_locale_keys(self.manifest, referenced)
        self.assertTrue(referenced)

        for locale_name in ("en-US.json", "zh-CN.json"):
            with self.subTest(locale=locale_name):
                data = json.loads((DOTNET_DIR / "locales" / locale_name).read_text(encoding="utf-8"))
                missing = sorted(referenced - set(data))
                self.assertEqual(missing, [])
                for key in referenced:
                    self.assertTrue(data[key].strip(), f"Empty translation for {key}")


if __name__ == "__main__":
    unittest.main()
