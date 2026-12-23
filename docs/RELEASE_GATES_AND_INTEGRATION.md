# Release gates, integration testing, and supply-chain controls

## Required pull-request checks

Configure the repository's `main` branch protection (or a repository ruleset)
to require these exact check names before merge:

- `python-and-shell`
- `windows-native`
- `macos-native`
- `trivy`
- `Analyze (actions)`
- `Analyze (python)`

Also enable:
- Require a pull request before merging.
- Require branches to be up to date before merging.
- Block force pushes and branch deletion.
- Require conversation resolution.
- Do not allow bypassing these rules except for a documented break-glass administrator.

The `main` branch is protected, but the active `DGTS` ruleset currently enforces deletion and non-fast-forward protections only; it has no required status-check rules. The branch-protection detail endpoint returned 403 (`Resource not accessible by integration`), so classic protection settings could not be fully inspected. Therefore **the required CI/security checks are not enforced as merge gates**. An owner/admin must add the checks above in Settings -> Branches (or Rules -> Rulesets), then verify the required status-check list against the names above.

## Supply-chain update policy

All GitHub Actions in the repository workflows are pinned to full commit SHAs, and CI enforces this with `scripts/check_action_pins.py`. The Trivy CI image is pinned by OCI digest. Dependabot proposes reviewed action and Python dependency updates; scanner versions should be upgraded only through a reviewed PR that updates the release version, verifies the upstream checksum/Sigstore material, and passes CI. **The host installer paths are not yet fully checksum-verified:** the Linux Ansible role and standalone script still use upstream release-tag installer scripts, while macOS/Windows installers use package managers. Do not claim end-to-end scanner-binary checksum verification until those installer paths are converted to verified release artifacts and tested on their target OSes.

## Python dependency policy

`requirements-ci.txt` and `requirements-windows-ci.txt` are exact-version input files, not hash locks. The new `Refresh Python dependency locks` workflow runs weekly or manually, uses pinned pip-tools 7.7.0, generates `requirements-ci.lock` and `requirements-windows-ci.lock` with `--generate-hashes`, and opens a review PR rather than pushing lock changes directly to `main`. After that PR is reviewed and merged, switch the CI jobs to `pip install --require-hashes -r requirements-ci.lock` (and the Windows equivalent). Verify the locks install on Linux, Windows, and macOS before treating them as production locks.

## Disposable operating-system integration lab

The current hosted-runner jobs are syntax and regression smoke tests; they do not prove privileged endpoint convergence. Use isolated, disposable snapshots with no production credentials:

| Target | Required test coverage |
| --- | --- |
| Debian 12 and Ubuntu 24.04 | package installation, Trivy/Grype versions, Lynis/freshclam execution, service state, firewall rules, report generation, second-run idempotency, rollback |
| Windows Server 2022/2025 | Defender real-time protection, firewall profiles/rules, package installation, service state, report generation, second-run idempotency, snapshot rollback |
| macOS 14/15 | Homebrew detection on Intel/Apple Silicon, package installation, launch/service state where applicable, report generation, second-run idempotency, snapshot rollback |

Run the Ansible control node outside the target VM where possible. Use a dedicated lab inventory and short-lived credentials from a protected environment. Snapshot before every run, collect sanitized evidence, run the playbook twice, assert the second run reports no unintended changes, then restore the snapshot. Never use public hosted runners as privileged production endpoints.

No disposable VMs or target credentials were available to this repository automation session, so no endpoint integration result is asserted by this PR.

## CIS profile governance

Maintain profiles as versioned data, not as a blanket claim of compliance. Every control should record:
- profile ID, benchmark version, distribution and release;
- control ID, rationale, implementation state and evidence path;
- applicability, exception owner, reason, expiry and compensating control;
- test method and last validated toolkit revision.

The starter manifest under `docs/compliance-profiles/` is a governance template only. It does not expand the existing Ansible role or certify a CIS benchmark. Add controls only after distro-specific tests and evidence collection exist.

## Wazuh enrollment boundary

The toolkit does not provision a Wazuh manager or enroll endpoints. Before enabling enrollment, establish a hardened manager, TLS trust, enrollment authorization policy, unique agent identity, secret delivery/rotation, network allowlists, and an offboarding procedure. Store enrollment credentials only in a protected secret manager; never commit manager keys or enrollment passwords.

## Audit PDF review

The public repository currently contains `install-report-20260818-201059.pdf`. The GitHub content connector can return its base64 bytes but cannot decode/render PDF content in this session, and the runtime has no network access for a direct PDF download. Its contents therefore remain **unverified**. Do not infer that it is safe. A repository owner should inspect it locally for internal DNS names, IPs, usernames, host inventory, scanner output, paths and tokens. If sensitive data is found, remove it from the current tree and perform a coordinated history rewrite; rotate any exposed credentials and invalidate tokens. History rewriting changes commit IDs and requires collaborators to re-clone or carefully reset.
