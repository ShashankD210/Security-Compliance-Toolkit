# Deployment and rollback runbook

## Before deployment

1. Confirm the target OS/version is supported (Debian/Ubuntu for the current
   Linux role) and that a tested backup or VM snapshot exists. Confirm console/out-of-band access for remote systems.
2. Review the inventory, SSH/WinRM settings, privilege escalation, and vaulted
   secrets. Never commit live credentials.
3. Pin and install the collections with `ansible-galaxy collection install -r
   requirements.yml`.
4. Run syntax validation and unit tests; run `--check --diff` against a
   representative staging inventory.
5. Review planned firewall, SSH, endpoint protection, and package changes.
   Schedule a maintenance window and define an operator responsible for
   rollback.
6. For CIS-inspired settings, enable the profile only in group vars after
   validating the exact benchmark version and distribution applicability.

## Staged rollout

Run one host first, then a small canary group, then the remaining fleet:

```bash
ansible-playbook -i inventory/hosts.ini site.yml --limit canary --check --diff
ansible-playbook -i inventory/hosts.ini site.yml --limit canary
ansible-playbook -i inventory/hosts.ini site.yml --limit linux
```

Use equivalent Windows/macOS limits and validate each platform independently.
Capture the command output and JSON result using `scripts/run-installation.py`.
Verify SSH/WinRM connectivity, firewall policy, endpoint services, scan results,
and report integrity before proceeding to the next group.

## Rollback

Ansible does not provide a universal automatic rollback for security changes.
Use the tested VM snapshot or system backup as the primary recovery method.
For individual changes:

- Restore the previous firewall rules and confirm the configured management
  port remains allowed before disabling any new rules.
- Restore backed-up service/configuration files and restart only the affected
  service after validating syntax.
- Revert CIS-inspired sysctl values by removing
  `/etc/sysctl.d/60-security-toolkit-cis.conf` and reloading sysctl, or restore
  the exact pre-change values recorded in change management.
- Revert a repository rollout with a reviewed Git revert commit; do not
  force-push shared branches.
- For Wazuh agent configuration, restore the generated `.bak` file and
  restart the agent service.

After rollback, confirm remote access, critical business services, and
security monitoring. Record the incident, failed task, affected hosts,
restored settings, and follow-up actions.

## Operational boundaries

The scheduled GitHub workflow performs repository/control-node checks only.
It does not authenticate to production systems or prove endpoint compliance.
Live assessments require a secured runner, protected inventory and secrets,
network access, least-privilege credentials, host consent, and a maintenance
window. Test all rollback steps in a non-production environment first.
