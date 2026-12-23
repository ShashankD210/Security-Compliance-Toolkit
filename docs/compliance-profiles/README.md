# Versioned compliance profiles

Store one manifest per benchmark edition and target OS release. Never reuse a
profile across distributions or major releases without revalidation.

A control may be marked implemented only when:
1. its applicability is evaluated on the target;
2. an Ansible task or explicit exception exists;
3. automated validation checks the resulting state;
4. sanitized evidence is collected and linked; and
5. the control is reviewed after benchmark or OS updates.

Exceptions must have an accountable owner, documented reason, expiry date,
and compensating control. Expired exceptions fail the compliance gate.

The included `cis-profile-template.yml` is a schema-by-example, not a
production benchmark profile. Existing `cis_baseline` behavior remains a
conservative CIS-inspired subset and must not be described as full compliance.
