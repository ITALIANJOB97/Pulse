# PULSE 0.2.1 verification — 17 October 2026

Both team Service/Ticket target and current result become manual. The podium
keeps independent individual counts. SQLite schema unchanged.

## Checks

- PHP 8.3.35 syntax, 33 core checks and 0.2.x feature tests passed.
- Administrator action saved result 320/target 500 with different podium counts;
  editing the podium did not alter the team result.
- Months independent; blank distinct from zero; negatives rejected without
  overwriting the previous value.
- Existing 0.2.0 target retained; current result unknown until manual entry.
  Existing snapshots retained and new snapshots include the manual result.
- Real migrations from original 0.1.1/0.2.0 packages preserved tables,
  accounts/passwords, photos, archives, settings and TV key.
- Chrome/Playwright: setup/login/images/content/backups, EN/DE/FR, mobile layout,
  nine TV pages and both notices. Saved/reloaded both manual fields.
- German form and 1920×1080 TV visually checked; editable fields in all languages
  and no form overflow at 390 px.

Temporary data only; no store Mint installation. Updater unchanged from 0.2.0;
its Linux checks are in [0.2.0 verification](VERIFICHE_0.2.0.md). Final artifacts
are checked for integrity, hashes, signatures and exclusion of local data/private keys.
