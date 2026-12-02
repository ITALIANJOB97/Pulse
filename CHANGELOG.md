# Changelog

## 0.4.1 — 2026-12-02

- Show original Hall of Fame entry dates on cards, stories and administration in EN/DE/FR. Use the Swiss calendar date without changing history or priority; label missing/invalid dates without inventing one.
- Signed application update for Mint 0.3.3 and Raspberry 0.4.0, separate packages and a backup before installation. No database migration or automatic root-service replacement.
- Include new-branch preparation from the 0.4.0 preview. The optional LAN/Wi-Fi helper remains separately activated. The Luigi character remains excluded.

## 0.4.0 — Raspberry preview published 2026-11-25

- Terminal installer with verified GitHub download, automatic TV configuration and optional reboot; separate from the stable release.
- Raspberry Pi OS Desktop Trixie ARM64 installer, PHP 8.4, a single-worker profile and USB diagnostics.
- Separate signed Raspberry/Mint GitHub updates, backups and recovery.
- Explicit opt-in setup without a code for new branch devices, permanently closed after the first administrator.
- TV welcome page with one LAN address and an automatic transition to the dashboard after setup.
- Updated EN/DE/FR guides and installation instructions. Physical Raspberry testing remains necessary.

## 0.3.3 — 2026-11-20

- Christmas scene with five local transparent illustrations: Santa's sleigh, reindeer, nutcracker, candy cane and tree with presents; illuminated garland, bells, stars, baubles and snow.
- Reindeer and nutcrackers enter and leave from random sides, hopping, marching or peeking. Paths and heights vary, with invisible intervals of 5–15 seconds.
- Santa waves while flying along the lower edge; clearer leg, head and cane motion. Completed animations are released before the next visit.
- Respect pause, hidden tabs, reduced motion and disabled effects. No decorations on countdowns or archives. Calendar unchanged: 1 December–6 January inclusive, Europe/Zurich.
- Preserve PNG bytes in signed packages; update EN/DE/FR guides and Docs. Schema, updater service, users, photos and history unchanged.

## 0.3.2 — 2026-11-13

- New Countdowns menu: create/edit up to 20 events with an image, title (100 characters), caption (280), date and optional time in Europe/Zurich.
- Independent TV visibility and delete controls. Expired events disappear from TV and visibility controls but remain editable in administration.
- Normalize uploaded JPEG/PNG/WebP images, full-screen background, blue theme and adaptive text; support up to five digits for days.
- Preserve submitted values after validation errors. Reject nonexistent/past dates and DST-skipped times. Stale Settings pages do not disable newly created events.
- Preserve previous photos for history/backups; atomic saves and cleanup of new images on failure. Backup/restore tests cover metadata, images, users and team.
- Database schema unchanged; preserve GTA VI/Doomsday countdowns and preferences. Updated EN/DE/FR guides and Docs.

## 0.3.1 — 2026-11-13

- Temporary GTA VI (19 November 2026) and Avengers: Doomsday (16 December 2026, Swiss release) countdowns.
- 23 GTA VI and 6 Doomsday backgrounds provided by the project owner, optimized up to 1920 × 1080 without retouching artwork. Random selection avoids immediate repeats when possible.
- Pink/purple and dark-green themes, days/hours/minutes/seconds and EN/DE/FR dates. No externally hosted images.
- Two independent Settings toggles. At midnight Europe/Zurich on the release date, the page and toggle disappear. No annual recurrence or countdowns in archives.
- Expiry also works on an open, paused or offline TV and after a suspended tab resumes. Seasonal decorations do not cover countdowns.
- Binary JPEG packaging with checksums, preserving installed validators. Database, users, photos and history unchanged. Updated guides and documentation.

## 0.3.0 — 2026-11-03

- Hall of Fame option when removing an employee; keep the photo and editable EN/DE/FR tribute (500 characters per language).
- Two TV pages: gold emblem and cards, up to six per page; portrait and tribute selected randomly without consecutive repeats when possible.
- Seven-day priority for new members, rotating among newcomers. Edits do not reset priority.
- Up to two Employees of the Month, full side-by-side photos and a shared message; existing awards remain compatible.
- Carnival masks, confetti and ribbons. Automatic Swiss period from Schmutziger Donnerstag to Güdisdienstag, with an optional local range per year.
- Christmas lights, snow, presents and sleigh; Easter rabbits, eggs, petals and butterflies. Respect pause, reduced motion and disabling.
- Halloween: 20 October–5 November inclusive, Europe/Zurich.
- Updated EN/DE/FR guides and Docs. SQLite schema, data, users, photos and history preserved.

## 0.2.9 — 2026-11-02

- Fix the 0.2.8 package: the root launcher was rejected by installed validators. Use `deploy/upgrade-mint.sh` again without widening the path allowlist.
- Run the updater extraction validator during ZIP creation; rejected packages cannot be built as installable releases.
- Document one-time v4 service activation for Download and install now, keeping GitHub and avoiding application reinstallation.
- Preserve Service/Ticket decimal fixes and previous decorations. No data migration.

