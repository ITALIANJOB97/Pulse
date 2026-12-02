# PULSE 0.3.0 verification — 3 November 2026

## Application and data

Windows, PHP 8.3.36 and temporary SQLite, without store data:

- Hall/shared awards/Carnival: 53 checks. Atomic transfer/rollback, retained photos,
  multilingual tributes/limits, duplicates, CSRF, edits without renewed priority,
  seven days across Swiss DST, separate removal, unchanged archives, backup with
  photos/accounts, legacy awards and independent months.
- Core 34, decimal Team Targets 46, decimal podium 20.
- Seasons/motto 44, including Halloween through 5 November and off from 6 November.
- Update protocol/UI 77: signatures, simulated network errors, version consent,
  immediate install, postponement, cancellation and admin-only notices.
- Relay/source 31; Ed25519 valid/tampered/wrong-key/malformed checks.
- features-020: Sunday/history/manual targets/account preservation/managed notices.

Node checks covered complete Hall random cycles, alternating newcomers, exact
priority expiry, edits/removal and single/dual awards. Four-season decoration
tests covered 160 distinct routes, all four entry sides, pause, disabled effects,
reduced motion, bounded polling, expiry and cleanup.

## Browser checks

Isolated 16:9 preview, logical 1920×1080 canvas and synthetic portrait/landscape images:

- Dual award, Hall cards and individual portrait/tribute.
- 13 members, six-card pagination, 100-character names and almost 500-character
  tributes without clipping in inspected views.
- Remove → Hall of Fame flow with saved tribute; both modules/local Carnival dates in Settings.
- Christmas/Easter/Carnival simulated only in the test router: 1/4/3 flying
  elements and 18/10/24 particles respectively; full photos/readable text.
- Actual text sizes and JS errors checked after fixes. Simulator/accounts/test
  images excluded from the package.

## Packaging and limits

Current, 0.2.4 and 0.2.7 extraction validators accepted the review package and
rejected unexpected root files/tampered checksums. The builder repeats validation
on final packages. SQLite schema/public signing key unchanged.

No physical Mint root/systemd run. Linux Python tests need fcntl, unavailable
on Windows, so they were not claimed as passing here. ZIP checks load only safe
extraction functions. Check actual installed version and device performance on
the store Mint/Pi 3. No production-data connection.
