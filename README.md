# Security & Compliance Toolkit — Ansible Playbook

Cross-platform deployment of the open-source security & compliance stack
to Linux, Windows, and macOS hosts.

## Structure

```
ansible-security-toolkit/
├── site.yml                          # Master playbook
├── requirements.yml                  # Pinned collection versions
├── .yamllint / .ansible-lint         # Lint configs
├── .github/workflows/ci.yml          # CI pipeline (lint + Molecule + macOS runner)
├── inventory/
│   └── hosts.ini                     # Example inventory (edit with real hosts)
├── docs/                             # Documentation and framework mappings
│   ├── Compliance_Framework_Mapping.md
│   └── Security_Compliance_OpenSource_Toolkit.md
├── scripts/                          # Standalone installer scripts (also usable on their own)
│   ├── report-converter.py           # Convert existing Markdown reports to JSON/HTML
│   ├── linux/install_security_tools.sh
│   ├── windows/install_security_tools.ps1
│   └── macos/install_security_tools.sh
└── roles/
    ├── linux_security/tasks/main.yml
    ├── linux_security/molecule/default/   # Molecule test scenario
    ├── windows_security/tasks/main.yml
    ├── windows_security/molecule/default/README.md  # Why Docker can't test this
    ├── macos_security/tasks/main.yml
    └── macos_security/molecule/default/README.md    # Why Docker can't test this
```

## Prerequisites

1. Ansible installed on your control node:
   ```
   pip install ansible --break-system-packages
   ```

2. Required collections:
   ```
   ansible-galaxy collection install -r requirements.yml
   ```

3. Connectivity:
   - **Linux/macOS targets**: SSH access (key-based auth recommended)
   - **Windows targets**: WinRM enabled — see
     https://docs.ansible.com/ansible/latest/os_guide/windows_setup.html

## Usage

1. Edit `inventory/hosts.ini` with your real host IPs/hostnames and credentials
   (use `ansible-vault` for secrets — do not commit plaintext passwords).

2. Run the full playbook:
   ```
   ansible-playbook -i inventory/hosts.ini site.yml
   ```

3. Run against a single OS group only:
   ```
   ansible-playbook -i inventory/hosts.ini site.yml --limit linux
   ansible-playbook -i inventory/hosts.ini site.yml --limit windows
   ansible-playbook -i inventory/hosts.ini site.yml --limit macos
   ```

4. Dry run (check mode) first, recommended before any production rollout:
   ```
   ansible-playbook -i inventory/hosts.ini site.yml --check
   ```

## What this does NOT do

Server/appliance-based tools are intentionally excluded from automated
install because they require dedicated infrastructure decisions
(sizing, storage, network placement):

- Wazuh manager (SIEM backend)
- HashiCorp Vault (secrets management backend)
- Keycloak (IAM/SSO backend)
- OpenVAS/Greenbone (vulnerability management backend)
- pfSense/OPNsense (firewall appliance)
- Elastic Stack / OpenSearch (log aggregation backend)

Each role prints guidance/links for these where relevant. Deploy these
separately, then point Linux/Windows/macOS agents (Wazuh agent, osquery,
etc.) at them.

## Idempotency

All tasks are written to be safely re-run (`ansible.builtin.apt`,
`win_chocolatey`, and `homebrew` modules are idempotent by design; shell-based
installer steps use `creates:` guards where possible).

## CI / Testing

The GitHub Actions workflow in `.github/workflows/ci.yml` runs on pushes to
`main` and hardening branches, and on pull requests targeting `main`.

| Job | What it validates | Runner |
|---|---|---|
| `python-and-shell` | Report-converter regression tests, Python compilation, Linux/macOS shell syntax, YAML parsing, Ansible collection installation, and playbook syntax | `ubuntu-latest` |
| `windows-script` | PowerShell parser validation of the standalone Windows installer | `windows-latest` |

These checks are static and syntax-level validation. They do not prove that
every installer succeeds on every supported operating-system release, nor do
they replace staged testing on disposable Linux, Windows, and macOS hosts.

### Optional local Molecule usage (Linux role)

The Linux role includes a Docker-based Molecule scenario. Run it from
`roles/linux_security` after installing the relevant dependencies:

```bash
pip install "molecule[docker]" ansible docker
ansible-galaxy collection install -r ../../../requirements.yml
molecule test
```

The container scenario intentionally skips systemd and host-firewall
configuration. Validate those controls on a disposable Linux VM before
production rollout. Windows and macOS role convergence also require native
or appropriately licensed test hosts; syntax checks alone are insufficient.

### Configuration files

- `requirements.yml` — Ansible collection dependencies.
- `.gitignore` — excludes Python bytecode, local inventories, and generated
  test/build artifacts.

## Reports

Every installation, scan, and playbook run generates reports in three formats
for audits and troubleshooting.

| Platform | Markdown | JSON | HTML |
|---|---|---|---|
| **Linux** (Ansible role) | `/var/log/security-toolkit/install-report.md` | `/var/log/security-toolkit/install-report.json` | `/var/log/security-toolkit/install-report.html` |
| **Linux** (standalone script) | `/var/log/security-toolkit/install-report-<timestamp>.md` | `/var/log/security-toolkit/install-report-<timestamp>.json` | `/var/log/security-toolkit/install-report-<timestamp>.html` |
| **macOS** (standalone script) | `/usr/local/var/log/security-toolkit/install-report-<timestamp>.md` | `/usr/local/var/log/security-toolkit/install-report-<timestamp>.json` | `/usr/local/var/log/security-toolkit/install-report-<timestamp>.html` |
| **Windows** (PowerShell script) | `C:\ProgramData\SecurityToolkit\Reports\install-report-<timestamp>.md` | `C:\ProgramData\SecurityToolkit\Reports\install-report-<timestamp>.json` | `C:\ProgramData\SecurityToolkit\Reports\install-report-<timestamp>.html` |

Report contents include:
- Installations performed (packages, tools, versions where available)
- Scan results (Lynis, AIDE, ClamAV freshclam)
- Service statuses (auditd, fail2ban, ufw, apparmor)
- Next steps and manual follow-ups

The HTML report includes styled sections for easy reading in a browser. The JSON report is machine-readable for integration with dashboards or audit tools.

### Batch converting existing reports

If you have existing Markdown reports from previous runs, convert them all to JSON and HTML with:

```bash
python3 scripts/report-converter.py /var/log/security-toolkit/
python3 scripts/report-converter.py /usr/local/var/log/security-toolkit/
python3 scripts/report-converter.py "C:/ProgramData/SecurityToolkit/Reports/"
```

The converter preserves the original Markdown file and writes `.json` and `.html` files in the same directory.

## Known Issues & Fixes Applied

- **macOS Homebrew detection**: Fixed to support both Apple Silicon (`/opt/homebrew/bin/brew`)
  and Intel Macs (`/usr/local/bin/brew`) by using `command -v brew` instead of a hardcoded path.
- **Windows Python install**: Fixed Chocolatey package from `python` (Python 2.7) to `python3`,
  and updated all pip invocations to use `python3 -m pip`.
- **Linux container testing**: Added container detection (`/run/.containerenv`) so the role
  gracefully skips systemd-dependent tasks when running inside Docker/Podman during CI.
