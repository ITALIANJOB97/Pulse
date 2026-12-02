# PULSE 0.2.0 — original development proposal

17 October 2026. **Historical proposal**, not a current deployment checklist.
At the time this work was not implemented. This document does not enable updates
or change installed versions. See the current update/deployment guides for operation.

## Verified starting point

- Linux Mint 22.3 amd64, PHP 8.3, left on overnight; store PULSE 0.1.1 and working source 0.1.2.
- Hourly HTTPS manifest checks/notes, but no package installation.
- Code under /opt/pulse/releases/VERSION, current symlink, separate /var/lib/pulse data.
- Award/podium photos used object-fit: cover; team pages held groups of eight;
  gallery captions were absolutely positioned.
- The non-www domain redirected to www.luigipranzo.com.
- On 17 October, /myfile/Pulse/ on www returned 404. A directory URL alone did
  not prove the physical directory absent; uploaded files needed individual checks.

## Proposed blog updates

Static HTTPS distribution with a local Mint service to check, verify and install.
No inbound connection to the corporate PC is required. Proposed base:
https://www.luigipranzo.com/myfile/Pulse/

```text
Pulse/
  stable.json
  stable.json.sig
  releases/
    0.2.1/
      pulse-0.2.1.zip
```

Manifest fields: application ID, manifest schema, stable channel, version,
publication/expiry, minimum starting/updater versions, PHP/platform requirements,
ZIP URL/size/SHA-256, database schema and EN/DE/FR notes. Packages contain only
code/assets/versioned migrations, excluding databases, employee images, local
configuration, credentials, backups and sessions. Private signing key stays on
the release workstation; public key is installed once in a root-owned Mint file.

Ed25519 signs the exact manifest, binding URL/version/requirements/package hash.
The updater checks the signature before trusting a release; checksum alone does
not authenticate the publisher. Publishing sequence:

1. Test release, generate ZIP/hash/manifest and sign locally.
2. Upload the immutable ZIP; verify HTTPS download, size and hash.
3. Upload manifest/signature last. Mismatches during the two uploads must fail
   safely and retry without activating code.
4. Avoid long manifest/signature caching; versioned ZIPs may be cached.
5. Never replace a package under the same version; publish a higher version.

## Proposed schedule and UI

Check every 30 minutes and at boot; configurable 03:00–04:00 Europe/Zurich window.
Only announce a scheduled release after manifest/requirements validation and
package preparation. Localized plain-text notes; distinguish unavailable check,
available version, downloading/verifying, ready for night with date/time,
installing, installed, failed and recovered states.

Administrators can check now, postpone or pause automatic updates. The original
proposal included detailed admin and discreet TV notices. Scheduling stays local:
a remote manifest cannot force daytime installation. Jobs resumed outside the
window wait for the next night. Network failure does not stop the dashboard;
no automatic downgrades or endless retries of a failed release.

## Proposed transaction

1. Lock; recheck signature, hash, free space, version and requirements. Reject
   escaping paths, symlinks, unexpected files and oversized archives.
2. Extract to an inactive release directory.
3. Put PULSE in maintenance, block new writes and wait for current operations;
   coordinate backup/jobs. TV retains its loaded page with a brief notice.
4. Create/verify a consistent SQLite and referenced-image backup; record old
   release/schema/backup path. Abort if backup fails.
5. Run migrations as the application user, separate from privileged deployment.
6. Atomically switch current; check startup, DB, schema, endpoints and assets.
   HTTP 200 alone is insufficient.
7. Only then enable writes, record installed version and reload TV.
8. On failure, keep maintenance, restore old code and verified database, recheck,
   then reopen. If recovery also fails, retain explicit maintenance/reporting;
   never report success.

Restore before reopening writes to avoid losing changes after declared success.
A persistent journal supports power-loss recovery. Proposed retention: two working
releases and five pre-update backups, protecting the active transaction backup
outside normal manual-backup rotation.

## Permission boundaries

Web code can request validated schedule/pause/postpone settings, but cannot change
trusted keys, updater code, origin or executable commands. The privileged service
performs only defined deployment operations; backups/migrations use www-data.
No arbitrary root scripts in packages. PHP, OS package or updater-service changes
need a separate procedure, not a remote manifest command. Keep TLS verification
and restrict source/redirect paths; arbitrary internal-network URLs are forbidden.

## First migration

0.1.1 lacks automatic installation, so one USB-based upgrade procedure is required:
preflight/backup, service/public-key install, upgrade to 0.2.0 preserving data,
health/status verification and a local diagnostic report. This differs from the
first-installation script. Proposed 0.2.1 would test the night cycle on real Mint.
Only outbound HTTPS is needed; use a required corporate proxy without disabling
certificate verification.

## Proposed product changes

1. Separate online EN/DE/FR help pages, proposed /pulse/guida/, covering setup,
   employees, content, TV, settings, backups and updates. Help button in-app;
   dedicated WordPress pages rather than blog posts; demo data only. Publishing
   requires authorized site access; nothing was published at proposal time.
2. Sunday means Transfer Tracker: initially enabled for compatibility, six
   columns/form/totals when disabled; preserve Sunday values and snapshot preference.
3. Signed updates as above.
4. Visible primary actions, short help, TV preview, save confirmation and clear update states.
5. Full employee photos with preserved proportions, consistent backgrounds and
   rectangular frames in awards/podium/admin previews.
6. One Store Team page, grouped by manager/deputy/supervisor/team; responsive grid
   and readable type, tested against actual staff count/long names.
7. Digitec blue from official material and white text; retain status/celebration colors.
8. Dedicated wrapping gallery-caption area with adaptive height; image uses
   remaining space, without footer/container clipping.

## Required release checks in the proposal

Migrate a 0.1.1 copy with photos; Sunday preservation/totals/archives; portrait,
landscape and square photos; long names/captions; actual-size one-page team;
1080p/4K in EN/DE/FR; bad signature/hash, truncated/malicious ZIP, full disk/offline;
migration/HTTP failure and reboot at every transaction stage; no activation after
backup failure; code/database rollback; daytime/duplicate jobs stay outside the
window; real Mint installation and first blog release.

References:
- https://www.php.net/sodium-crypto-sign-verify-detached
- https://libsodium.gitbook.io/doc/public-key_cryptography/public-key_signatures
- https://manpages.debian.org/testing/systemd/systemd.timer.5.en.html
