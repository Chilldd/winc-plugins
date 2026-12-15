#!/usr/bin/env python3
"""Validate all plugins in the winc-plugins repository."""

from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NON_PLUGIN_DIRS = {"shared-icons", "scripts"}
EXPECTED_SCHEMA = "https://winc.si/schema/plugin.schema.json"
WINC_VAR_RE = re.compile(
    r"\$\{(?:file|folder|workspace|input|setting|selection|cursor|env|line|word)(?::[^}]+)?\}"
)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    errors: list[str] = []

    readme_path = ROOT / "README.md"
    readme = readme_path.read_text(encoding="utf-8") if readme_path.exists() else ""

    shared_dir = ROOT / "shared-icons"
    shared_icons = (
        {f.name: sha256(f) for f in shared_dir.glob("*.svg")}
        if shared_dir.exists()
        else {}
    )
    used_shared: set[str] = set()

    plugin_dirs = sorted(
        p
        for p in ROOT.iterdir()
        if p.is_dir() and not p.name.startswith(".") and p.name not in NON_PLUGIN_DIRS
    )

    seen_ids: dict[str, str] = {}
    for pdir in plugin_dirs:
        name = pdir.name
        manifest_path = pdir / "plugin.json"
        if not manifest_path.exists():
            errors.append(f"[{name}] missing plugin.json")
            continue

        raw_json = manifest_path.read_text(encoding="utf-8")
        try:
            manifest = json.loads(raw_json)
        except json.JSONDecodeError as exc:
            errors.append(f"[{name}] invalid JSON in plugin.json: {exc}")
            continue

        if manifest.get("$schema") != EXPECTED_SCHEMA:
            errors.append(
                f"[{name}] $schema must be '{EXPECTED_SCHEMA}' (got {manifest.get('$schema')!r})"
            )

        pid = manifest.get("id")
        if not isinstance(pid, str) or not pid:
            errors.append(f"[{name}] missing or invalid id")
        else:
            if pid in seen_ids:
                errors.append(f"[{name}] duplicate plugin id '{pid}' (also in {seen_ids[pid]})")
            seen_ids[pid] = name
            if f"`{pid}`" not in readme:
                errors.append(f"[{name}] plugin id '{pid}' is missing from README.md")

        version = manifest.get("version")
        if not isinstance(version, str) or not version:
            errors.append(f"[{name}] missing or invalid version")

        for doc in ("OVERVIEW.md", "CHANGELOG.md"):
            if not (pdir / doc).exists():
                errors.append(f"[{name}] missing {doc}")

        changelog = pdir / "CHANGELOG.md"
        if changelog.exists() and isinstance(version, str):
            if version not in changelog.read_text(encoding="utf-8"):
                errors.append(f"[{name}] CHANGELOG.md does not mention version {version}")

        # Icons check
        icons_dir = pdir / "icons"
        referenced_icons = set(re.findall(r'"icons/([^"]+)"', raw_json))
        for icon in sorted(referenced_icons):
            icon_path = icons_dir / icon
            if not icon_path.exists():
                errors.append(f"[{name}] missing referenced icon: icons/{icon}")
        if icons_dir.exists():
            actual_icons = {f.name for f in icons_dir.iterdir() if f.is_file()}
            unused = sorted(actual_icons - referenced_icons)
            if unused:
                errors.append(f"[{name}] unused files in icons/: {unused}")
            for svg in sorted(icons_dir.glob("*.svg")):
                used_shared.add(svg.name)
                if svg.name not in shared_icons:
                    errors.append(f"[{name}] icons/{svg.name} missing from shared-icons/")
                elif shared_icons[svg.name] != sha256(svg):
                    errors.append(f"[{name}] icons/{svg.name} differs from shared-icons/{svg.name}")

        # Locales check
        locales_dir = pdir / "locales"
        if not locales_dir.exists():
            errors.append(f"[{name}] missing locales/ directory")
        else:
            locale_maps: dict[str, dict[str, object]] = {}
            for lf in sorted(locales_dir.glob("*.json")):
                try:
                    data = json.loads(lf.read_text(encoding="utf-8"))
                except json.JSONDecodeError as exc:
                    errors.append(f"[{name}] invalid JSON in locales/{lf.name}: {exc}")
                    continue
                if not isinstance(data, dict):
                    errors.append(f"[{name}] locales/{lf.name} must be a JSON object")
                    continue
                locale_maps[lf.name] = data

            if not locale_maps:
                errors.append(f"[{name}] no locale files in locales/")
            else:
                all_keys = set().union(*(d.keys() for d in locale_maps.values()))
                used_keys = set(re.findall(r'"%([^"%]+)%"', raw_json))
                for lname, lmap in locale_maps.items():
                    missing_parity = sorted(all_keys - lmap.keys())
                    if missing_parity:
                        errors.append(f"[{name}] locales/{lname} missing keys: {missing_parity}")
                    missing_used = sorted(used_keys - lmap.keys())
                    if missing_used:
                        errors.append(
                            f"[{name}] locales/{lname} missing referenced keys: {missing_used}"
                        )
                    unused_keys = sorted(lmap.keys() - used_keys)
                    if unused_keys:
                        errors.append(f"[{name}] locales/{lname} unused keys: {unused_keys}")

        # Snippets JSON check
        snippets_dir = pdir / "snippets"
        if snippets_dir.exists():
            for sf in sorted(snippets_dir.glob("*.json")):
                try:
                    json.loads(sf.read_text(encoding="utf-8"))
                except json.JSONDecodeError as exc:
                    errors.append(f"[{name}] invalid JSON in snippets/{sf.name}: {exc}")

        # Winc removes WINC_ variables before it starts a terminal, so commands must not set them
        for cmd in manifest.get("contributes", {}).get("commands", []):
            env = cmd.get("env")
            env_maps = (
                [v for v in env.values() if isinstance(v, dict)] or [env]
                if isinstance(env, dict)
                else []
            )
            reserved = sorted(
                {key for env_map in env_maps for key in env_map if key.startswith("WINC_")}
            )
            if reserved:
                errors.append(
                    f"[{name}] command '{cmd.get('id')}' sets reserved environment variables {reserved}"
                )

        # Guard against direct template variable interpolation inside sh -c / powershell -Command
        for cmd in manifest.get("contributes", {}).get("commands", []):
            program = cmd.get("command")
            programs = (
                {program}
                if isinstance(program, str)
                else set(program.values())
                if isinstance(program, dict)
                else set()
            )
            if not (programs & {"sh", "bash", "zsh", "powershell", "pwsh"}):
                continue
            args = cmd.get("args")
            arg_lists = (
                [args]
                if isinstance(args, list)
                else list(args.values())
                if isinstance(args, dict)
                else []
            )
            for arg_list in arg_lists:
                if not isinstance(arg_list, list):
                    continue
                for i, arg in enumerate(arg_list):
                    if (
                        isinstance(arg, str)
                        and i > 0
                        and arg_list[i - 1] in ("-c", "-Command")
                        and WINC_VAR_RE.search(arg)
                    ):
                        errors.append(
                            f"[{name}] command '{cmd.get('id')}' interpolates Winc variables directly in shell script"
                        )

    unused_shared = sorted(set(shared_icons) - used_shared)
    if unused_shared:
        errors.append(f"[shared-icons] unused icons: {unused_shared}")

    if errors:
        print(f"Validation failed with {len(errors)} error(s):", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(f"OK: validated {len(plugin_dirs)} plugins and {len(shared_icons)} shared icons.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
