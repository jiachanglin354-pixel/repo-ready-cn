from __future__ import annotations

import io
import json
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
sys.path.insert(0, str(SRC))

from repo_ready_cn.audit import audit_repository  # noqa: E402
from repo_ready_cn.cli import main  # noqa: E402


class AuditTests(unittest.TestCase):
    def test_empty_repository_scores_zero(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            result = audit_repository(directory)
        self.assertEqual(result.score, 0)
        self.assertEqual(result.maximum_score, 100)
        self.assertEqual(result.passed_checks, 0)

    def test_readme_and_license_are_detected(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "README.md").write_text("purpose\n" * 60, encoding="utf-8")
            (root / "LICENSE").write_text("license\n" * 30, encoding="utf-8")
            result = audit_repository(root)

        passed = {check.key for check in result.checks if check.passed}
        self.assertEqual(result.score, 35)
        self.assertEqual(passed, {"readme", "license"})

    def test_current_project_is_fully_ready(self) -> None:
        result = audit_repository(ROOT)
        self.assertEqual(result.score, 100)
        self.assertEqual(result.passed_checks, result.total_checks)

    def test_json_result_is_serializable(self) -> None:
        payload = audit_repository(ROOT).to_dict()
        serialized = json.dumps(payload, ensure_ascii=False)
        self.assertIn('"score": 100', serialized)

    def test_fail_below_returns_one(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            with redirect_stdout(io.StringIO()):
                exit_code = main([directory, "--fail-below", "1"])
        self.assertEqual(exit_code, 1)

    def test_module_entrypoint_outputs_json(self) -> None:
        completed = subprocess.run(
            [sys.executable, "-m", "repo_ready_cn", str(ROOT), "--format", "json"],
            cwd=ROOT,
            env={"PYTHONPATH": str(SRC)},
            check=True,
            capture_output=True,
            text=True,
        )
        payload = json.loads(completed.stdout)
        self.assertEqual(payload["score"], 100)

    def test_github_action_manifest_exposes_stable_inputs(self) -> None:
        manifest = (ROOT / "action.yml").read_text(encoding="utf-8")
        self.assertIn("using: composite", manifest)
        self.assertIn("fail-below:", manifest)
        self.assertIn("github.action_path", manifest)


if __name__ == "__main__":
    unittest.main()
