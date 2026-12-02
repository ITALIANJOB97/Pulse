# PULSE update protocol — 0.2.9, 2 November 2026

Service v4 was included in application release 0.2.5. An ordinary automatic app
update does not replace the root service: activate v4 once with
`deploy/upgrade-mint.sh` on Mint. Blog packages contain `stable.json` for older
services and `update.json` for v4. Published 0.2.4 ZIPs are unchanged; the separate
0.2.4-R2 recovery kit does not contain 0.2.5 application features.

## Architecture

PHP 8.3, SQLite and plain HTML/CSS/JavaScript, without a frontend build. HTTP
entry: `public/index.php`; `app/bootstrap.php` loads configuration/database/services.
Settings: `config/defaults.php` and optional `config/local.php`. Store data stays
in `/var/lib/pulse`.

The existing Python updater was extended, not replaced by another installer.
`deploy/updater.py` retains the global lock, staging, verified backup, transaction,
`/opt/pulse/current` switch, HTTP health check and rollback. Privileged production
code is root-protected in `/usr/local/lib/pulse`. `deploy/update_protocol.py`
separates testable parsing, validation and HTTPS. `app/update_protocol.php`
performs informational checks when the Mint service is absent and validates
administrator commands; it does not install PHP code.

`/api/updates` requires administrator authentication. Check/install commands also
require CSRF protection. TV does not show update notices; the browser reads
service status without receiving credentials.

## Single source configuration

`deploy/update-source.json` defines:

- Name: PULSE · Dietikon; exact case-sensitive program ID: `Pulse`.
- Base: `https://www.luigipranzo.com/myfile/Pulse/`.
- Manifest: `https://www.luigipranzo.com/myfile/Pulse/update.json`.
- Detached signature: `update.json.sig`.

Use the existing www host. Blog redirects, including to the non-www host, are
not followed. PHP, Python and publishing tools read the same program/URL configuration.

## Manifest contract

Historical 0.2.4 example, illustrating the format only:

```json
{
  "schemaVersion": 1,
  "program": "Pulse",
  "version": "0.2.4",
  "downloadUrl": "https://www.luigipranzo.com/myfile/Pulse/pulse-0.2.4.zip",
  "sha256": "e0bc9c2b95f5b19dd2b131d5447c81c355533821251d5d2302ec724810e1c8af",
  "size": 206687,
  "mandatory": false,
  "minimumSupportedVersion": "0.2.0",
  "releaseNotes": {"features": [], "improvements": [], "fixes": []}
}
```

Required: schemaVersion, program, version, downloadUrl, sha256. Optional fields
publishedAt, mandatory, minimumSupportedVersion, size and releaseNotes are
validated when present; unknown future properties are tolerated. Versions are
stable numeric triples X.Y.Z: 1.10.0 > 1.9.0. Reject prereleases, SemVer metadata,
leading zeroes and malformed versions. Equal/lower versions are not installed.

Notes are plain-text lists; HTML/scripts render as text. Optional `pulse` fields:
minUpdater (default 4), phpMin (8.3.0), dbSchema (1), platform (linuxmint22-amd64).
Incompatible requirements block installation and require manual intervention.

Ed25519 remains mandatory: a JSON checksum alone does not authenticate a release.
`update.json.sig` is the Base64 signature of the exact JSON bytes. The private
key stays on the workstation.

## Checks, consent and installation

The timer starts about two minutes after boot and checks local commands every
15 seconds. Automatic network checks are at least six hours apart, even after
errors; manual checks can run earlier. Updates polls status every two seconds.
Without the Mint service, PHP checks after initial page rendering and notification
checks use the same six-hour limit. Network I/O does not block initial HTML.

The page shows installed/remote versions, date, categorized notes, size, mandatory
status, percentage, downloaded bytes, speed and file count (one package). Without
a declared/server size, progress stays indeterminate.

