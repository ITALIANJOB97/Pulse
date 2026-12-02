# PULSE

A PHP dashboard for landscape Full HD store displays, managed from a browser.
Built for Linux Mint 22.x amd64 with PHP 8.3 and Raspberry Pi OS Desktop 64-bit
Trixie arm64 with PHP 8.4. The application and user guide support English,
German and French. Repository documentation and GitHub release notes use English.

**[Latest release: PULSE 0.4.1](https://github.com/ITALIANJOB97/Pulse/releases/tag/v0.4.1)**
shows each Hall of Fame member's original entry date on TV cards, story pages and
in administration. Swiss calendar dates and historical data are preserved without
a database migration. [Hall of Fame guide](docs/HALL_OF_FAME.md) ·
[Release verification](docs/VERIFICHE_0.4.1.md) · [Documentation](docs/README.md)

## Installation and updates

- **New Mint installation:** [Quick start](LEGGIMI_LINUX_MINT.txt) and
  [complete installation guide](INSTALLAZIONE_LINUX_MINT.txt).
- **Existing Mint installation:** [Update instructions](AGGIORNAMENTO_LINUX_MINT.txt).
  Use `sudo bash deploy/upgrade-mint.sh` from the extracted package; do not run
  the first-installation script again.
- **Raspberry:** [Terminal installer](docs/INSTALLAZIONE_ONLINE_RASPBERRY.md) and
  [deployment guide](INSTALLAZIONE_RASPBERRY.txt). The initial installer remains
  the separate 0.4.0 preview; configured Raspberry devices can update to 0.4.1.
  Hardware installation and performance have not been verified by the agent.
- **Publishing:** [GitHub releases](docs/PUBBLICAZIONE_GITHUB.txt),
  [blog packages](PUBBLICAZIONE_BLOG.txt) and [GitHub-to-blog relay](docs/RELAY_BLOG.txt).

Installers configure Nginx/PHP-FPM, data outside the application directory and
systemd timers. Setup normally requires the generated installation code. New
branch devices can explicitly opt into one-time setup without a code; this closes
after the first administrator is created. No default accounts or sample data.
Historical documentation filenames are retained for installer and link compatibility.

## Features

- Three-step initial setup, administrator login and administrator management.
- Hashed passwords, CSRF protection, login throttling, sessions and password changes.
- Employee profiles, activation, roles, normalized photos and upload previews.
- TV pages for Employee of the Month, service podium, store team, monthly roles,
  transfers, team targets, six daily tasks, gallery, weekly motto, Hall of Fame,
  Hall stories and store tasks. Manual content entry, rotation and list pagination.
- Up to two Employees of the Month with full photos and a shared message.
- Hall of Fame cards and stories, original entry dates and seven-day priority for
  new members. [Guide](docs/HALL_OF_FAME.md).
- NPS and quality targets/trends; configurable waiting-time thresholds. Monthly
  Service/Ticket team target and current result are both entered manually and
  remain independent of the podium.
- Optional Sunday in Transfer Tracker, Digitec blue/white TV styling, full employee
  photos, the complete active team on one page and readable gallery captions.
- Weekly DE/EN/FR motto with an optional author; empty weeks are skipped.
- Up to 20 [custom countdowns](docs/COUNTDOWN_PERSONALIZZATI.md) with image, title,
  caption, date/time, individual visibility and automatic expiry.
- Temporary [GTA VI and Doomsday countdowns](docs/COUNTDOWN_TEMPORANEI.md), configured
  for 19 November and 16 December 2026 respectively, with 29 local backgrounds.
  Pages and visibility controls disappear at expiry.
- Celebratory animations and seasonal Halloween, Christmas, Easter and Carnival
  decorations. Halloween ends on 5 November inclusive. Christmas runs from
  1 December through 6 January, with a waving Santa, reindeer, nutcrackers, candy
  canes, trees, lights and snow. [Calendar and effects](docs/DECORAZIONI_STAGIONALI.md).
- Effects respect pause, hidden tabs, reduced motion and disabling; they also
  expire locally while offline. Countdown and archive pages have no decorations.
- Daily/weekly snapshots and backups including images, protected downloads,
  manual backups and CLI restore.
- Signed update manifests and administrator-only availability/installation notices.

## Update protocol and compatibility

Service v4 extends the transactional updater and defaults to
`https://www.luigipranzo.com/myfile/Pulse/update.json`. It uses detached Ed25519
signatures, six-hour checks, structured notes, progress, cancellation and confirmed
immediate installation. Configuration: `deploy/update-source.json`. Selecting
`--channel github` preserves the GitHub channel; there is no automatic fallback.
Raspberry uses its dedicated signed GitHub manifest and platform profile.

[Protocol, architecture, commands and verification](docs/PROTOCOLLO_AGGIORNAMENTI.md).
Changing the privileged root service requires a one-time local upgrade. An ordinary
automatic package preserves the installed service and channel. Release 0.2.5
introduced the new service and both signed protocols: `stable.json` for older blog
services and `update.json` for v4. The configured night window runs after a verified
backup, with rollback and recovery on failure.

Mint installations still using the blog can receive GitHub releases through the
public Aruba relay after its one-time hosting configuration. No token is required.
See [relay instructions](docs/RELAY_BLOG.txt).

After a verified commit on `main`, run:

```sh
python bin/release-github.py --php PATH_TO_PHP --gh PATH_TO_GH
```

The publisher tests, packages, signs, pushes and publishes a complete release.
The signing key stays local. A source commit alone does not trigger an update.
Employee photos, databases, backups, local credentials and private signing keys
are excluded from Git and release packages.

## Data and behavior

SQLite must reside on the device's local disk in `/var/lib/pulse`. An SMB share may
hold source code, but must not host the installation's database.

Monthly content uses `YYYY-MM`; transfers and mottos use ISO weeks; daily tasks
use the local date in `Europe/Zurich`. Archives capture content when the job runs;
they do not automatically aggregate earlier daily snapshots.

An empty KPI is missing, not zero. The podium shows at most three active employees
with a positive result. Ties share a rank; a stable ID breaks the three-person
cutoff when more profiles tie. Photos remain available to archives after removal.

Free text has DE/EN/FR fields. Missing translations fall back to the first available
text; there is no automatic translation. Local TV access does not need administrator
credentials. Other devices need an administrator session or a revocable private TV link.

## Local development

Required PHP extensions: `pdo_sqlite`, `sqlite3`, `gd`, `fileinfo`, `zip`, `curl`,
`mbstring`, `intl`. `exif` is optional; `sodium` is required for signed updates.
No frontend build step.

```sh
php bin/console.php setup-token
php -S 127.0.0.1:8080 -t public public/router.php
```

The built-in server is for development only; use Nginx/PHP-FPM in production.
`PULSE_STORAGE` selects a separate local data directory.

## Tests

```sh
php tests/core.php
php tests/targets-decimals.php
php tests/restore.php
php tests/seasonal-motto.php
node tests/seasonal.cjs
php -d extension=sodium tests/update-protocol.php
# Isolated Linux environment, as root:
python3 tests/updater.py
python3 tests/update-protocol.py
```

Tests create temporary data and cover setup, login, limits, TV authorization,
periods, image backups, history preservation and version notifications.

`tests/browser.cjs` requires Playwright on a workstation:

- `PULSE_TEST_STORAGE`: the server's temporary `pulse-qa-*` data directory.
- `PULSE_PHP`: PHP executable.
- `PULSE_PLAYWRIGHT`: optional Playwright module path.
- `PULSE_BROWSER`: optional Chromium/Chrome executable.
- `PULSE_TEST_URL`: defaults to `http://127.0.0.1:8099`.
- `PULSE_SCREENSHOTS`: optional screenshot directory.

Generate the token and start PHP with `PULSE_STORAGE` pointing to the same temporary
directory, then run `node tests/browser.cjs`.

## Packaging and offline support

Build separate Mint 22.x amd64 and Pi OS Trixie arm64 ZIPs:

```sh
python bin/build-linux-mint-zip.py
```

Outputs in `dist/` include SHA-256 checksums and a file inventory. Database,
employee photos, accounts, sessions and `config/local.php` are excluded. The
workstation needs Python; installation and diagnostics use the Python 3 included
in Mint Desktop. Kiosk supervision can be tested with a simulated browser:

```sh
bash tests/kiosk-mint.sh
```

The diagnostics-only ZIP works on existing installations without reinstalling.
See [offline diagnostics](DIAGNOSI_LINUX_MINT.txt). Installers and diagnostics
produce USB-transferable local reports; they omit database contents, photos,
sessions and HTML bodies, and redact recognizable credentials. Nothing is sent
automatically. The builder also creates `PULSE-Diagnosi-Linux-Mint-VERSION.zip`.
Linux support tests: `python3 tests/support-mint.py`.

## Deployment work and verification limits

Configure real administrators, employees, photos and content, any blog update
channel, desktop autologin, resolution and blanking. Copying backups automatically
to a NAS or external drive is not configured. Excel/CSV import and integration
with Galaxus systems are not included. Linux services, reboot behavior and TV
performance must be checked on the actual device.

Historical 0.2.4 repair: the separate `PULSE-Riparazione-0.2.4.zip` release asset
fixes the missing `NoRedirect` symbol. On Mint, extract it and run
`sudo bash deploy/upgrade-mint.sh`. It uses the verified original package,
updates immediately with backup and preserves GitHub. It does not contain the
new `update.json` protocol.