## 0.2.8 — 2026-11-02

- Team Targets: Service/Ticket target and current result accept decimals below 1 with a dot or comma (0.6 / 0,6); TV output no longer rounds them to integers. Keep zero, missing values, months and archives distinct.
- Download and install now confirms the displayed version; reject stale requests and requests during downloads/installations. Service v4 installs outside the night window after a verified backup.
- Immediate launcher `sudo bash aggiorna-ora.sh --channel blog|github` from the extracted release, including for older services. No new application setup required.
- Update Docs, EN/DE/FR guides and blog package with both signed manifests. No database migration; preserve 0.2.7 decorations.

## 0.2.7 — 2026-10-30

- Random full-screen bat paths, side cobwebs and descending spiders. Respect pause, hidden tabs, reduced motion and effects settings. At this version, Halloween remains active through 15 November inclusive.

## 0.2.6 — 2026-10-29

- Extend Halloween through 15 November inclusive: decorations start on 20 October and disappear at 00:00 on 16 November, Europe/Zurich.
- Update boundary tests, settings and EN/DE/FR guides. Data and other holidays unchanged.

## 0.2.5 — 2026-10-29

- Automatic animated TV decorations: Halloween 20 October–1 November, Christmas 1 December–6 January, Easter Palm Sunday–Easter Monday.
- Calculate Easter annually in Europe/Zurich; support disabling, reduced motion and local expiry while offline.
- Weekly Motto page with EN/DE/FR text, optional author, ISO week selection and adaptive text. Skip empty weeks without reusing the previous motto.
- Update all three guides. No destructive schema or data changes.
- Include updater protocol v4, progress, notes, immediate installation and cancellation. Operational v4 controls require the one-time manual root-service upgrade; ordinary automatic ZIPs preserve the service/channel.
- Blog publishing includes signed `stable.json` for older services and `update.json` for v4. Verified backups and recovery of inactive release directories in updater v4.

## 0.2.4 — 2026-10-19

- Service Podium accepts, stores and displays decimals below 1 with a dot or comma.
- Updater v3 supports public GitHub updates without tokens, backups, signature verification and a night window.
- Public relay for the legacy blog channel, without hosting credentials.
- Release command runs tests, signs packages, pushes normally and publishes complete releases.
- Existing data preserved. Values already truncated by old versions must be re-entered.

## 0.2.3 — 2026-10-18

- “By Luigi Juan Pranzo” blog link on TV, administration, login, setup and guide.
- Signed package/manifest compatible with the installed blog v1 service.
- PHP CLI relay publishes private GitHub releases to the blog; configured on hosting without Mint changes.
- Display the update source actually configured in the service.
- SQLite schema, signing key, data and manual values preserved.

## 0.2.2 — 2026-10-18

- Updates from private ITALIANJOB97/Pulse GitHub Releases.
- Read-only Mint credential, guided configuration and no credentials sent to the CDN.
- Preserve Ed25519 manifests, verified packages, backups and night installation.
- Updater v2: one-time manual migration from the blog source.
- Repository/packages exclude store data and the private signing key.

## 0.2.1 — 2026-10-17

- Team Targets: manual Service/Ticket target and current result, independent of the podium.
- Editable monthly values; unknown values stay blank and zero remains a valid result.
- Updated EN/DE/FR help. No schema or data changes.

## 0.2.0 — 2026-10-17

- Local EN/DE/FR guide, also publishable separately on the blog.
- Transfer Tracker: optional Sunday, preserved data and consistent visible totals.
- Monthly team Service/Ticket target; manual target and a result aggregated from the podium at this version.
- Digitec blue #00559D and white TV; full photos, team on one page, complete gallery captions.
- Photo preview before upload and direct guide access.
- Non-destructive Mint upgrade bootstrap, USB reports and a protected backup before changes.
- Separate Ed25519 updater: 30-minute checks, configurable night window, pause/postpone/retry, rollback and recovery before PHP starts.
- Exclude the private key from packages; tools build ZIPs and signed feeds.

## 0.1.2 — 2026-10-15

- Automatic Mint installation reports, including failures, preserving the exit status.
- Separate offline diagnostics for USB-based support of existing installations.
- Collect service status, permissions, HTTP responses and logs with recognizable credentials redacted.
- Diagnostics-only ZIP; no schema or application-content changes.

## 0.1.1 — 2026-10-15

- Dedicated Linux Mint 22.x amd64 installation with repository PHP 8.3; application compatible with PHP 8.3 and later.
- TV startup in Cinnamon/MATE/Xfce, dedicated Chromium profile, browser supervision, stop and autostart-disable commands.
- Complete Mint guide and ZIP without data/credentials.
- No schema migration; PULSE 0.1.0 backups remain compatible.

## 0.1.0

Initial PHP application for Raspberry Pi: administration, nine TV pages, EN/DE/FR,
image management, archives, backups and update notices.
