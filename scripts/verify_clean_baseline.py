#!/usr/bin/env python3
"""Fail when a Hermes home contains unapproved hub skills or user plugins."""

from __future__ import annotations

import argparse
import json
import re
import subprocess
from pathlib import Path


ALLOWED_LOCAL_SKILLS = {
    "project-manager",
    "engineering-handoff",
    "healthcare-data-guardrails",
    "hygeiarx-product-context",
}

# Hub installs remain denied by default. Each exception is pinned to the full
# resolver identifier so a same-named skill from another registry does not pass.
ALLOWED_HUB_SKILLS = {
    "official/creative/blender-mcp",
    "official/dogfood/adversarial-ux-test",
    "skills-sh/nousresearch/hermes-agent/popular-web-designs",
    "skills-sh/steipete/clawdis/notion",
    "official/autonomous-ai-agents/honcho",
    "skills-sh/google-labs-code/stitch-skills/design-md",
    "skills-sh/nousresearch/hermes-agent/google-workspace"
}


def skill_name(path: Path) -> str:
    text = path.read_text(encoding="utf-8", errors="replace")[:4000]
    match = re.search(r"(?m)^name:\s*['\"]?([^'\"\n]+)", text)
    return match.group(1).strip() if match else path.parent.name


def has_yaml_setting(text: str, section: str, key: str, expected: str) -> bool:
    """Check a simple top-level YAML mapping without loading executable tags."""
    in_section = False
    for raw_line in text.splitlines():
        line = raw_line.split("#", 1)[0].rstrip()
        if not line:
            continue
        if not raw_line[:1].isspace():
            in_section = line == f"{section}:"
            continue
        if in_section:
            match = re.match(rf"^[ \t]+{re.escape(key)}:\s*(\S+)\s*$", line)
            if match:
                return match.group(1).lower() == expected.lower()
    return False


def inspect_home(home: Path) -> list[str]:
    failures: list[str] = []
    skills = home / "skills"
    lock_path = skills / ".hub" / "lock.json"
    hub_paths: set[Path] = set()

    if lock_path.exists():
        lock = json.loads(lock_path.read_text(encoding="utf-8"))
        installed = lock.get("installed", {})
        unapproved_hub_skills = {
            name: item
            for name, item in installed.items()
            if item.get("identifier") not in ALLOWED_HUB_SKILLS
        }
        if unapproved_hub_skills:
            failures.append(
                f"{home}: unapproved hub-installed skills present: "
                + ", ".join(sorted(unapproved_hub_skills))
            )
        for item in installed.values():
            install_path = item.get("install_path")
            if install_path:
                hub_paths.add((skills / install_path).resolve())

    bundled: set[str] = set()
    manifest = skills / ".bundled_manifest"
    if manifest.exists():
        for line in manifest.read_text(encoding="utf-8", errors="replace").splitlines():
            if ":" in line:
                bundled.add(line.split(":", 1)[0].strip())

    if skills.exists():
        for descriptor in skills.rglob("SKILL.md"):
            name = skill_name(descriptor)
            resolved_parent = descriptor.parent.resolve()
            is_hub = any(
                resolved_parent == path or path in resolved_parent.parents
                for path in hub_paths
            )
            if not is_hub and name not in bundled and name not in ALLOWED_LOCAL_SKILLS:
                failures.append(f"{home}: unapproved local skill: {name} ({descriptor})")

    plugins = home / "plugins"
    if plugins.exists():
        plugin_dirs = sorted(p.name for p in plugins.iterdir() if p.is_dir())
        if plugin_dirs:
            failures.append(
                f"{home}: user/orphan plugin directories present: "
                + ", ".join(plugin_dirs)
            )

    desktop_plugins = home / "desktop-plugins"
    if desktop_plugins.exists() and any(desktop_plugins.iterdir()):
        failures.append(f"{home}: desktop plugin files are present")

    config = home / "config.yaml"
    if config.exists():
        text = config.read_text(encoding="utf-8", errors="replace")
        if not has_yaml_setting(text, "curator", "enabled", "false"):
            failures.append(f"{home}: curator.enabled is not explicitly false")
        if not has_yaml_setting(text, "skills", "guard_agent_created", "true"):
            failures.append(f"{home}: skills.guard_agent_created is not true")
        if not has_yaml_setting(text, "skills", "write_approval", "true"):
            failures.append(f"{home}: skills.write_approval is not true")

    return failures


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--home", type=Path, default=Path.home() / ".hermes")
    args = parser.parse_args()

    homes = [args.home]
    profiles = args.home / "profiles"
    if profiles.exists():
        homes.extend(sorted(p for p in profiles.iterdir() if p.is_dir()))

    failures: list[str] = []
    try:
        result = subprocess.run(
            ["hermes", "plugins", "list", "--user", "--json"],
            check=True,
            capture_output=True,
            text=True,
            timeout=20,
        )
        user_plugins = json.loads(result.stdout)
        if user_plugins:
            failures.append("registered user plugins present: " + json.dumps(user_plugins))
    except (OSError, subprocess.SubprocessError, json.JSONDecodeError) as exc:
        failures.append(f"could not audit registered plugins: {exc}")

    for home in homes:
        failures.extend(inspect_home(home))

    if failures:
        print("CLEAN BASELINE: FAIL")
        for failure in failures:
            print(f"- {failure}")
        return 1

    print("CLEAN BASELINE: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
