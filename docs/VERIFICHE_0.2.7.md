# PULSE 0.2.7 verification — 30 October 2026

Random full-screen bats, flush corner webs, descending spiders and updated
Docs/EN/DE/FR guides. Dates and database schema unchanged.

- JS syntax for seasonal.js/screen.js and 11 basic seasonal checks passed.
- 160 distinct routes: all entry edges, high/low areas, bounded duration,
  invisible entry/exit and ordered keyframes.
- Flight renewal, bounded polling, pause/resume, live reduced-motion changes,
  effects off, archives, expiry and cleanup verified.
- PHP: 34 core, 44 season/motto, 31 relay/source and 70 protocol/UI checks passed.
- Real PHP 0.2.6→0.2.7 migration preserved tables, passwords, images, archives,
  settings and TV key. Original 0.2.6 signature/hash verified.
- Only temporary directories and fictional data used.

Limit: local HTTP preview was available, but browser automation could not start
because of Windows `CryptUnprotectData failed`. User screenshot requested flush
webs; applied zero inset and centered transform-origin. No final screenshot was
verified by the agent, and no physical Mint/Pi performance was measured.

Signed with the deployed Ed25519 key, without rotation. PULSE_SIGNING_KEY lets
the publisher use the existing private path without copying the key into Git or packages.
