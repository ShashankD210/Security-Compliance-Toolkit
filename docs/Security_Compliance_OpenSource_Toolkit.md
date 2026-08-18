# Security & Compliance Open-Source Toolkit
### Cross-Platform Reference Guide — Linux, Windows, macOS

This guide organizes open-source security and compliance tooling by function. For each category, cross-platform tools are listed first, followed by OS-specific recommendations.

---

## 1. Vulnerability Scanning & Management

| Tool | Platform | Purpose |
|---|---|---|
| **OpenVAS / Greenbone Community Edition** | Linux (scanner), scans all OS targets | Full vulnerability scanning suite |
| **Trivy** | Linux, Windows, macOS | Container, filesystem, IaC, and repo vulnerability scanning |
| **Nikto** | Cross-platform (Perl) | Web server vulnerability scanning |
| **OWASP Dependency-Check** | Cross-platform (Java/CLI) | Software Composition Analysis (SCA) for known CVEs in dependencies |
| **Grype** (Anchore) | Cross-platform | Container & filesystem vulnerability scanner |

---

## 2. SIEM, Logging & Monitoring

| Tool | Platform | Purpose |
|---|---|---|
| **Wazuh** | Agents for Linux, Windows, macOS; manager on Linux | SIEM, log analysis, file integrity monitoring, compliance (PCI-DSS, HIPAA, GDPR) |
| **Elastic Stack (ELK) / OpenSearch** | Cross-platform | Log aggregation, dashboards, alerting |
| **Graylog** | Cross-platform (server on Linux) | Centralized log management |
| **Suricata** | Linux, Windows, macOS | Network IDS/IPS and traffic analysis |
| **Zeek (formerly Bro)** | Linux, macOS (limited Windows support) | Network security monitoring |

---

## 3. Endpoint Detection & Hardening

### Cross-Platform
- **OSQuery** — SQL-based endpoint instrumentation for Linux, Windows, macOS; great for compliance queries and asset inventory.
- **Wazuh Agent** — Also doubles as an EDR-lite with FIM (File Integrity Monitoring) and rootkit detection.

### Linux-Specific
- **Lynis** — Security auditing and hardening compliance scanner (CIS-based).
- **AIDE (Advanced Intrusion Detection Environment)** — File integrity monitoring.
- **ClamAV** — Open-source antivirus engine.
- **auditd** — Kernel-level audit logging (native, but essential for compliance).
- **rkhunter / chkrootkit** — Rootkit detection.
- **AppArmor / SELinux** — Mandatory access control frameworks.

### Windows-Specific
- **Sysmon (Microsoft Sysinternals)** — Detailed system activity logging (free, not GPL but widely used in OSS security stacks).
- **OSSEC** — Host-based intrusion detection with strong Windows agent support.
- **Windows Defender + PowerShell hardening scripts** (via **Microsoft Security Compliance Toolkit**, freely distributed).
- **Autoruns / Process Explorer / Process Monitor (Sysinternals Suite)** — Free forensic and monitoring tools.

### macOS-Specific
- **Santa (Google)** — Binary allowlisting/blocklisting and execution monitoring.
- **osquery** (same as above, strong macOS support).
- **KnockKnock / BlockBlock (Objective-See)** — Persistence and malware detection tools.
- **LuLu (Objective-See)** — Open-source firewall for outbound connection monitoring.

---

## 4. Compliance & Configuration Auditing (CIS Benchmarks / Hardening)

| Tool | Platform | Purpose |
|---|---|---|
| **OpenSCAP** | Linux (primary), some Windows support | Automated SCAP-based compliance checks (CIS, DISA STIG, PCI-DSS) |
| **CIS-CAT Lite** | Linux, Windows, macOS | Free CIS Benchmark assessment tool (CIS Community membership required, free tier available) |
| **Ansible + CIS hardening roles** (e.g., `ansible-lockdown`) | Linux, Windows | Automated hardening and drift remediation |
| **Chef InSpec** | Cross-platform | Compliance-as-code auditing across OS, cloud, containers |

---

## 5. Network Security & Firewall

| Tool | Platform | Purpose |
|---|---|---|
| **pfSense / OPNsense** | Dedicated appliance (BSD-based) | Open-source firewall/router with VPN, IDS/IPS integration |
| **Wireshark** | Linux, Windows, macOS | Packet capture and traffic analysis |
| **Nmap** | Linux, Windows, macOS | Network discovery and port scanning |
| **iptables / nftables** | Linux | Native firewall management |
| **Windows Firewall + PowerShell (`netsh advfirewall`)** | Windows | Native firewall scripting/hardening |
| **pf (Packet Filter) / LuLu** | macOS | Native and third-party firewall control |

---

## 6. Secrets Management & Encryption

| Tool | Platform | Purpose |
|---|---|---|
| **HashiCorp Vault** | Cross-platform | Secrets management, dynamic credentials, encryption-as-a-service |
| **GPG (GnuPG)** | Linux, Windows, macOS | File/message encryption and signing |
| **VeraCrypt** | Linux, Windows, macOS | Disk/volume encryption |
| **age** | Cross-platform | Simple modern file encryption |
| **git-secrets / gitleaks** | Cross-platform | Prevent secrets from being committed to repos |

---

## 7. Identity, Access & Authentication

| Tool | Platform | Purpose |
|---|---|---|
| **Keycloak** | Cross-platform (server) | Open-source IAM, SSO, OAuth2/OIDC/SAML |
| **FreeIPA** | Linux | Identity management, integrates with Active Directory |
| **OpenLDAP** | Cross-platform | Directory services |

---

## 8. Application Security (SAST/DAST)

| Tool | Platform | Purpose |
|---|---|---|
| **OWASP ZAP** | Linux, Windows, macOS | DAST — web app penetration testing |
| **Semgrep** | Cross-platform | SAST — static code analysis across many languages |
| **Bandit** | Cross-platform | Python-specific SAST |
| **Trivy / Grype** (also listed above) | Cross-platform | IaC and container scanning |

---

## 9. Backup & Disaster Recovery (Compliance-Relevant)

| Tool | Platform | Purpose |
|---|---|---|
| **Restic** | Linux, Windows, macOS | Encrypted, deduplicated backups |
| **Bacula / Bareos** | Linux (server), agents for Windows/macOS | Enterprise-grade backup management |
| **Duplicati** | Linux, Windows, macOS | Scheduled encrypted backups with GUI |

---

## Suggested Starter Stack by Use Case

**Small team / startup baseline:**
Wazuh (SIEM + FIM + compliance) + OSQuery (visibility) + Trivy (container/dependency scanning) + OpenVAS (periodic vuln scans) + VeraCrypt/GPG (encryption)

**Regulated environment (PCI-DSS/HIPAA/SOC 2):**
Wazuh + OpenSCAP (CIS/DISA benchmarks) + Vault (secrets) + Chef InSpec (compliance-as-code) + auditd/Sysmon (audit trails)

**Endpoint-focused hardening:**
- Linux: Lynis + AIDE + AppArmor/SELinux + ClamAV
- Windows: Sysmon + Microsoft Security Compliance Toolkit + OSSEC
- macOS: Santa + LuLu + osquery

---

## Notes on Licensing & Maintenance
- Verify current license terms before commercial use (e.g., some tools like Elastic Stack have moved to SSPL/dual-licensing for certain versions — check the latest terms at the time of adoption).
- Community editions often lack enterprise support; budget for internal expertise or a support contract if used for formal compliance audits (PCI-DSS, ISO 27001, SOC 2).
- Always validate tools against your specific compliance framework's approved-tools list before deployment.
