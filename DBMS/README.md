# DBMS Lab

Eleven Oracle SQL*Plus scripts based on the supplied DBMS manual. The launcher reads credentials from config/local.env (ignored by Git).

Default lab login: SYSTEM / oracle. Set ORACLE_CONNECT_SUFFIX in local.env if your service requires a connect suffix such as @localhost:1521/XEPDB1.

Scripts use PG-prefixed sample table names to avoid colliding with unrelated SYSTEM-schema objects. Re-running may recreate only their own PG-prefixed objects. Review each SQL file before running it on a shared database.

Experiment 11 includes payroll schema and trigger logic. The manual's VB/ODBC forms need a legacy GUI toolchain and are documented as a separate manual step rather than falsely advertised as CMD automation.
