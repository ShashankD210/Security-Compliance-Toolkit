import importlib.util
import unittest
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().parents[1] / "scripts" / "report-converter.py"
SPEC = importlib.util.spec_from_file_location("report_converter", MODULE_PATH)
converter = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(converter)


class ReportConverterTests(unittest.TestCase):
    def test_parse_sections(self):
        report = """# Report
Generated: 2026-12-23T10:00:00+05:30
Host: test-host
Script: test
## Installations
- [2026-12-23] installed scanner
## Scans
- [2026-12-23] scan completed
## Next Steps
- [2026-12-23] review findings
"""
        data = converter.parse_markdown_report(report)
        self.assertEqual(data["host"], "test-host")
        self.assertEqual(data["installations"], ["installed scanner"])
        self.assertEqual(data["scans"], ["scan completed"])
        self.assertEqual(data["next_steps"], ["review findings"])

    def test_html_escapes_untrusted_report_content(self):
        data = {
            "generated": "now",
            "host": '<img src=x onerror=alert(1)>',
            "script": "test",
            "status": "success",
            "installations": ["<script>alert(1)</script>"],
            "scans": ["<b>scan</b>"],
            "next_steps": ["<iframe src='x'>"],
            "raw_markdown": "<script>raw()</script>",
        }
        rendered = converter.generate_html(data)
        self.assertNotIn("<script>", rendered)
        self.assertNotIn("<img", rendered)
        self.assertIn("&lt;script&gt;", rendered)
        self.assertIn("&lt;img", rendered)


if __name__ == "__main__":
    unittest.main()
