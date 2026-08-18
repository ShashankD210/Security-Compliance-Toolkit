# Molecule Testing — macOS Role

Docker cannot run a macOS guest (Apple's licensing restricts macOS
virtualization to Apple hardware), so this role is **not** covered by
automated Molecule convergence tests in CI runners (which are Linux-based).

## What CI does instead for this role
- `ansible-lint` and `yamllint` validate syntax and best practices statically.

## How to test this role for real
1. **GitHub Actions `macos-latest` runner**: install Ansible on the runner
   itself and run the role locally (`ansible-playbook -i localhost, -c local`)
   since the runner *is* macOS — no Docker/Molecule driver needed. This is
   the most practical option and can be added as a separate CI job:

   ```yaml
   test-macos-role:
     runs-on: macos-latest
     steps:
       - uses: actions/checkout@v4
        - name: Install Ansible
          run: pip3 install --break-system-packages ansible
       - name: Run macos_security role locally
         run: |
           ansible-playbook -i "localhost," -c local \
             roles/macos_security/molecule/default/converge.yml
   ```

2. **Physical or virtualized Mac test hardware** (e.g., an internal Mac
   mini fleet) enrolled as a Molecule "delegated" driver target.

Add a `converge.yml` here once you wire up a `macos-latest` runner job,
mirroring the structure used in `roles/linux_security/molecule/default/`.
