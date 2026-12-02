# Raspberry: automatic LAN priority

25 November 2026. Optional component for Raspberry Pi OS Trixie with NetworkManager
and systemd. It can be added after PULSE installation without reinstalling the app.

## Behavior

- Check physical Ethernet interfaces, including USB, every five seconds.
- Turn Wi-Fi off only when cable carrier is present, NetworkManager reports an
  active connection and LAN has valid IPv4. Exclude link-local 169.254.x.x,
  loopback, multicast, bridges, virtual Ethernet and VPN interfaces.
- Cable carrier without an IP does not disable Wi-Fi. Internet on LAN is not
  required because PULSE must work on the internal network.
- When all valid LAN connections disappear, restore Wi-Fi only if this helper
  disabled it. Saved networks remain; reconnecting depends on availability and
  NetworkManager autoconnect settings.
- Persist ownership of the Wi-Fi change across reboot, including reboot without cable.

LAN remains preferred while enabled. Disable the helper to intentionally use
Wi-Fi alongside LAN. It changes no profiles, passwords, static addresses, DNS
or PULSE data.

## Install once per Raspberry

Use the **local terminal**: a remote Wi-Fi session can disconnect when LAN is ready.

```bash
curl --fail --show-error --location --proto '=https' --proto-redir '=https' \
  https://raw.githubusercontent.com/ITALIANJOB97/Pulse/codex/raspberry-onboarding/deploy/raspberry-lan-wifi.py \
  -o raspberry-lan-wifi.py && \
sudo python3 raspberry-lan-wifi.py install
```

No reboot needed. Creates `/usr/local/bin/pulse-lan-wifi`, private state in
`/var/lib/pulse-network`, and `pulse-lan-wifi.service` / `pulse-lan-wifi.timer`.
It refuses unrelated files and keeps a private backup before replacing its own files.

## Status and disabling

```bash
sudo pulse-lan-wifi status
sudo pulse-lan-wifi disable
```

Disable restores Wi-Fi only if the helper turned it off. Previously manual-disabled
Wi-Fi stays off. To turn it on explicitly after disabling:

```bash
sudo nmcli radio wifi on
```

Re-enable: `sudo pulse-lan-wifi install`.
Diagnostics: `sudo journalctl -u pulse-lan-wifi.service -n 30 --no-pager`.
A NetworkManager read failure is not interpreted as LAN readiness; failed
changes retain state for the next attempt.

## Verification and distribution

17 Windows/Linux tests with simulated radios/NetworkManager cover ready LAN,
pending DHCP, disconnected cable, invalid IPs, virtual/USB Ethernet, disabling,
restore, manually disabled Wi-Fi, errors, persisted reboot markers and installation.
Units passed `systemd-analyze verify`. No real network/service changed in tests.
Physical cable plug/unplug testing remains necessary.

The helper is separately downloadable from the Raspberry branch. It does not
replace immutable preview assets or activate automatically with an application update.
[nmcli reference](https://networkmanager.dev/docs/api/latest/nmcli.html).
