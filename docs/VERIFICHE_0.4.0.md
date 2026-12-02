# PULSE 0.4.0 verification — Raspberry and new branches

24–25 November 2026: only the Raspberry preview was prepared/published on GitHub.
No blog upload, store Mint installation or access to real store data.

## Executed evidence

| Behavior | Test | Result |
|---|---|---|
| Code-free setup only after local preparation | php tests/onboarding.php | 61 checks: closed by default, LAN/IPv6, Host/Origin/proxy/CSRF/password, marker, permanent closure, one IP |
| HTTP flow and welcome/display transition | python tests/onboarding-http.py --php PATH | Temporary PHP/DB; first admin, rejected invalid requests, single admin, redirects and refused second preparation |
| Existing features/data | 13 PHP suites including onboarding | All passed: core, features, decimals, Hall, countdowns, seasons, protocol, relay, signatures and backup/restore |
| PHP syntax | php -l in app/bin/public/config/tests | Passed |
| Mint/Raspberry updater | tests/updater.py in WSL | 41 tests passed; real temporary SQLite/media, simulated PHP/services |
| Correct PHP units | Mint/Pi bootstrap tests | Pi PHP 8.4 recovery/backup; Mint PHP 8.3 retained |
| Cross-platform rejection | RaspberryPlatform tests | Other manifests, ARM32 and unsupported systems rejected |
| Existing update protocol | tests/update-protocol.py | 27 passed |
| USB diagnostics | tests/support-mint.py | Seven passed, redaction and diagnostics after installer failure |
| Kiosk before setup | tests/kiosk-mint.sh, simulated browser | Welcome/HTTP wait, crash restart, single instance, stop, separate profile and sandbox passed |
| Installer syntax | bash -n | Passed |
| Two platform signatures | tests/raspberry-publisher.py --php PATH | Real publisher, ephemeral key: URL/platform/size/SHA256/signatures verified |
| TV welcome | Local Full HD browser | One readable LAN address, no clipping, no code field and blank branch name |
| Package | Builder and package-compatibility.py | CRC/inventory/hashes; altered files/unsupported paths rejected |

PHP 8.3.36 on Windows; deployment Python on Ubuntu WSL as root only in temporary
paths. Tests installed/restarted no system services; systemd/Chromium were simulated.
Repeatable Linux commands: tests/platform-linux.sh. Initial fixture failures
(missing OS codename, old diagnostic callback signature, open SQLite connections)
were fixed and affected tests passed on rerun.

On 25 November, after single-IP selection, reran 61 onboarding/34 core checks,
HTTP flow and syntax of both changed PHP files. Covered Ethernet/Wi-Fi, DHCP
change, disconnected/offline interfaces, IPv6 and VPN routes. HTTP verifies no
more than one address card. Full HD screenshot: dist/raspberry-single-ip-preview.jpg.
Other suites above were run on 24 November. Review artifact:
dist/PULSE-Raspberry-Review.zip, replacing the earlier local 0.4.0 candidate for testing.

## GitHub terminal installer

On 25 November, raspberry-online.py passed 16 Windows/WSL tests: pinned URL,
download/hash, truncation/size/redirect rejection, safe extraction, non-root user,
ARM64, reinstall refusal, desktop/autostart, pre-reboot checks and TV-only repair.
Network/sudo/services/reboot were simulated. Python syntax passed; raspi-config
commands were checked against official Trixie source, not executed on hardware.
bin/build-raspberry-online.py builds ZIP/bootstrap with embedded hash/SHA256SUMS
for a separate prerelease. Building assets does not publish or change stable Mint.

## Preview publication

Authorized [v0.4.0-raspberry-preview.1](https://github.com/ITALIANJOB97/Pulse/releases/tag/v0.4.0-raspberry-preview.1)
published on 25 November from `a36e483c6a96ded723193d6ab845b357985640bb`, branch
codex/raspberry-onboarding. It remained a prerelease; latest stayed v0.3.3 at that
time. Three assets: installer, Raspberry ZIP, SHA256SUMS. Upload sizes/hashes and
anonymous downloads verified. Real bootstrap download/extraction validation ran
without installing components on the test workstation.

ZIP: 19,055,382 bytes, SHA256
`247d06261b9b8e822e8ae2ff516f9413e42b8ceb2d21d03dd7b25d60eecbf7c5`.
Published assets remain immutable; later notes record results only.

## Historical limits and handover acceptance

No physical Raspberry was available. Pi OS Trixie apt installation, PHP 8.4 ARM64,
desktop/labwc, actual reboot and Pi 3B+ 1 GB performance/temperature/memory were
not tested, nor branch networks. Publisher fixtures used only ephemeral keys.

Before handover: clean install, boot/autostart, setup from a second PC, at least
30 minutes of 1080p rotation with images/effects, backup/restore and an end-to-end
signed update. At preview publication, no stable-raspberry.json existed in the
stable release; 0.4.1 subsequently added it. The Luigi character is excluded
from this base derived from 0.3.3.
