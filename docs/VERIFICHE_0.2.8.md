# PULSE 0.2.8 verification — 2 November 2026

> Superseded by 0.2.9: installed validators reject the 0.2.8 root launcher.
> Use a later release and the [current procedure](ABILITARE_AGGIORNAMENTO_IMMEDIATO.md).
> Application checks below did not test installed-service ZIP acceptance.

## Fix and compatibility

Team Targets used step=1 inputs and zero-decimal TV formatting. Target/current
values now accept dot/comma and retain fractions. Server limits: 0–100000000;
blank remains null and zero remains valid. Monthly storage, TV payloads and
snapshots preserve the value without a SQLite migration.

Download and install now uses existing v4. The form sends the displayed version;
the server rejects stale/missing confirmations and busy requests. Verified
download, backup, transaction and recovery remain. The historical root launcher
aggiorna-ora.sh delegates to Mint upgrade with --channel blog|github. Automatic
app ZIPs preserve the root service; older services require local upgrade for v4.

The initial checkout said 0.2.6, but dist already held a signed 0.2.7 package.
0.2.8 retains the exact shipped Halloween assets/tests recovered from that package.
The existing signing key was not replaced.

## Executed checks

Isolated local source copy matching application workspace files, temporary data
only. Initial UNC/Windows sandbox runs hit Node path and PHP ACL limitations;
complete tests were rerun outside the sandbox on the local copy only.

- Core: 34 checks; existing Sunday/manual-target/month/blank/zero/history/health/account tests passed.
- Service Podium decimals: 20 checks; Team Targets: 46 checks covering 0.6, 0,6,
  0.01, small values, zero, blank, limits, invalid inputs, snapshots and separate months.
- Protocol/UI: 77 checks including version confirmation and busy requests.
- Restore: DB/images/safety backup/sessions/checksums/paths/cleanup passed.
- Seasons/motto: 44; relay/source: 31; Ed25519 valid/tampered/wrong-key/malformed checks passed.
- All component/test PHP/Python and JS syntax passed.
- Seasonal browser logic: 11 checks plus 0.2.7's 160 Halloween routes, edges,
  pause/resume, reduced motion, expiry and cleanup passed.
- Real Chrome/PHP/temporary SQLite: dot/comma save/reload, blank/zero, EN/DE/FR
  TV fractions and 0.6/0.8=75%, cancelled/accepted confirmation, version-bound
  request, hidden button while busy/legacy, and legacy immediate instructions.
  No JavaScript errors. Full HD screenshot: dist/PULSE-Team-Targets-0.2.8.png.

## Distribution and limits

Blog package includes application, signed stable.json/update.json, EN/DE/FR guide,
upload/immediate-update instructions and announcement. Excludes real data/private
keys; upload manifests last without editing bytes.

No physical Mint or Linux root/systemd tests were run from this Windows workstation.
The transactional updater was unchanged. At handover, operator upload/installation
remained outstanding. GitHub devices need the corresponding release or local
upgrade; a blog upload alone does not reach them.

Commands: `php tests/targets-decimals.php`, `php tests/update-protocol.php`,
`node tests/targets-decimals.cjs` with PULSE_PHP/PULSE_PLAYWRIGHT/PULSE_BROWSER.
Results: dist/PULSE-Test-PHP-0.2.8.json and dist/PULSE-Test-Browser-0.2.8.txt.
