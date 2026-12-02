# Verification report — 26 October 2026

## Published emergency repair

The screenshot error `name 'NoRedirect' is not defined` came from the v3 service
distributed with 0.2.4: local HTTP health referenced a missing class. The separate
[PULSE-Riparazione-0.2.4.zip](https://github.com/ITALIANJOB97/Pulse/releases/download/v0.2.4/PULSE-Riparazione-0.2.4.zip)
was added to the existing release. Original application ZIP, manifest, signatures
and release version were not replaced.

Kit SHA256: `681b4bef709e78b779ae3b246dc874a8bef06fb4797094780aa84d4424582f9c`.
Anonymous download verified. The bundled original package hash is
`e0bc9c2b95f5b19dd2b131d5447c81c355533821251d5d2302ec724810e1c8af`.

On Mint, extract the kit, open PULSE-Riparazione-0.2.4 and run
`sudo bash aggiorna-ora.sh`. It performs immediate manual installation with
backup, bypassing night postponement, repairs the root service after preserving
a copy and writes a local diagnostica/ report. If 0.2.4 is active, only the service
is repaired.

## Update-system development

Extended the existing Python service, retaining backup, rollback, lock and data
separation. New testable modules: `deploy/update_protocol.py` (manifest/HTTPS)
and `app/update_protocol.php` (PHP checks/admin actions). Single configuration:
`deploy/update-source.json`; existing HTTP entry/SQLite retained, no second installer.

URL: `https://www.luigipranzo.com/myfile/Pulse/update.json`; exact ID `Pulse`.
schemaVersion 1 with five required fields and detached Ed25519 signature.
Plain-text structured notes, six-hour/manual checks, ETags, progress/cancel,
confirmed immediate installation, postponement and skipping non-mandatory releases.

Dashboard/TV remain usable offline. Mandatory releases do not override disabled
automatic installation. Temporary downloads, limits, HTTPS, hashes and archive
validation protect activation. No external fallback on the domain channel;
availability/installation notices are administrator-only.

## Build and checks

- Syntax passed: 29 PHP files, 13 Python files and both JS assets.
- PHP protocol/UI: 70 checks; Linux protocol/transport/integration: 27 tests.
- Existing Linux transactions: 34 tests, including rollback/power interruption
  with real temporary SQLite/media.
- PHP core 34, podium decimals 20, relay/source 31, signatures, 0.2.0 features
  and PHP restore all passed.
- Real PHP 0.2.3 → current-source migration preserved tables, passwords, photos,
  archives, settings and TV key.
- Seven Linux diagnostics tests and normal-user kiosk tests passed.
- 0.2.4 repair: original hash, repeatable backed-up patch, actual local HTTP,
  redirect blocking and immediate install/data preservation verified. Linux
  PHP/systemd were fixtures; the originally failing HTTP check was real.
- Local browser: manual check/confirmation, escaped HTML notes, refreshed state,
  progress/cancel request, checksum failure, offline notice and navigation verified.

[Architecture and contract](PROTOCOLLO_AGGIORNAMENTI.md). Synthetic test releases
were never published and did not determine production VERSION/notes.

## Historical distribution state and limits

On 26 October, domain update.json returned 404 and was not changed online. New
protocol work remained in source; VERSION stayed 0.2.4 and old notes remained.
Deployment needed an explicitly selected higher version, real package and signed
manifest. `PULSE-Update-Protocol-Review.zip` was source review only. The builder
refused replacing an existing version with different content.

The root service needs a one-time local migration for update.json. Legacy
stable.json and GitHub channels remain separate/compatible and are not changed
by ordinary app updates. The emergency kit fixes 0.2.4 GitHub service without
enabling update.json. Physical store-PC results were not verified; the kit command
and outcome needed checking there. No real store data was used in tests.

## Files changed or added


- `AGGIORNAMENTO_LINUX_MINT.txt`
- `PUBBLICAZIONE_GITHUB.txt`
- `README.md`
- `app/actions.php`
- `app/core.php`
- `app/locales.json`
- `app/update_protocol.php`
- `app/updates.php`
- `app/views.php`
- `app/views_admin.php`
- `bin/build-linux-mint-zip.py`
- `bin/console.php`
- `bin/publish-release.php`
- `bin/sign-update.php`
- `deploy/blog-sync.php`
- `deploy/configure-github-mint.py`
- `deploy/pulse-notify.service`
- `deploy/pulse-updates.timer`
- `deploy/repair-mint-024.py`
- `deploy/restore-update.py`
- `deploy/support-mint.py`
- `deploy/update-source.json`
- `deploy/update_protocol.py`
- `deploy/updater.py`
- `deploy/upgrade-mint-server.sh`
- `deploy/verify-release.php`
- `docs/PROTOCOLLO_AGGIORNAMENTI.md`
- `docs/PUBBLICAZIONE_GITHUB.txt`
- `docs/VERIFICA_PROTOCOLLO_AGGIORNAMENTI.md`
- `public/assets/admin.js`
- `public/assets/app.css`
- `public/assets/screen.js`
- `public/index.php`
- `tests/core.php`
- `tests/repair-mint-024.py`
- `tests/update-protocol.php`
- `tests/update-protocol.py`
- `tests/updater.py`
