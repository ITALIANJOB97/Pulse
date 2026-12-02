# New branches: Raspberry Pi and first access

2 December 2026: initial 0.4.0 preview installer, application update 0.4.1.
[Automatic terminal installation](INSTALLAZIONE_ONLINE_RASPBERRY.md) ·
[Complete deployment guide](../INSTALLAZIONE_RASPBERRY.txt).

Each branch has its own server, administrators, employees and content.
Target: Raspberry Pi OS Desktop 64-bit Trixie, PHP 8.4, port 8080.

## Handover

Luigi installs with `sudo bash deploy/install-raspberry.sh --branch-setup`, enables
desktop autologin and `pulse-enable-kiosk`, tests reboot and ships the device
without creating the branch administrator. The manager connects network/display,
reads the TV IP and completes setup from a LAN PC. Normal installations retain
code protection; updates do not enable code-free setup. New Mint devices can
explicitly use `sudo bash deploy/install-mint.sh --branch-setup` as well.

## Access boundaries

The local CLI creates `/var/lib/pulse/branch-setup.json` only for a never-configured
database. The local `/welcome` page shows one private LAN address with port 8080,
refreshing every ten seconds. It selects the OS primary connection if it belongs
to an active LAN interface. With no usable route or a VPN route, it prefers
Ethernet IPv4, then Wi-Fi; private IPv6 is used only without IPv4. Loopback,
bridges and known VPN interfaces are excluded. Without a valid address it waits.

When code-free setup is explicitly enabled, `/setup` does not receive/display
the code. It requires a private/loopback source, Host matching an actual local
IP and a consistent Origin. Proxies do not enable bypass. CSRF, sessions and
password policy remain. The first admin is created in SQLite `BEGIN IMMEDIATE`.
Setup consumes the marker/code; a leftover marker is ineffective after
`installed_at`. Removing administrators does not reopen setup. A system
administrator can cancel preparation with `cancel-branch`.

## Separate platform updates

The root service identifies the OS using `/etc/os-release` and `dpkg`:

| System | Runtime | GitHub manifest | ZIP |
|---|---|---|---|
| Mint 22.x amd64 | PHP 8.3 | stable.json | pulse-VERSION.zip |
| Pi OS Trixie arm64 | PHP 8.4 | stable-raspberry.json | pulse-raspberry-VERSION.zip |

Each Ed25519-signed manifest declares its platform, URL and package SHA256.
Profiles reject each other's manifest. Raspberry uses public GitHub; the
existing blog feed remains for Mint. Downloaded web code runs as www-data and
does not replace the root service. FPM, recovery and backup units use the correct
runtime. Failure restores verified code/data and restarts the same platform PHP.
No schema change or cross-branch migration.

The builder creates both ZIPs; the publisher signs both manifests and keeps
the release in draft until all assets are uploaded. GitHub Source code ZIPs
are not installation packages. Release 0.4.1 updates installed applications;
the full physical installer/kiosk test remains necessary before handover.

## Performance limits

Raspberry uses one FPM worker and keeps the Chromium sandbox enabled. Existing
pause/effects controls remain. Measure performance on the actual Pi 3B+ with
1 GB RAM and the branch display. [Verification record](VERIFICHE_0.4.0.md).

## Remote branch access — proposal, not enabled

The recorded proposal, in the absence of a corporate VPN, is Tailscale on the
Dietikon Mint, Zurich/Kriens Raspberry devices and Luigi's computer, subject to
IT agreement. MagicDNS names would avoid dependence on branch IP addresses.
References: [Linux](https://tailscale.com/docs/install/linux),
[MagicDNS](https://tailscale.com/docs/features/magicdns).

Proposed names, not active addresses:

| Branch | Proposed private address |
|---|---|
| Dietikon | `http://pulse-dietikon:8080` |
| Zurich | `http://pulse-zurich:8080` |
| Kriens | `http://pulse-kriens:8080` |

Policy should restrict authorized maintainers to TCP 8080 on PULSE servers.
Each dashboard's administrator login remains required. No corporate subnet
routing, exit node or public Internet exposure is needed. Verify actual firewall
and access policy: [device connections](https://tailscale.com/docs/how-to/connect-to-devices),
[access rules](https://tailscale.com/docs/features/access-control/grants/grants-explained).

Select an appropriate business plan; the proposal noted Personal as
non-commercial. Check [current plans](https://tailscale.com/pricing) before adoption.
Remote access requires powered-on servers and Internet. Local dashboard operation
continues without the remote connection. This preparation installs no VPN and
changes no firewall or access rules.
