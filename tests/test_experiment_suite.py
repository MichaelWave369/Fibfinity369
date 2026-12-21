import unittest
from copy import deepcopy

from fibfinity369.evidence import canonical, sha
from fibfinity369.experiment_suite import IDS, MAX_BYTES, build_receipt, inspect_c09, verify


class Suites(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.receipt = build_receipt()

    def test_inventory_and_canonical_replay(self):
        rows = self.receipt["body"]["experiments"]
        self.assertEqual(tuple(row["id"] for row in rows), IDS)
        self.assertEqual(len(rows), 27)
        self.assertEqual([row["status"] for row in rows[-2:]], ["PINNED_PRIOR_EVIDENCE", "BACKEND_AND_BROWSER_EVIDENCE_SEPARATE"])
        self.assertTrue(verify(canonical(self.receipt))["pass"])

    def test_tamper_controls(self):
        altered = deepcopy(self.receipt)
        altered["body"]["experiments"][0]["evidence"]["largest_index"] = "0"
        with self.assertRaisesRegex(ValueError, "STALE_OR_TAMPERED_DIGEST"):
            verify(canonical(altered))
        altered["canonical_sha256"] = sha(altered["body"])
        with self.assertRaisesRegex(ValueError, "REPLAY_MISMATCH"):
            verify(canonical(altered))
        altered["body"]["resource_budget"]["max_path_depth"] = "2000"
        altered["canonical_sha256"] = sha(altered["body"])
        with self.assertRaisesRegex(ValueError, "BUDGET"):
            verify(canonical(altered))
        with self.assertRaisesRegex(ValueError, "DUPLICATE_KEY"):
            verify(b'{"body":null,"body":null}')
        with self.assertRaisesRegex(ValueError, "SIZE_LIMIT"):
            verify(b" " * (MAX_BYTES + 1))

    def test_observatory_backend_and_controls(self):
        inspected = inspect_c09()
        self.assertEqual(inspected["record"]["body"]["output"]["value"], "-8")
        self.assertTrue(all(inspected["controls"].values()))
        self.assertEqual(inspected["offline_browser_status"], "AWAITING_EVIDENCE")
