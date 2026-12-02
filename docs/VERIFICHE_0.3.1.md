# PULSE 0.3.1 verification

13 November 2026. Windows PHP 8.3.36, Node.js 26.13.0 and Python 3.14, with separate
temporary database/storage and no access to the store Mint database.

## Functional regressions

- tests/countdowns.php: 112 checks passed, including Swiss/UTC date boundaries,
  independent toggles, legacy modules/forms, CSRF, archive exclusion, 29 decodable
  JPEGs and EN/DE/FR translations.
- tests/countdowns.cjs: 15 checks, day/hour/minute/second arithmetic, zero/exact
  expiry, archives, random selection without immediate repeats and allowed local paths.
- PHP core 34, Hall/awards/Carnival 53, seasons/motto 44, podium 20, Team Targets 46,
  update protocol 77, relay 31, signatures and features-020 passed.
- Node seasonal.cjs/people.cjs passed: Hall, seasons, animations, pause, reduced
  motion and expiry. PHP/JS syntax and git diff --check passed.

## Browser

Local PHP/demo data, 1920×1080 TV:

- Both pages displayed local images/correct dates/readable digits, without
  title/counter overflow or TV console errors.
- Disabled GTA VI in Settings; open TV removed it on next poll while Doomsday
  remained. Re-enabling restored the page.
- Simulated 15 December 2026, 23:59:45: French Doomsday expired into a normal
  page and removed navigation, with rotation paused and the refresh API unavailable.
- Open Settings also removed the toggle/section at expiry. Simulation routers
  were outside the repository/packages. Local previews saved under PULSE-0.3.1.

## Package integrity

Original 0.2.4/0.2.7 validators accepted the review ZIP and still rejected an
unsupported root launcher and altered checksum. The current validator also runs
in the builder. tests/countdown-package.py checks all 29 images byte-for-byte,
provenance SHA-256/internal manifest and absence of runtime data. Total image size:
9,775,520 bytes. Only expected countdown JPEG paths are handled as binary.

Validation is repeated on final packages; exact hashes/sizes are in signed
manifests/.sha256 files. Public-download results are retained with artifacts.
Public key unchanged; private key excluded from Git/ZIPs.

## Limits

No access to store Mint, systemd timer or actual installation; no new Linux root
upgrade/restore claim. Linux updater code unchanged. targets-decimals.cjs was not
run because Playwright was absent in the temporary checkout. PHP Team Targets
passed; new pages were checked through the desktop browser. No physical Pi 3/TV
performance measurements. Dates reflect sources consulted on 13 November, without
automatic postponement searches. [Configured dates](COUNTDOWN_TEMPORANEI.md).
