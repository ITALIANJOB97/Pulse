# PULSE 0.2.9: corrected package and immediate updates

0.2.9 fixes rejection of the 0.2.8 package by installed services. ZIP creation now
runs the updater's extraction validator. Service/Ticket decimal fixes, EN/DE/FR
guides and decorations remain, without a database migration.

If **Download and install now** is absent, activate service v4 once on Mint.
From the extracted 0.2.9 release for a GitHub device:
`sudo python3 deploy/updater.py bootstrap --source "$PWD" --channel github`.
Then reload Updates, check and confirm installation.
[Full instructions](ABILITARE_AGGIORNAMENTO_IMMEDIATO.md).

[GitHub release](https://github.com/ITALIANJOB97/Pulse/releases/tag/v0.2.9) ·
[Guide](https://www.luigipranzo.com/myfile/Pulse/guide/index.html)
