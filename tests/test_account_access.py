"""Verify the public build and optional account scan stay independent."""
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import scan_portfolio as scan


class AccountAccessTests(unittest.TestCase):
    def test_workflow_keeps_account_secret_out_of_push_job(self):
        workflow = (ROOT / ".github/workflows/portfolio-audit.yml").read_text(encoding="utf-8")
        public_job, rest = workflow.split("  sync-public-pages:", 1)[1].split("  private-portfolio-scan:", 1)
        self.assertNotIn("PORTFOLIO_AUDIT_TOKEN", public_job)
        self.assertNotIn("--allow-private", public_job)
        self.assertIn("scripts/build_public_pages.py", public_job)
        private_job = rest.split("  semantic-review:", 1)[0]
        self.assertIn("scan_portfolio.py --check-access", private_job)
        self.assertIn("if: steps.access.outputs.available == 'true'", private_job)
        self.assertIn("scripts/build_public_pages.py", private_job)

    def test_auth_failure_preserves_last_snapshot_without_publishing_error_text(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            snapshot = root / "snapshot.json"
            out, summary = root / "output", root / "summary"
            snapshot.write_text(json.dumps({
                "audit_status": "PASS", "generated_at": "2020-01-01",
                "coverage": {"status": "complete", "evidence_collected": 10},
            }), encoding="utf-8")
            env = {"GITHUB_TOKEN": "fixture", "GITHUB_OUTPUT": str(out),
                   "GITHUB_STEP_SUMMARY": str(summary)}
            with patch.dict(os.environ, env), patch.object(
                scan, "request_json", side_effect=RuntimeError("GitHub API 401: private details")
            ):
                for _ in range(2):
                    self.assertEqual(scan.account_preflight("owner", snapshot), 0)
            previous = json.loads(snapshot.read_text(encoding="utf-8"))
            self.assertEqual(previous["generated_at"], "2020-01-01")
            self.assertEqual(previous["audit_status"], "PARTIAL")
            self.assertEqual(previous["coverage"]["evidence_collected"], 10)
            self.assertEqual(previous["coverage"]["private_scan_status"], "blocked")
            self.assertEqual(previous["coverage"]["private_scan_issue"]["category"], "http-401")
            self.assertEqual(len(previous["coverage"]["reasons"]), 1)
            self.assertIn("available=false", out.read_text(encoding="utf-8"))
            self.assertIn("blocked", summary.read_text(encoding="utf-8"))
            for f in (snapshot, out, summary):
                self.assertNotIn("private details", f.read_text(encoding="utf-8"))

    def test_preflight_checks_owner_and_does_not_hide_service_errors(self):
        with patch.dict(os.environ, {"GITHUB_TOKEN": ""}):
            self.assertEqual(scan.account_access_issue("owner"), "missing-credential")
        with patch.dict(os.environ, {"GITHUB_TOKEN": "fixture"}):
            with patch.object(scan, "request_json", return_value={"login": "Owner"}):
                self.assertIsNone(scan.account_access_issue("owner"))
                self.assertEqual(scan.account_access_issue("someoneelse"), "wrong-account")
            with patch.object(scan, "request_json", side_effect=RuntimeError("GitHub API 500: error")):
                with self.assertRaises(RuntimeError):
                    scan.account_access_issue("owner")

    def test_legacy_demo_requires_opt_in_to_restore_a_record(self):
        source = (ROOT / "docs/showcase/cris/index.html").read_text(encoding="utf-8")
        self.assertIn('id="demo" href="https://cochranek.github.io/cris/?src=test"', source)
        self.assertIn("location.replace(document.getElementById('demo').href)", source)
        self.assertIn("'#recover=' + encodeURIComponent(code)", source)
        self.assertIn("default-src 'none'", source)
        self.assertNotIn("fetch(", source)
        self.assertNotIn("localStorage", source)
