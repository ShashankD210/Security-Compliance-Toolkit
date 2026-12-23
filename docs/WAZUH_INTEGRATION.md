# Wazuh integration

The toolkit does not provision a Wazuh manager. Deploy and secure the manager
separately, then install the official Wazuh agent on each endpoint using the
package and enrollment procedure for that OS and your Wazuh release.

After agent installation, update the agent XML configuration:

```bash
python3 scripts/configure-wazuh-agent.py \
  --config /var/ossec/etc/ossec.conf \
  --manager wazuh-manager.example.internal
```

Typical configuration paths are `/var/ossec/etc/ossec.conf` on Linux and
macOS and `C:\\Program Files (x86)\\ossec-agent\\ossec.conf` on Windows.
The helper backs up the original file once, updates the XML manager address,
and atomically replaces the config. Run it with appropriate administrative
privileges. Restart the agent service after verifying the backup and config:
`systemctl restart wazuh-agent` on Linux; use the Wazuh agent service manager
on Windows/macOS as documented for the installed release.

For production, use Wazuh agent enrollment/authentication (never expose the
manager API publicly), TLS/network segmentation, unique agent identities,
and a supported manager/agent version pair. Confirm connectivity and agent
status in the Wazuh dashboard; this repository change does not enroll agents
or connect to a live manager automatically.
