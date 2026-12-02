# Recovery 0.2.3 → 0.2.4 — 27 October 2026

The Mint photo showed `Release directory already exists`. A 0.2.4 directory can
remain after rollback while Retry clears failed_version. The old installer
conditioned destination reuse on that transient state. The new kit reproduces
and fixes this combination.

## Delivered procedure

`PULSE-Backup-Recupero-0.2.4-R2.zip`, command `sudo bash backup-e-aggiorna.sh`.
[Full instructions](RECUPERO_MINT_R2.txt). Original 0.2.4 package/signature unchanged.
The kit adds the NoRedirect service repair, verified full backup and preservation
of the inactive destination with a unique `.preserved-...` suffix.

Backup includes consistent SQLite (including WAL), all images, archives, existing
backups, configuration and code. Writing services pause only as needed and restart
even on failure. Every file is SHA-256 checked; SQLite uses integrity_check. The
protected archive stays in /var/backups/pulse-full and a caller-owned copy is
written to ~/PULSE-Backup before changing the destination. Normal verified backup
and rollback remain. The diagnostic report is readable without sudo.

The source v4 updater also includes the fix: no reliance on failed_version;
reject active directories, symlinks, different versions, unsafe permissions and
open transactions. Preserve rather than delete the old directory.

## Verification

- Eight Linux tests passed: full archive, data/images, WAL, corruption, restart
  after failure, user-copy ownership and unsafe destinations.
- Reproduced the original error, then updated 0.2.3 → 0.2.4 with leftover directory
  and null failed_version; full backup and data preserved.
- Real local HTTP health and redirect rejection passed.
- 35 updater tests, including retry, and 27 protocol tests passed.
- Diagnostic ownership/readability/exit status and Python/Bash syntax verified.

Tests use temporary directories, real SQLite/files and fictional data. PHP/systemd
are simulated. The physical Mint update was not performed; verify the success
message `VERIFICATO: versione attiva 0.2.4` and reload the dashboard there.
The backup covers PULSE, not the entire Mint disk. Do not uninstall PULSE.
The new update.json protocol was source-only, not part of this kit.
