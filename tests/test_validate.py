import contextlib
import importlib.util
import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

spec = importlib.util.spec_from_file_location(
    "plugin_validator", Path(__file__).parents[1] / "scripts/validate.py"
)
validator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validator)


class PluginValidationTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.plugin = self.root / "plugins/example"
        self.plugin.mkdir(parents=True)
        self.manifest = {
            "$schema": validator.EXPECTED_SCHEMA,
            "manifestVersion": 1,
            "type": "declarative",
            "id": "winc.example",
            "name": "Example",
            "winc": ">=0.2.713",
            "version": "1.0.0",
            "license": "Apache-2.0",
        }
        (self.plugin / "README.md").write_text("Example")
        (self.plugin / "LICENSE").write_text("License terms")

    def check(self):
        (self.plugin / "plugin.json").write_text(json.dumps(self.manifest))
        out = io.StringIO()
        with (
            patch.object(validator, "ROOT", self.root),
            contextlib.redirect_stderr(out),
            contextlib.redirect_stdout(out),
        ):
            result = validator.main()
        return result, out.getvalue()

    def test_optional_files_and_unused_assets_do_not_block(self):
        (self.plugin / "icons").mkdir()
        (self.plugin / "icons/unused.svg").write_text("svg")
        locales = self.plugin / "locales"
        locales.mkdir()
        (locales / "en-US.json").write_text('{"unused": "value"}')
        (locales / "zh-CN.json").write_text("{}")
        self.assertEqual(self.check()[0], 0)

    def test_untranslated_plugin_needs_no_locales(self):
        self.assertEqual(self.check()[0], 0)

    def test_partial_translation_does_not_block(self):
        self.manifest["name"] = "%name%"
        (self.plugin / "locales").mkdir()
        (self.plugin / "locales/en-US.json").write_text("{}")
        result, output = self.check()
        self.assertEqual(result, 0)
        self.assertIn("validated", output)

    def test_reserved_terminal_variables_are_rejected(self):
        env = {"WINC_TARGET": "${input:target}"}
        for value in (env, {"default": {}, "windows": env}):
            with self.subTest(env=value):
                self.manifest["contributes"] = {"commands": [{"id": "run", "env": value}]}
                result, output = self.check()
                self.assertEqual(result, 1)
                self.assertIn("WINC_TARGET", output)

    def test_shell_variables_belong_in_arguments_or_environment(self):
        command = {
            "id": "run",
            "command": {"default": "sh", "windows": "powershell"},
            "args": {
                "default": ["-c", 'echo "$1"', "sh", "${file}"],
                "windows": ["-Command", "echo $env:PLUGIN_FILE"],
            },
            "env": {"windows": {"PLUGIN_FILE": "${file}"}},
        }
        self.manifest["contributes"] = {"commands": [command]}
        self.assertEqual(self.check()[0], 0)
        command["args"]["windows"] = ["-Command", "echo ${file}"]
        result, output = self.check()
        self.assertEqual(result, 1)
        self.assertIn("interpolates Winc variables", output)

    def test_invalid_locale_value_blocks(self):
        locales = self.plugin / "locales"
        locales.mkdir()
        (locales / "en-US.json").write_text('{"name": 1}')
        result, output = self.check()
        self.assertEqual(result, 1)
        self.assertIn("en-US.json", output)

    def test_missing_required_file_blocks(self):
        (self.plugin / "LICENSE").unlink()
        result, output = self.check()
        self.assertEqual(result, 1)
        self.assertIn("missing LICENSE", output)


if __name__ == "__main__":
    unittest.main()
