# Security hardening profiles and audit integrity

## CIS-inspired Linux profile

The optional `cis_baseline` role currently applies a conservative subset of
Linux kernel controls commonly mapped to CIS Level 1 server guidance:
ASLR, restricted kernel pointer exposure, restricted dmesg access, and
ptrace scope. It is intentionally opt-in; it is **not** a full CIS benchmark,
a compliance certification, or a replacement for a versioned CIS-CAT/OpenSCAP
assessment. Control IDs and exact applicability differ by distribution and
benchmark release.

Enable for a staged Linux inventory with:

```yaml
# group_vars/linux.yml
cis_baseline_enabled: true
cis_baseline_profile: level1_server
```

Run first with `--check --diff`, review changes, and test on disposable hosts.
Do not apply organization-specific Level 2 or workstation controls without
reviewing operational impact and exception requirements.

## Vulnerability scanning

The security workflow runs Trivy filesystem and configuration scans. Findings
at HIGH/CRITICAL severity fail the workflow; triage false positives and
upgrade vulnerable dependencies rather than suppressing broad classes.

## Audit report signing

Use `bash scripts/sign-audit-report.sh sign report.json /secure/path/private.pem`
and distribute the public key separately. The script requires private-key
file mode 0600 and creates a detached `.sig` file. Verify with
`bash scripts/sign-audit-report.sh verify report.json public.pem`.

A signature makes later modification detectable; it does not make a local file
immutable. For tamper-resistant retention, store report and signature in an
object store with versioning and retention lock/WORM enabled, restrict delete
permissions, and keep the signing key in a secrets manager or HSM. Never put
private keys in the repository or CI artifacts.
