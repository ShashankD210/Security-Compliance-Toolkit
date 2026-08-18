# Compliance Framework Mapping
### Open-Source Toolkit → PCI-DSS, SOC 2, HIPAA, ISO 27001

This maps the tools from the main toolkit guide to the control families they
help satisfy across four common frameworks. Use this as a starting point for
an audit narrative — auditors still expect documented policies, evidence
retention, and change management around these tools, not just installation.

---

## PCI-DSS v4.0

| Requirement | Control Area | Supporting Tools |
|---|---|---|
| Req 1 | Network security controls (firewalls) | pfSense/OPNsense, iptables/nftables, Windows Firewall, macOS Application Firewall |
| Req 2 | Secure configurations / no vendor defaults | OpenSCAP, CIS-CAT Lite, Ansible hardening roles, Lynis |
| Req 5 | Anti-malware | ClamAV, Windows Defender, Santa (macOS) |
| Req 6 | Secure development / vulnerability management | Semgrep, Bandit, OWASP ZAP, Trivy, Grype, OWASP Dependency-Check |
| Req 8 | Strong authentication | Keycloak, FreeIPA, OpenLDAP |
| Req 10 | Logging & monitoring | Wazuh, auditd, Sysmon, Elastic Stack/OpenSearch, Graylog |
| Req 11 | Regular security testing | OpenVAS/Greenbone, Nmap, OWASP ZAP, Trivy |
| Req 12 | Security policy & risk management | (process/documentation — not tool-driven) |

---

## SOC 2 (Trust Services Criteria)

| TSC | Control Area | Supporting Tools |
|---|---|---|
| CC6 (Logical Access) | Access control, authentication | Keycloak, OpenLDAP, FreeIPA |
| CC6.1 / CC6.6 | Encryption at rest/in transit | VeraCrypt, GPG, Vault, FileVault/BitLocker-equivalent policies |
| CC6.8 | Malware prevention | ClamAV, Santa, Windows Defender |
| CC7.1 / CC7.2 | Monitoring & incident detection | Wazuh, Suricata, Zeek, OSSEC |
| CC7.3 | Vulnerability & patch management | Trivy, Grype, OpenVAS, Lynis |
| CC8.1 | Change management | Ansible (this playbook), Chef InSpec (compliance-as-code) |
| A1.2 (Availability) | Backup & recovery | Restic, Bacula/Bareos, Duplicati |

---

## HIPAA Security Rule

| Safeguard | Control Area | Supporting Tools |
|---|---|---|
| §164.312(a) Access Control | Unique user ID, encryption, automatic logoff | Keycloak, VeraCrypt, GPG |
| §164.312(b) Audit Controls | Activity logging | Wazuh, auditd, Sysmon, OSQuery |
| §164.312(c) Integrity | Data alteration protection | AIDE (FIM), Wazuh FIM module |
| §164.312(e) Transmission Security | Encryption in transit | GPG, Vault (dynamic secrets), TLS termination on pfSense/OPNsense |
| §164.308(a)(1) Risk Analysis | Ongoing vulnerability assessment | OpenVAS, Trivy, Lynis, Nmap |
| §164.308(a)(7) Contingency Plan | Backup/disaster recovery | Restic, Bacula/Bareos |

*Note: HIPAA compliance also requires signed Business Associate Agreements (BAAs) and administrative safeguards that no tool alone satisfies — these are policy/process controls.*

---

## ISO/IEC 27001:2022 (Annex A control mapping)

| Annex A Control | Control Area | Supporting Tools |
|---|---|---|
| A.5.7 Threat intelligence | Threat monitoring | Wazuh, Suricata |
| A.8.7 Protection against malware | Anti-malware | ClamAV, Santa, Windows Defender |
| A.8.8 Management of technical vulnerabilities | Vuln scanning/patching | OpenVAS, Trivy, Grype, Lynis |
| A.8.9 Configuration management | Hardening baselines | OpenSCAP, CIS-CAT Lite, Ansible |
| A.8.12 Data leakage prevention | Secrets/DLP-adjacent | gitleaks, git-secrets, Vault |
| A.8.16 Monitoring activities | Log monitoring/SIEM | Wazuh, Elastic Stack, Graylog |
| A.8.23 Web filtering | Network security | pfSense/OPNsense, Suricata |
| A.8.24 Use of cryptography | Encryption | GPG, VeraCrypt, Vault |
| A.5.23 Cloud services security | Container/IaC scanning | Trivy, Grype, Semgrep |
| A.8.13 Information backup | Backup/recovery | Restic, Bacula/Bareos, Duplicati |

---

## How to Use This Mapping for an Audit

1. **Evidence collection**: Configure each tool to export logs/reports to a
   central, tamper-evident location (e.g., Wazuh indexer, or a write-once S3
   bucket) — auditors want retained evidence, not just "the tool is installed."
2. **Cadence**: Document scan/audit frequency (e.g., "Lynis runs weekly via
   cron, OpenVAS full scans run monthly") — most frameworks require evidence
   of *ongoing*, not one-time, activity.
3. **Ticketing linkage**: Tie vulnerability findings (Trivy/OpenVAS/ZAP) to a
   tracked remediation workflow (Jira, GitHub Issues, etc.) with SLAs —
   auditors will sample findings and ask to see the remediation trail.
4. **Policy documents**: Tools satisfy technical controls; you'll still need
   written policies (Access Control Policy, Incident Response Plan, Backup
   Policy, etc.) that reference these tools by name.
5. **Framework-specific gaps**: This mapping covers technical/logical
   controls only. Physical security, HR/personnel security, vendor risk
   management, and legal/contractual controls (BAAs, DPAs) are out of scope
   for any of the tools above and must be handled administratively.