- **Check for updates:** request a manual check from the existing service.
- **Download and install now:** explicitly confirm the displayed version, also
  validated server-side. Reject stale/busy requests. Install when picked up,
  including daytime or after a previous postponement.
- **Remind me later:** postpone 24 hours and revoke a pending immediate request.
- **Skip this version:** allowed only when mandatory=false, enforced server-side.
- **Cancel download:** stop transfer and remove the partial file, not an installation
  transaction already running. A blocked read may take up to 20 seconds to cancel.
  The same version does not restart automatically after cancellation.

mandatory=true prevents skipping; it does not override disabled automatic
installation. Existing authorized night policy remains. Every installation
requires a protected verified backup. Migration/HTTP health failures restore code/data.

## Transport and validation

HTTPS with normal TLS verification; no blog redirects. Read timeout 20 seconds;
download timeout five minutes; manifest limit 1 MiB; package limit 100 MiB.
ETag/If-None-Match accepts 304 only with a valid signed cache. HTTP 403/404/500,
timeout, offline and bad signatures produce usable error messages without
interrupting the dashboard. No external fallback source.

downloadUrl must be one .zip filename in the official directory. Reject other
hosts, explicit ports, userinfo, queries, fragments, percent encoding, `..` and
subdirectories. Downloads go to `/var/lib/pulse-updater/downloads`, never over
active code. Verify existence, declared size, SHA-256, ZIP CRC, exact CONTENTS.sha256
inventory and package version. Remove altered files. The global lock prevents
concurrent operations; interrupted .partial files are removed on next startup.

`journalctl -u pulse-updates` records checks, versions, downloads, hashes,
cancellation and installation. PHP logs error codes without credential URLs,
full manifests or store data.

## Publishing and the one-time Mint upgrade

Review ZIPs are not production updates. Choose a higher VERSION and real release
notes, then run `python bin/build-linux-mint-zip.py`. `php bin/publish-release.php
publish-blog` signs stable.json/update.json with real size/hash using the local
key. Structured notes are in `deploy/release-changes.json`.
For a manually prepared manifest:

```sh
php -d extension=sodium bin/sign-update.php /path/update.json /path/pulse-VERSION.zip
```

This validates JSON/package/version and creates only update.json.sig. It does
not alter the JSON, choose version/notes or overwrite an existing signature.
Upload ZIP, signature and finally update.json; exclude manifest/signature from cache.

Initial local upgrade:

```sh
sudo bash deploy/upgrade-mint.sh --channel blog
```

`blog` is v4's default and uses update.json. Explicit `--channel github` retains
GitHub; this is configuration, not fallback. Legacy v1 keeps stable.json;
v2/v3 keeps GitHub. Uploading update.json does not reconfigure a root service.
New controls require v4. The GitHub-to-blog relay continues serving stable.json
for older clients and does not invent/rewrite update.json. Retain that feed while
v1 installations remain.

## Reproducible workstation checks

```sh
php -d extension=sodium tests/update-protocol.php
php tests/core.php
php tests/features-020.php
php tests/podium-decimals.php
php tests/targets-decimals.php
php -d extension=sodium tests/signatures.php
php -d extension=sodium tests/blog-relay.php
php tests/restore.php
python bin/build-linux-mint-zip.py --review
```

In isolated Linux, as root, using test temporary paths only:

```sh
python3 tests/updater.py
python3 tests/update-protocol.py
python3 tests/support-mint.py
python3 tests/repair-mint-024.py /path/PULSE-Dietikon-Linux-Mint-0.2.4.zip
```

Synthetic releases exercise higher/equal/lower versions, malformed JSON, invalid
signature, external domains, insecure HTTP, network failures, ETags, mandatory
updates, cancellation and checksums. Transaction tests use real SQLite/media
with simulated PHP/systemd. Repair testing uses a real local HTTP server on 8080.
Never run these on production. Visual simulation requires a separate laboratory
copy and test key/manifest; do not change store URLs or trusted keys for tests.
