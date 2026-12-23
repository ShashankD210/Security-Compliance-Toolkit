# Security & Compliance Toolkit

An Ansible-based security baseline and audit toolkit for Debian/Ubuntu Linux,
Windows, and macOS. It includes standalone installers, report conversion, optional CIS-
inspired Linux controls, vulnerability scanning, and integration helpers.

## Quick start

```bash
python -m pip install ansible
ansible-galaxy collection install -r requirements.yml
# Edit inventory/hosts.ini; keep credentials in Ansible Vault or a secret store.
ansible-playbook -i inventory/hosts.ini site.yml --check --diff
ansible-playbook -i inventory/hosts.ini site.yml
```

Limit to one platform with `--limit linux`, `--limit windows`, or
`--limit macos`. Review the inventory and use a disposable staging host
before production. The playbook changes host security settings and installs
packages; do not run it blindly against production.

## Reproducible dependencies

`requirements.yml` pins every Ansible collection to an exact version. The Linux
role also pins Trivy and Grype releases in `roles/linux_security/defaults/main.yml`.
The Ansible Python package itself is not yet locked to an exact version; create
and test a Python dependency lock before production rollout.

## Optional CIS-inspired Linux profile

The Linux role currently supports Debian and Ubuntu only; it now fails fast on
other distributions instead of attempting incompatible apt tasks. The opt-in
`cis_baseline` role applies a conservative subset of kernel hardening settings
mapped to common CIS Level 1 server guidance.
Enable with `cis_baseline_enabled: true` in Linux group vars. The profile is
not a full CIS benchmark, certification, or complete audit; consult
[Security hardening](docs/SECURITY_HARDENING.md) and validate against the exact
distribution and benchmark version before use.

## Vulnerability scanning

GitHub Actions runs Trivy filesystem and IaC/configuration scans on pushes,
pull requests, weekly schedule, and manual dispatch. HIGH and CRITICAL
findings fail the scan. Review and remediate findings rather than globally
suppressing scanner output.

## Wazuh

The toolkit does not deploy the Wazuh manager. Deploy the manager separately,
install supported endpoint agents, then configure their manager address with
`scripts/configure-wazuh-agent.py`. See [Wazuh integration](docs/WAZUH_INTEGRATION.md).
No endpoint is enrolled or connected automatically by CI.

## Installation failure reports

Wrap a command to capture its exit status, combined output, and a JSON result:

```bash
python3 scripts/run-installation.py --report reports/result.json \
  --log reports/install.log -- ansible-playbook -i inventory/hosts.ini site.yml
```

The wrapper returns the installer's exit code. A non-zero result is recorded
as `failed`, with the last output lines printed for troubleshooting.

## Signed audit reports

```bash
chmod 600 /secure/path/audit-private.pem
bash scripts/sign-audit-report.sh sign reports/audit.json /secure/path/audit-private.pem
bash scripts/sign-audit-report.sh verify reports/audit.json /secure/path/audit-public.pem
```

Keep private keys outside the repository. Detached signatures detect changes;
for tamper-resistant retention, use versioned object storage with retention
lock/WORM and tightly scoped delete permissions. See
[Security hardening](docs/SECURITY_HARDENING.md).

## Development environment

Requirements: Docker Engine and Docker Compose v2.

```bash
docker compose -f compose.dev.yml build
docker compose -f compose.dev.yml run --rm toolkit-dev
```

The repository also includes a VS Code Dev Container definition.

## CI and native platform validation

GitHub Actions validates Python tests on Linux, Windows, and macOS; checks
shell/PowerShell syntax; installs pinned Ansible collections; validates YAML
and playbook syntax; and checks the development Compose configuration.
These are native-runner smoke/regression checks, not full privileged installer
convergence tests. The CI workflow uses Node 24-compatible GitHub Actions. Real integration testing still requires disposable,
licensed Windows/macOS hosts and a Linux VM.

## Scheduled assessments

The scheduled workflow runs weekly repository-level validation and publishes
a short-lived artifact. It does not connect to production endpoints. To assess
real hosts, run Ansible from a secured self-hosted runner with a protected
inventory, vaulted credentials, and an approved maintenance window.

## Reports and deployment guidance

Installer reports are generated locally by the platform roles/scripts.
Deployment, rollback, Wazuh, CIS profile scope, and signing limitations are
documented under `docs/`, including [the deployment and rollback runbook](docs/DEPLOYMENT_AND_ROLLBACK.md). GitHub Pages is not a deployment target: this is
infrastructure automation, not a static website.

## Release hardening follow-up

See [release gates and integration testing](docs/RELEASE_GATES_AND_INTEGRATION.md) and [CodeQL setup guidance](docs/CODEQL_SETUP.md). Hash-locked Python dependency refreshes are prepared by the reviewed workflow in `.github/workflows/dependency-lock.yml`.
