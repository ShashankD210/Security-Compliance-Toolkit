import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "run-installation.py"
SPEC = importlib.util.spec_from_file_location("run_installation", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class InstallationWrapperTests(unittest.TestCase):
    def test_success_and_failure_report(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            old_argv = __import__("sys").argv
            try:
                __import__("sys").argv = [str(SCRIPT), "--report", str(root / "ok.json"),
                    "--log", str(root / "ok.log"), "--", __import__("sys").executable, "-c", "print('ok')"]
                self.assertEqual(MODULE.main(), 0)
                self.assertEqual(json.loads((root / "ok.json").read_text())["status"], "success")
                __import__("sys").argv = [str(SCRIPT), "--report", str(root / "bad.json"),
                    "--log", str(root / "bad.log"), "--", __import__("sys").executable, "-c", "raise SystemExit(7)"]
                self.assertEqual(MODULE.main(), 7)
                report = json.loads((root / "bad.json").read_text())
                self.assertEqual(report["status"], "failed")
                self.assertEqual(report["exit_code"], 7)
            finally:
                __import__("sys").argv = old_argv


if __name__ == "__main__":
    unittest.main()
