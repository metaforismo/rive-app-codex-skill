#!/usr/bin/env python3
"""Dependency-free repository and skill validation."""

from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "rive-app"


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def main() -> int:
    required = [
        ROOT / "README.md",
        ROOT / "LICENSE",
        ROOT / "TODO.md",
        ROOT / "assets" / "rive-learning-catalog.png",
        ROOT / "assets" / "rive-skill-showcase-editor.jpg",
        ROOT / "assets" / "showcase" / "orbit-control-source.svg",
        SKILL / "SKILL.md",
        SKILL / "agents" / "openai.yaml",
        SKILL / "scripts" / "create_runtime_contract.py",
    ]
    for path in required:
        if not path.is_file() or path.stat().st_size == 0:
            fail(f"missing or empty required file: {path.relative_to(ROOT)}")

    if (SKILL / "README.md").exists():
        fail("README.md must remain at repository level, not inside the skill")

    text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    lines = text.splitlines()
    if len(lines) >= 500:
        fail(f"SKILL.md has {len(lines)} lines; keep it under 500")
    match = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    if not match:
        fail("SKILL.md frontmatter is missing or malformed")
    keys = [line.split(":", 1)[0].strip() for line in match.group(1).splitlines() if ":" in line]
    if keys != ["name", "description"]:
        fail(f"SKILL.md frontmatter keys must be name, description; found {keys}")
    if "name: rive-app" not in match.group(1):
        fail("skill name must be rive-app")
    if "TODO" in text or "[TODO" in text:
        fail("placeholder TODO text remains in SKILL.md")

    link_pattern = re.compile(r"\[[^]]+\]\((references/[^)#]+\.md)\)")
    for relative in link_pattern.findall(text):
        if not (SKILL / relative).is_file():
            fail(f"broken SKILL.md reference: {relative}")

    refs = sorted((SKILL / "references").glob("*.md"))
    if len(refs) < 10:
        fail(f"expected comprehensive references, found only {len(refs)}")
    for ref in refs:
        ref_text = ref.read_text(encoding="utf-8")
        if "## Contents" not in ref_text and ref.name != "official-sources.md":
            fail(f"long-form reference lacks a Contents section: {ref.name}")

    yaml_text = (SKILL / "agents" / "openai.yaml").read_text(encoding="utf-8")
    for field in ("display_name:", "short_description:", "default_prompt:"):
        if field not in yaml_text:
            fail(f"agents/openai.yaml missing {field}")
    if "$rive-app" not in yaml_text:
        fail("default_prompt must explicitly mention $rive-app")

    print(f"OK: validated rive-app skill ({len(lines)} core lines, {len(refs)} references)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
