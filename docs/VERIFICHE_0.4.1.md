# PULSE 0.4.1 verification — 2 December 2026

Display original Hall of Fame dates on TV cards, stories and administration
without changing history. Separate Mint/Raspberry packages, same trusted public
key, no SQLite migration or automatic root-service replacement.

## Release-source checks

- All 13 PHP suites passed on 8.3.36: core, onboarding, 0.2.0 features, podium/target
  decimals, Hall, built-in/custom countdowns, seasons, protocol, relay, signatures and restore.
- 65 Hall checks: original dates, Swiss day/DST, missing data, immutable date after
  edits, newcomer priority and backed-up photos.
- People JS passed with Pacific/Honolulu process timezone; seasons/countdowns
  passed; screen.js and Python publisher syntax checked.
- HTTP onboarding passed: normal protection, explicit preparation, first admin,
  CSRF/Origin/proxy rejection and permanent setup closure.
- Ubuntu WSL: 41 updater, 27 protocol, seven diagnostics, 16 Raspberry bootstrap,
  17 LAN/Wi-Fi tests and kiosk suite passed. Real temporary SQLite/media backups;
  simulated systemd, browser and network.
- Real publisher in isolated fixture: separate Ed25519 packages using a temporary
  key, without access to the production key.
- Real PHP migrations from 0.3.3 and 0.4.0 preserved tables, accounts/passwords,
  images, archives, settings and TV key.
- Original Mint 0.3.3/Pi 0.4.0 validators accepted packages; altered archives and
  unexpected paths were rejected.

1 December visual checks remain applicable: six Full HD cards, stories, EN/DE/FR
labels and 390 px administration without clipping. Release preparation did not
change rendering. Extra targets-decimals.cjs did not start because Playwright was
absent; its 46 PHP checks passed. It is not claimed as an executed browser test.

## Artifacts and publication

Builder checks CRC/inventory/file hashes and excludes local data/private keys/
unexpected paths. Publisher validates signatures/platforms/versions/sizes/SHA256,
uploads a draft and exposes it only after checking all assets. Existing releases
are never overwritten. Public-download evidence:
`dist/GitHub/v0.4.1/verification-public.json`.

Published on 2 December as [stable v0.4.1](https://github.com/ITALIANJOB97/Pulse/releases/tag/v0.4.1)
from `02c1ff820a2a041abf409b2d2a407a84d49cdf5e`, selected as latest. Verified all
14 anonymous downloads, four signatures against the deployed key and both app ZIP CRCs.

| Package | Bytes | SHA256 |
|---|---:|---|
| pulse-0.4.1.zip | 19075139 | `216ad84342944d922a6fc43c7cb22d528fa048d15d391314824367793541db6f` |
| pulse-raspberry-0.4.1.zip | 19071975 | `c13118da4347c263f6dcf1b9c99af1bb7bc6a73319450025641da6b73bc62e8c` |

The initial publisher stopped after draft upload because GitHub did not yet expose
its tag through /releases/tags. The same draft was published by ID after rechecking
commit, all 14 GitHub digests and four signatures. No assets were replaced. The
future publisher now finds drafts through the release list; two regressions cover
tagless drafts and missing/ambiguous results. This workstation fix and outcome
record were committed after v0.4.1; published archives remain unchanged.

## Limits

This updates already installed applications. The agent did not test physical
Raspberry apt installation, PHP 8.4 ARM64, desktop, reboot or Pi 3B+ performance.
The initial bootstrap remains pinned to preview 0.4.0. This update does not
activate the optional LAN/Wi-Fi helper, reopen setup or include the Luigi character.
No branch-server update was performed by the agent; verify each device's installed
version in Administration → Updates.
