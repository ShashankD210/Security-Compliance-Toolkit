#!/usr/bin/env python3
"""Run an installer/playbook and always write a machine-readable outcome report."""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
from pathlib import Path
import subprocess
import sys


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--report", type=Path, default=Path("installation-result.json"))
    parser.add_argument("--log", type=Path, default=Path("installation-output.log"))
    parser.add_argument("command", nargs=argparse.REMAINDER,
                        help="Command to execute; separate options with --")
    args = parser.parse_args()
    command = args.command[1:] if args.command[:1] == ["--"] else args.command
    if not command:
        parser.error("provide a command after --")

    started = dt.datetime.now(dt.timezone.utc)
    try:
        result = subprocess.run(command, text=True, stdout=subprocess.PIPE,
                                stderr=subprocess.STDOUT, check=False)
        output, code = result.stdout or "", result.returncode
        error = None
    except OSError as exc:
        output, code, error = str(exc), 127, str(exc)

    args.log.parent.mkdir(parents=True, exist_ok=True)
    args.log.write_text(output, encoding="utf-8")
    report = {
        "started_at": started.isoformat(),
        "finished_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "command": command,
        "status": "success" if code == 0 else "failed",
        "exit_code": code,
        "log_file": str(args.log),
        "error": error,
    }
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"{report['status']}: exit={code}; report={args.report}; log={args.log}")
    if code:
        print("Installer output (last 40 lines):", file=sys.stderr)
        print("\n".join(output.splitlines()[-40:]), file=sys.stderr)
    return code


if __name__ == "__main__":
    raise SystemExit(main())
