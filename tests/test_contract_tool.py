from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills" / "rive-app" / "scripts" / "create_runtime_contract.py"


class ContractToolTests(unittest.TestCase):
    def test_writes_expected_contract(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            output = Path(temp_dir) / "contract.json"
            subprocess.run(
                [
                    sys.executable,
                    str(SCRIPT),
                    "--name",
                    "Checkout button",
                    "--runtime",
                    "react",
                    "--renderer",
                    "rive",
                    "--artboard",
                    "Checkout",
                    "--state-machine",
                    "Interaction",
                    "--view-model",
                    "CheckoutVM",
                    "--output",
                    str(output),
                ],
                check=True,
                capture_output=True,
                text=True,
            )
            data = json.loads(output.read_text(encoding="utf-8"))
            self.assertEqual(data["schema_version"], 1)
            self.assertEqual(data["artifact"]["name"], "Checkout button")
            self.assertEqual(data["target"]["runtime"], "react")
            self.assertEqual(data["entrypoints"]["artboard"], "Checkout")
            self.assertEqual(data["entrypoints"]["view_model"], "CheckoutVM")

    def test_refuses_overwrite_without_force(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            output = Path(temp_dir) / "contract.json"
            base = [
                sys.executable,
                str(SCRIPT),
                "--name",
                "Example",
                "--runtime",
                "web",
                "--output",
                str(output),
            ]
            subprocess.run(base, check=True, capture_output=True, text=True)
            second = subprocess.run(base, capture_output=True, text=True)
            self.assertNotEqual(second.returncode, 0)
            self.assertIn("Refusing to overwrite", second.stderr)


if __name__ == "__main__":
    unittest.main()
