# PULSE 0.2.3 — blog channel and relay verification

- Original 0.2.0/0.2.1 updaters accepted the complete 0.2.3 candidate ZIP through
  their path/permission/CONTENTS.sha256 checks. Temporary Linux installation
  preserved fictional data and a verified backup; PHP/systemd were simulated.
- Real PHP migration from 0.2.0 preserved content, users/passwords, media,
  archives, settings and TV key.
- 33 core checks and Sunday/manual Service/Ticket/blank/zero/history/notice tests passed.
- 30 relay/source checks: altered signatures, wrong hash/size, compatibility,
  expiry, downgrade, immutable versions, repo/tag, duplicate assets, forbidden hosts,
  no CDN token, interrupted publication recovery and actual configured source display.
- PHP syntax and one credit on each of 22 guide pages verified. TV/login/admin
  preview showed the bottom-right credit without overlap.
- Public key matches 0.2.0; SQLite schema unchanged.

At preparation time the relay had not been tested on the user's Aruba plan or
with a real private release because no valid developer GitHub credential was
available. Blog app updates retained v1, without claiming automatic root-service migration.

Reproduce final-package checks:
`sudo python3 tests/legacy-release.py OLD_APP.zip NEW_APP.zip blog-stable.json`.
Check signatures with `deploy/verify-release.php` and `deploy/release-public.key`.
