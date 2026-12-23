# CodeQL configuration

The repository currently has GitHub CodeQL **default setup enabled**. Do not run an
advanced CodeQL workflow at the same time: GitHub rejects advanced SARIF uploads
while default setup is active.

The previous `.github/workflows/codeql.yml` advanced workflow was removed after
its upload failed with:

`CodeQL analyses from advanced configurations cannot be processed when the default setup is enabled`.

For the current configuration:
1. Keep GitHub's default CodeQL setup enabled.
2. In Settings -> Code security and analysis -> CodeQL analysis, verify that the
   default setup is enabled for both GitHub Actions and Python.
3. A test PR after removing the advanced workflow surfaced the default-setup
   check contexts `Analyze (actions)` and `Analyze (python)`.
4. Add both exact contexts as required status checks in the `main` ruleset.
5. Verify a deliberately failing test branch is blocked from merging before
   treating this as a release gate.

If the project later needs custom queries, custom build steps, or an advanced
workflow, first disable default setup in repository security settings, then
introduce an advanced CodeQL workflow and require its explicit checks. Never
enable both modes simultaneously.

The GitHub repository connection used for this audit is read-only for repository
administration, so it cannot change CodeQL setup or required-check rulesets.
