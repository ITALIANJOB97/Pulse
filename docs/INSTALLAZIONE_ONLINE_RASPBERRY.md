# Raspberry: download and install from the terminal

The [Raspberry preview](https://github.com/ITALIANJOB97/Pulse/releases/tag/v0.4.0-raspberry-preview.1)
was published on 25 November 2026. Anonymous installer/ZIP downloads, SHA256 and
extraction were verified. Since 2 December, [0.4.1](https://github.com/ITALIANJOB97/Pulse/releases/tag/v0.4.1)
provides the signed Raspberry update manifest. The command below remains pinned
to the initial 0.4.0 installer; after setup, update through Updates.

For automatic Wi-Fi off/on when LAN becomes ready/disconnects, see the separately
installed [optional LAN/Wi-Fi helper](RASPBERRY_LAN_WIFI.md).

## Prerequisites

Fresh Raspberry Pi OS **Desktop 64-bit Trixie**, Internet and a desktop user with
sudo. Run as the normal user, not root; the installer asks for sudo as needed.
Python 3 and curl are included in the normal Desktop image.

## Run on the Raspberry

```bash
curl --fail --show-error --location --proto '=https' --proto-redir '=https' \
  https://github.com/ITALIANJOB97/Pulse/releases/download/v0.4.0-raspberry-preview.1/install-pulse-raspberry.py \
  -o install-pulse-raspberry.py && \
python3 install-pulse-raspberry.py --branch-setup --reboot
```

The bootstrap pins the PULSE repository, tag, version, package size and SHA256.
It rejects incomplete/altered downloads, redirects outside allowed GitHub hosts
and unsafe ZIP paths. HTTPS authenticates the first script download; its embedded
hash binds the ZIP but is not an independent bootstrap signature. Subsequent
PULSE updates use the existing signed protocol.

The installer:

1. Checks model, OS, architecture and absence of an existing installation.
2. Downloads/extracts the verified package into `~/PULSE-install-...`.
3. Installs dependencies, server, backup and updater through the Raspberry installer.
4. Enables one-time code-free setup **only with `--branch-setup`** on authorized new devices.
5. Enables TV for the calling desktop user, desktop autologin and disabled screen blanking.
6. Checks configuration/services and reboots only after success and with `--reboot`.
   Omit that flag to reboot manually.

After reboot, server/TV start automatically and the TV shows one LAN address on
port 8080. The manager opens it from a PC and configures PULSE. Desktop autologin
does not remove the PULSE administrator login required after setup.

## Failure or TV-only reconfiguration

Downloads, extracted code and `diagnostica/` remain in `~/PULSE-install-...`.
A failed installation does not automatically reboot. Do not delete `/var/lib/pulse`
or force reinstall. To reconfigure only TV on an installed server:

```bash
python3 install-pulse-raspberry.py --configure-tv --reboot
```

This downloads no packages, reinstalls no server and does not reopen setup.
For application updates use Updates or `upgrade-raspberry.sh` in the
[installation guide](../INSTALLAZIONE_RASPBERRY.txt).

## Build preview assets

Historical commands used for preview 1 (do not overwrite that published tag):

```text
python -X utf8 bin/build-linux-mint-zip.py --platform raspberry --review
python -X utf8 tests/package-compatibility.py dist/PULSE-Raspberry-Review.zip
python -X utf8 bin/build-raspberry-online.py dist/PULSE-Raspberry-Review.zip --tag v0.4.0-raspberry-preview.1
```

Outputs under `dist/Raspberry-Online/v0.4.0-raspberry-preview.1/`:
`install-pulse-raspberry.py`, `pulse-raspberry-0.4.0.zip`, `SHA256SUMS`.
Publish installer previews as **pre-releases**, not latest. Use a new preview
tag for changed assets. The bootstrap source comes from the verified ZIP.

Automated tests simulate network/services. Physical testing of apt installation,
autologin, reboot and TV performance is still required. Release 0.4.1's
`stable-raspberry.json` supports configured devices without reinstalling.

References: [Raspberry Pi configuration](https://www.raspberrypi.com/documentation/computers/configuration.html),
[official Trixie raspi-config](https://github.com/RPi-Distro/raspi-config/blob/trixie/raspi-config).
