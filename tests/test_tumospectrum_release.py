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
            "firmwareTag": "t-dev-012-013",
            "firmwareVersion": "t-dev-012-013",
            "firmwareCommit": "09638773b5ec96b64f66ebb167bb2024bfb23086",
            "firmwareReleaseId": "b50972d2e34a4b6f4358d089e4ae044076ae5968b9ce7988c26ba75126a17e6a",
            "packageManifestSHA256": "d460b52fb3235bf63550a69cc2b699aa9882bb82f03715e2d18cfba7bdd2f563",
            "packageZipSHA256": "afdada2769368eb3eaed6880119ace1b686004236ba0d2cb031a99db295deb16",
            "api": "88.25",
            "target": 7,
        })


if __name__ == "__main__":
    unittest.main()
