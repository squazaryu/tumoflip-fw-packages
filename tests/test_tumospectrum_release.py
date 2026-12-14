"""TumoSpectrum upgrades use a narrow Module One package overlay."""

import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class TumoSpectrumReleaseTests(unittest.TestCase):
    def test_signal_workbench_is_explicitly_owned_by_module_one(self):
        policy = json.loads(
            (ROOT / "contracts/native-build-policy.json").read_text()
        )
        target = "apps/Module One/Signals/signal_workbench.fap"
        self.assertEqual(policy["allowedOverlays"].get("signal_workbench"), target)
        self.assertEqual(policy["overlayGroups"].get("signal_workbench"), "module_one")

    def test_dev022_remains_in_history_with_exact_asset_identity(self):
        policy = json.loads(
            (ROOT / "contracts/native-build-policy.json").read_text()
        )
        current = json.loads((ROOT / "contracts/current-releases.json").read_text())
        expected_history = {
            "tag": "fw-packages-dev-022",
            "revision": 22,
            "prerelease": True,
            "releaseId": "9b2edb16ee57b09a60058d9764633398620cc0ed24fca0db08aef83906dafa8b",
            "tagCommit": "192a6c88b9d7b1d9dfac8f15ced81261693be076",
            "sourceCommit": "9531d28b88970df05423c538cefd7966bd08e8af",
            "targetFirmwareTag": "t-dev-009-012",
            "targetFirmwareCommit": "9531d28b88970df05423c538cefd7966bd08e8af",
            "api": "88.14",
            "target": 7,
            "assets": {
                "fw-packages-dev-022-SHA256SUMS": "567e670c944f04c637ef497cf08bde812abe834ab15e2ecfe8f97da8da7f9f28",
                "tumoflip-packages.json": "2cc23946a5d34efac9b63cf9fda728f0c70dc19f32c8d082eed79c714cf8cf3e",
                "tumoflip-packages.zip": "b59ab74fdab578749cf36f5ca98672c282267fbf2b9a29f1b70c552b7b0a9feb",
            },
        }
        revision = current["channels"]["dev"]["revision"]
        self.assertGreaterEqual(revision, 23)
        self.assertNotIn("fw-packages-dev-022", policy["releasePlans"])

        lineage = json.loads((ROOT / "contracts/catalog-lineage.json").read_text())
        self.assertEqual(lineage["channels"]["dev"]["currentRevision"], revision)
        self.assertEqual(lineage["channels"]["dev"]["nextNativeRevision"], revision + 1)

        index = json.loads((ROOT / "catalog-index.json").read_text())
        self.assertEqual(index["channels"]["dev"]["current_revision"], revision)
        entry = next(
            item
            for item in index["channels"]["dev"]["releases"]
            if item["revision"] == 22
        )
        self.assertEqual(entry["tag"], "fw-packages-dev-022")
        self.assertEqual(entry["state"], "active")
        self.assertEqual(entry["release_id"], expected_history["releaseId"])
        self.assertEqual(
            entry["manifest_sha256"],
            expected_history["assets"]["tumoflip-packages.json"],
        )
        self.assertEqual(
            entry["archive_sha256"],
            expected_history["assets"]["tumoflip-packages.zip"],
        )
        self.assertEqual(entry["compatibility"], {"targets": [7], "api_majors": [88]})

    def test_current_dev_baseline_pins_exact_firmware_snapshot(self):
        baselines = json.loads((ROOT / "contracts/catalog-baselines.json").read_text())
        self.assertEqual(baselines["channels"]["dev"], {
            "firmwareTag": "t-dev-012-010",
            "firmwareVersion": "t-dev-012-010",
            "firmwareCommit": "c9515d50e121aad62fbba523a98b244e0363be90",
            "firmwareReleaseId": "64b02305aa19f4a3374fd6b1c0d0580d51f87e3ea3ec1be1b179dc6662e61bb9",
            "packageManifestSHA256": "96f21ae882ba7fe858adc10c621a8cc2cea976364720edcc728bd3f32d308b69",
            "packageZipSHA256": "559e992214270719ebaa153cf7610a1a19820b3f7e0589e19cfb208552ac86b6",
            "api": "88.25",
            "target": 7,
        })


if __name__ == "__main__":
    unittest.main()
