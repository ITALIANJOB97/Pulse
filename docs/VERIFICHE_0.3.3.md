# PULSE 0.3.3 verification

20 November 2026. Windows PHP 8.3.36, Node.js 26.13.0 and Python 3.14; fictional
temporary data separate from store installations.

## Application checks

- seasonal.cjs: season boundaries, 160 Halloween paths, 100 sleigh routes and
  240 random Christmas visits; both sides, march/hop/peek, hidden waits, paused
  waits, reduced motion, bounded polling, expiry, archives and cleanup passed.
- people.cjs/countdowns.cjs passed: Hall selection, shared awards, built-in/custom
  countdowns, expiry and visibility.
- Twelve PHP suites passed: core, features-020, podium-decimals, targets-decimals,
  hall-awards, countdowns, custom-countdowns, seasonal-motto, update-protocol,
  blog-relay, signatures and restore.
- Test-storage backup/restore preserved countdown data/images, users and team.

## Visual verification

User-approved Full HD 1920×1080 demo preview. Browser checks covered all five local
images, character movement, Space pause/resume, static effects-off positions and
absence of console errors. Screenshot/standalone HTML on NAS:
`dist/PULSE-Natale-Anteprima-v3/`.

## Packaging and publication

Current/0.2.4/0.2.7 extraction validators; 29 countdown images and five Christmas
PNGs checked against source/provenance/internal hashes; signatures for stable.json,
blog-stable.json and update.json verified. Every package file matched the commit.
GitHub draft published only after asset verification.

Digests, sizes, commit and public downloads recorded in
`dist/GitHub/v0.3.3/verification-public.json`; NAS copies compared byte-for-byte.
Packages exclude databases, credentials, employee photos and private signing key.
Schema, public key and Linux service unchanged. Existing updater backup/rollback
retained. GitHub-configured Mint finds the signed release during normal checks.
With v4, use Updates → Check for updates → Download and install now.
[Full instructions](../AGGIORNAMENTO_LINUX_MINT.txt).

## Limits

Legacy targets-decimals.cjs stopped before browser startup because Playwright was
missing; 46 PHP target checks passed and that module was unchanged. Decorations
were visually checked in the local browser. No store Mint/Pi access or new physical
root/systemd/performance test. Publication does not prove installation on Mint;
check its Updates page.
