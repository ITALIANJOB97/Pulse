# PULSE 0.2.9 verification — 2 November 2026

0.2.8 added root-level aggiorna-ora.sh, rejected before installation by the
updater's exact root-file allowlist. 0.2.9 removes it and uses
deploy/upgrade-mint.sh. Privileged validator/allowed paths remain unchanged.

The builder loads only extraction/validation functions through AST, without
executing the Linux service, and rejects an invalid ZIP before assigning its
final filename. package-compatibility.py checks acceptance and rejection of
unexpected root launchers/tampered checksums, including with older updater code.

The guide documents one-time v4 bootstrap while retaining GitHub, separate from
the application update. This enables the existing 0.2.7 Updates button when a
new release is available. PHP gains no root privileges; checking/error/busy
availability rules are unchanged.

Release checks: current and v0.2.4/v0.2.7 validators; reproduced 0.2.8 rejection;
package/hash regressions; PHP Team Targets/update protocol; Ed25519 and file hashes.
Tests ran on Windows with temporary data, without systemd or physical Mint
installation. The operator must activate the service and verify Updates on Mint.
