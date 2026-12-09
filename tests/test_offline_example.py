"""Verify the offline consumer with source or clean-installed wheel."""

import json
import os
from pathlib import Path
import subprocess
import sys
import tomllib
import unittest

ROOT = Path(__file__).resolve().parents[1]


class OfflineConsumerTests(unittest.TestCase):
    def test_metadata_and_mask_survive_filtering(self):
        env = os.environ.copy()
        installed = env.get("LIB_SIG_TEST_INSTALLED") == "1"
        env["PYTHONPATH"] = str(ROOT / "src")
        flags = ["-I"] if installed else []
        result = subprocess.run(
            [sys.executable, *flags, str(ROOT / "examples/offline_signal.py")],
            env=env, capture_output=True, text=True, check=True, timeout=15,
        )
        self.assertEqual(result.stderr, "")
        data = json.loads(result.stdout)
        self.assertEqual(data["data_kind"], "synthetic")
        raw, out = data["input"], data["output"]
        self.assertEqual(out["source_id"], raw["source_id"])
        self.assertEqual(out["channels"], raw["channels"])
        self.assertEqual([ch["unit"] for ch in out["channels"]], ["uV", "m/s^2"])
        self.assertEqual(out["timebase"], raw["timebase"])
        self.assertEqual(out["sampling_rate_hz"], 4.)
        self.assertEqual(out["timestamps_s"], [1.25, 1.5, 1.75, 2.])
        self.assertEqual(out["mask"], [[True, True], [False, True], [False, True], [True, True]])
        self.assertEqual(out["samples"], [[3., 15.], [None, 25.], [None, 35.], [9., 45.]])
        self.assertEqual(raw["provenance"], [])
        self.assertEqual(len(out["provenance"]), 1)
        record = out["provenance"][0]
        self.assertEqual(record["operation"], "moving_average")
        self.assertEqual(json.loads(record["parameters_json"]), {"taps": [0.5, 0.5], "window": 2})
        self.assertEqual((record["input_sample_count"], record["output_sample_count"]), (5, 4))
        self.assertEqual(record["timestamp_policy"], "newest_input_sample")
        self.assertEqual(record["missing_policy"], "invalidate_complete_window_per_channel")
        self.assertEqual(record["group_delay_s"], 0.125)

    def test_package_version_and_public_api(self):
        component = json.loads((ROOT / "config/component.json").read_text())
        contract = json.loads((ROOT / "contracts/api.json").read_text())
        manifest = tomllib.loads((ROOT / "pyproject.toml").read_text())
        self.assertEqual(manifest["project"]["version"], component["version"])
        self.assertEqual(contract["api_version"], component["version"])
        self.assertIn(f'version: "{component["version"]}"', (ROOT / "CITATION.cff").read_text())
        self.assertEqual(manifest["project"]["name"], "lib-signals")
        self.assertEqual(manifest["project"]["license"], component["license_spdx"])
        installed = os.environ.get("LIB_SIG_TEST_INSTALLED") == "1"
        env = dict(os.environ, PYTHONPATH=str(ROOT / "src"))
        code = (
            "import json, lib_sig; "
            "from importlib.metadata import version; "
            "print(json.dumps([sorted(lib_sig.__all__), "
            + ("version('lib-signals')" if installed else "None") + "]))"
        )
        result = subprocess.run(
            [sys.executable, *(["-I"] if installed else []), "-c", code],
            env=env, capture_output=True, text=True, check=True, timeout=15,
        )
        symbols, version = json.loads(result.stdout)
        self.assertEqual(symbols, sorted(name.split(".")[-1] for name in contract["public_entrypoints"]))
        if installed:
            self.assertEqual(version, component["version"])


if __name__ == "__main__":
    unittest.main()
