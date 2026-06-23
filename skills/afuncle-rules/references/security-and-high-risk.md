# Security and high-risk changes

## 1. Conservative areas by default

- authentication / authorization;
- payment / billing;
- secrets / tokens / signing;
- personal or private data;
- file/data deletion;
- database migrations;
- production config and deploy;
- public API compatibility;
- admin operations;
- background jobs and bulk writes;
- dependency and supply-chain changes.

## 2. Risk register

A HIGH-RISK plan must write:

```text
Assets/users: who is affected?
Failure modes: what is the most likely and most severe problem?
Detection: how do we know in time that it failed?
Prevention: how do code/tests/permissions lower the probability?
Rollback: how do we recover, and how fast?
Confirmation point: which irreversible action requires human approval?
```

## 3. Permissions and data

- least privilege by default;
- re-validate on the server, do not trust the frontend;
- make tenant/user/resource boundaries explicit;
- do not leak sensitive info in logs, errors, or test fixtures;
- bulk writes need scope limits, idempotency, transactions, or compensation;
- prefer soft delete/preview/confirmation, and only when the business allows;
- data export, upload, and paths must be validated.

## 4. Migrations

A migration plan includes at least:

- forward and backward compatibility;
- expand → migrate/backfill → contract (when applicable);
- data volume and lock risk;
- rerun/idempotency;
- dry-run or sampled verification;
- backup and restore;
- deploy ordering of app version and schema.

Writing a migration file does not authorize executing a production migration.

## 5. Production actions

The following require explicit confirmation before execution:

- deploy or traffic switch;
- production migration;
- deletion or bulk modification of production data;
- credential rotation;
- modifying production permissions;
- merging/pushing to a protected main branch;
- real charges, payments, or notification sends.

Before confirmation you may finish code, tests, preview, dry-run, and rollback preparation.

## 6. Dependencies and supply chain

When adding or upgrading a dependency, check:

- official source and package name;
- lockfile changes;
- transitive dependencies;
- known vulnerabilities;
- install scripts;
- license;
- maintenance status;
- whether it needs network, system, or elevated privileges.

Do not run third-party skill scripts of unknown origin. Review their content and permissions first.

## 7. Security review output

Report findings by severity, giving: file/location, attack or failure path, impact, evidence, the smallest fix, and the verification method. Do not give abstract "harden security."
