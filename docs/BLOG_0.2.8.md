# PULSE 0.2.8: decimal Team Targets and immediate updates

> Superseded by 0.2.9: installed validators reject the 0.2.8 root launcher.
> Use a later release and the [current procedure](ABILITARE_AGGIORNAMENTO_IMMEDIATO.md).
> These application tests did not cover installed-service ZIP acceptance.

0.2.8 fixes Service/Ticket target/current values in Team Targets. Values below 1,
such as **0.6** or **0,6**, are stored for the selected month and displayed without
integer rounding. Updates explicitly offers **Download and install now**, with
confirmation of the displayed version and rejection of duplicate busy requests.
Service v4 verifies the signed package and backup, then can install during the day.

The original package included `aggiorna-ora.sh` for older services:
`sudo bash aggiorna-ora.sh --channel blog` (or `--channel github`). This launcher
is historical and caused the package problem above; use the corrected procedure.
EN/DE/FR guides were updated. Data, accounts, photos, settings, history and 0.2.7
decorations were preserved, with no schema migration or repeated setup.

[Historical package](https://www.luigipranzo.com/myfile/Pulse/pulse-0.2.8.zip) ·
[Guide](https://www.luigipranzo.com/myfile/Pulse/guide/index.html)
