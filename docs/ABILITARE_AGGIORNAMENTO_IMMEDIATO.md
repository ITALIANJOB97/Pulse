# Enable Download and install now

PULSE 0.2.7 already includes the button, but shows it only when the installed
update service reports support (v4). Automatic application packages preserve
the older root service, so an updated dashboard may still need this one-time step.

## Mint using GitHub

1. Download **pulse-0.4.1.zip** from [GitHub v0.4.1](https://github.com/ITALIANJOB97/Pulse/releases/tag/v0.4.1), not Source code.
2. Extract it on Mint and open a terminal in `PULSE-Dietikon-Linux-Mint-0.4.1`, containing `deploy/`.
3. Run and wait for successful completion:

```sh
sudo python3 deploy/updater.py bootstrap --source "$PWD" --channel github
```

This upgrades the service while keeping GitHub. It does not reinstall the app
or replace database, accounts or photos. Signature validation and mandatory
pre-installation backups remain.

4. Reload **Administration → Updates** and select **Check for updates**. Wait for
   the check; the timer normally reads commands every 15 seconds.
5. When a newer release is available, select **Download and install now** and
   confirm. UI wording follows the chosen application language.

Keep terminal errors rather than attempting reinstallation. The button remains
hidden while checking, offline or incompatible, and during download/installation.

## Update the application immediately from the terminal

Alternative to bootstrap plus the dashboard button:

```sh
sudo bash deploy/upgrade-mint.sh --channel github
```

This updates app/service after a verified backup and writes a `diagnostica/`
report. It requires a newer extracted application version. Bootstrap alone can
also be used when that same app version is already installed.

## Blog channel and the historical 0.2.8 package

Only for blog-configured Mint, replace `--channel github` with `--channel blog`
and upload the application plus signed manifests before checking.

0.2.8 included root-level `aggiorna-ora.sh`, rejected by existing validators.
Later packages exclude it and use `deploy/upgrade-mint.sh`. Never edit ZIPs or
signed manifests manually. Do not run install-mint.sh or repeat setup.
