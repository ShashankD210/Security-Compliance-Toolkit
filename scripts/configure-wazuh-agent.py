#!/usr/bin/env python3
"""Set the Wazuh manager address in an existing agent ossec.conf safely."""
import argparse
import os
from pathlib import Path
import tempfile
import xml.etree.ElementTree as ET


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", required=True, type=Path)
    parser.add_argument("--manager", required=True)
    args = parser.parse_args()
    if any(ch.isspace() for ch in args.manager) or not args.manager:
        parser.error("--manager must be a hostname or IP without whitespace")
    if not args.config.is_file():
        parser.error(f"agent config not found: {args.config}")

    tree = ET.parse(args.config)
    root = tree.getroot()
    client = root.find("client")
    if client is None:
        client = ET.SubElement(root, "client")
    server = client.find("server")
    if server is None:
        server = ET.SubElement(client, "server")
    address = server.find("address")
    if address is None:
        address = ET.SubElement(server, "address")
    address.text = args.manager

    original_mode = args.config.stat().st_mode & 0o777
    backup = args.config.with_suffix(args.config.suffix + ".bak")
    if not backup.exists():
        backup.write_bytes(args.config.read_bytes())
        os.chmod(backup, original_mode)
    fd, temp_name = tempfile.mkstemp(dir=str(args.config.parent), prefix=".ossec.")
    try:
        with os.fdopen(fd, "wb") as stream:
            tree.write(stream, encoding="utf-8", xml_declaration=True)
        os.chmod(temp_name, original_mode)
        os.replace(temp_name, args.config)
    finally:
        if os.path.exists(temp_name):
            os.unlink(temp_name)
    print(f"Configured Wazuh manager {args.manager}; backup: {backup}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
