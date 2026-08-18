# Molecule Testing — Windows Role

Molecule's Docker driver cannot run a licensed Windows guest, so this role
is **not** covered by automated Molecule convergence tests in CI.

## What CI does instead for this role
- `ansible-lint` and `yamllint` validate syntax and best practices statically.
- The PowerShell installer script (`scripts/windows/install_security_tools.ps1`) is
  parsed with `[System.Management.Automation.Language.Parser]` to catch
  syntax errors.

## How to test this role for real
Use one of:
1. **Vagrant + a licensed Windows box** (e.g., `gusztavvargadr/windows-10`)
   with the `molecule-plugins[vagrant]` driver.
2. **A cloud Windows VM** (Azure/AWS) provisioned via Molecule's
   `molecule-plugins[ec2]` or `[azure]` driver, torn down after each run.
3. **Manual validation** against a disposable Windows VM before merging
   changes to this role.

If your organization has a Windows test-fleet or a preferred cloud
provider, wire the appropriate Molecule driver here and remove this note.
