import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "configure-wazuh-agent.py"


class WazuhConfigTests(unittest.TestCase):
    def test_configures_manager_and_keeps_backup(self):
        with tempfile.TemporaryDirectory() as tmp:
            config = Path(tmp) / "ossec.conf"
            config.write_text("<ossec_config><client><server><address>old</address></server></client></ossec_config>")
            result = subprocess.run([sys.executable, str(SCRIPT), "--config", str(config),
                                     "--manager", "wazuh.example.test"], capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(ET.parse(config).findtext("./client/server/address"), "wazuh.example.test")
            self.assertTrue(Path(str(config) + ".bak").exists())


if __name__ == "__main__":
    unittest.main()
