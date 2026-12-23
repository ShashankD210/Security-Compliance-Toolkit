#!/usr/bin/env bash
# Create/verify detached SHA-256 signatures for audit artifacts.
set -euo pipefail
usage() { echo "Usage: $0 sign|verify REPORT [PRIVATE_KEY|PUBLIC_KEY]" >&2; exit 2; }
[[ $# -ge 2 && $# -le 3 ]] || usage
mode="$1"; report="$2"; key="${3:-}"
[[ -f "$report" ]] || { echo "Report not found: $report" >&2; exit 2; }
command -v openssl >/dev/null || { echo "OpenSSL is required" >&2; exit 2; }
case "$mode" in
  sign)
    [[ -n "$key" && -f "$key" ]] || usage
    [[ "$(stat -c '%a' "$key" 2>/dev/null || stat -f '%Lp' "$key")" == "600" ]] || {
      echo "Private key permissions must be 600" >&2; exit 2;
    }
    openssl dgst -sha256 -sign "$key" -out "$report.sig" "$report"
    echo "Created detached signature: $report.sig"
    ;;
  verify)
    [[ -n "$key" && -f "$key" && -f "$report.sig" ]] || usage
    openssl dgst -sha256 -verify "$key" -signature "$report.sig" "$report"
    ;;
  *) usage ;;
esac
