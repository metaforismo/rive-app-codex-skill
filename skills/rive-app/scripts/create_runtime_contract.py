#!/usr/bin/env python3
"""Create a versionable Rive designer-developer runtime contract."""

from __future__ import annotations

import argparse
import json
from datetime import date
from pathlib import Path


RUNTIMES = (
    "web",
    "react",
    "react-native",
    "flutter",
    "apple",
    "android",
    "unity",
    "unreal",
    "cpp",
    "embed",
    "other",
)


def build_contract(args: argparse.Namespace) -> dict:
    return {
        "schema_version": 1,
        "created": date.today().isoformat(),
        "artifact": {
            "name": args.name,
            "source_file": "",
            "source_revision": "",
            "riv_file": "",
            "riv_sha256": "",
        },
        "target": {
            "runtime": args.runtime,
            "runtime_version": "verify-current",
            "renderer": args.renderer,
            "platforms": [],
            "minimum_versions": {},
        },
        "entrypoints": {
            "artboard": args.artboard,
            "animation": "",
            "state_machine": args.state_machine,
            "view_model": args.view_model,
            "view_model_instance": args.instance,
        },
        "properties": [
            {
                "name": "exampleProperty",
                "type": "number",
                "direction": "runtime-to-rive",
                "owner": "application",
                "default": 0,
                "range_or_enum": "0..100",
                "units": "",
                "converter": "",
                "accessibility_binding": "",
                "notes": "Replace or remove this example.",
            }
        ],
        "interactions": [],
        "assets": {
            "strategy": "embedded",
            "external": [],
            "loading_state": "",
            "error_fallback": "",
        },
        "layout": {
            "fit": "contain",
            "alignment": "center",
            "responsive_layout": False,
            "supported_sizes": [],
            "device_pixel_ratio_handling": "",
        },
        "accessibility": {
            "reduced_motion": "",
            "semantics": [],
            "screen_reader_targets": [],
            "keyboard_or_focus": "",
        },
        "lifecycle": {
            "load": "",
            "cache": "",
            "pause_resume": "",
            "cleanup": "",
        },
        "verification": {
            "editor_states": [],
            "runtime_tests": [],
            "devices": [],
            "performance_budgets": {},
            "known_limitations": [],
        },
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--name", required=True, help="Artifact or feature name")
    parser.add_argument("--runtime", required=True, choices=RUNTIMES)
    parser.add_argument("--renderer", default="verify-current")
    parser.add_argument("--artboard", default="Main")
    parser.add_argument("--state-machine", default="State Machine 1")
    parser.add_argument("--view-model", default="")
    parser.add_argument("--instance", default="")
    parser.add_argument("--output", type=Path, help="Write JSON to this path; otherwise print")
    parser.add_argument("--force", action="store_true", help="Replace an existing output file")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    contract = build_contract(args)
    rendered = json.dumps(contract, indent=2, ensure_ascii=False) + "\n"
    if args.output is None:
        print(rendered, end="")
        return 0
    if args.output.exists() and not args.force:
        raise SystemExit(f"Refusing to overwrite {args.output}; pass --force to replace it")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(rendered, encoding="utf-8")
    print(args.output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
