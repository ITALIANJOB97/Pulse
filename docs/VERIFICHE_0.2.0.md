# PULSE 0.2.0 verification — 17 October 2026

- PHP 8.3 syntax, 33 core checks, backup/restore and 0.2.0 features passed.
- Real migration from the original 0.1.1 ZIP to 0.2.0 on test data preserved
  users/passwords, content tables, images, settings, TV key and snapshots.
- Chrome: setup, login, CSRF, uploads, forms, backups, languages, mobile admin
  and both availability/installation notices verified.
- Full HD/4K and EN/DE/FR: full photos; one-page team of 30/60 people; 200-character
  captions; six/seven transfer days and totals; four Team Targets including Service/Ticket.
- Managed update UI: Europe/Zurich schedule, protected source, Sunday, Service/Ticket
  total, multilingual guide, maintenance HTTP 503 and health HTTP 200 verified.
- 27 Linux updater tests: real SQLite/ZIP/media backup, data preservation,
  package/path checks, bootstrap, production umask/permissions, windows/pause/postpone,
  retry blocking, compatibility, code/DB/media rollback and interruption before/after commit.
- Linux PHP/systemd commands were simulated; no full physical Mint installation.
  Reboot, actual services and corporate-network HTTPS still need store-PC checks.
- Ed25519: valid signature, altered manifest, wrong key and malformed signature.
- Seven diagnostic/USB compatibility tests; 22 HTML guide pages with valid local
  links and checked desktop/mobile layout.

All tests use temporary data outside packages; the preview has an isolated demo
database. Distributed storage contains only .gitkeep. Private signing key is
excluded from ZIPs. At this report date, the update was not installed on the
store PC and files had not been uploaded to the blog.
