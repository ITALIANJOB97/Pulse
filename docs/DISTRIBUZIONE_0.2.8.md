# PULSE 0.2.8 — historical NAS distribution

> Superseded by 0.2.9: installed validators reject the 0.2.8 root launcher.
> Use a later release and the [current procedure](ABILITARE_AGGIORNAMENTO_IMMEDIATO.md).
> The application checks below did not test installed-service ZIP acceptance.

Updated 2 November 2026. These instructions record the original delivery, not a
recommendation to deploy 0.2.8 now.

## Files

NAS: `\\192.168.1.103\Progetti\New_Dashboard\dist`.
User-provided source directory:
`C:\Users\User\.codex\visualizations\2026\11\02\01a19c3d-8919-7172-8a4f-f633c2133ebf`.

| File | Purpose |
|---|---|
| [PULSE-Blog-0.2.8.zip](https://github.com/ITALIANJOB97/Pulse/releases/download/v0.2.8/PULSE-Blog-0.2.8.zip) | Aruba application, signed manifests and EN/DE/FR guide |
| [PULSE-Dietikon-Linux-Mint-0.2.8.zip](https://github.com/ITALIANJOB97/Pulse/releases/download/v0.2.8/PULSE-Dietikon-Linux-Mint-0.2.8.zip) | Local Mint application package |
| [PULSE-0.2.8-Istruzioni-Blog.txt](https://github.com/ITALIANJOB97/Pulse/releases/download/v0.2.8/PULSE-0.2.8-Istruzioni-Blog.txt) | Hosting upload order |
| [PULSE-0.2.8-Aggiorna-Ora.txt](https://github.com/ITALIANJOB97/Pulse/releases/download/v0.2.8/PULSE-0.2.8-Aggiorna-Ora.txt) | Immediate update instructions |
| [PULSE-0.2.8-Testo-Blog.md](https://github.com/ITALIANJOB97/Pulse/releases/download/v0.2.8/PULSE-0.2.8-Testo-Blog.md) | Release announcement |

SHA256 sidecars and extracted `dist/PULSE-Blog-0.2.8/Pulse/` were included.
Local test directories/demo data were excluded.

## Changes

- Team Service/Ticket target/current result accepts decimals below 1 with dot
  or comma; TV does not round to integers.
- Immediate installation confirms the displayed version and rejects stale/busy requests.
- `aggiorna-ora.sh` was intended to support older Mint services, but caused the
  package rejection documented above.
- Updated EN/DE/FR guides, preserved Halloween decorations and unchanged DB schema.

## Original upload and update procedure

Upload the **contents** of Pulse/ to `/myfile/Pulse/` on `www.luigipranzo.com`:
first `pulse-0.2.8.zip` and `guide/`, then `.sig` files, finally `stable.json`
and `update.json`. Keep the inner ZIP compressed; avoid Pulse/Pulse nesting.
Do not edit signed JSON; exclude manifest/signature caching and check version.

On 2 November, public Aruba manifests/signatures/package matched local files.
[GitHub v0.2.8](https://github.com/ITALIANJOB97/Pulse/releases/tag/v0.2.8) was also
published. Blog uploads alone do not reach GitHub-configured Mint.

The original v4 procedure was Updates → Check for updates → Download and install
now. The historical local launcher was `sudo bash aggiorna-ora.sh --channel blog`
(or github), with a verified backup. That package is now superseded; use the
current supported procedure linked above, never the initial installer/setup.

## Copy verification

Existing NAS ZIPs matched local artifacts and were retained without regeneration.
Missing instructions were added. Checks covered both SHA256 sidecars, ZIP CRCs,
all 134 CONTENTS.sha256 entries, identical inner blog/application ZIPs and both
manifests' version/size/hash/Ed25519 signatures using the existing NAS public key.

| Package | SHA-256 |
|---|---|
| PULSE-Blog-0.2.8.zip | `d196c70ca3f6acf7c4a2392dca822b916d7ea76d4abf2238294dc8395400fdc2` |
| PULSE-Dietikon-Linux-Mint-0.2.8.zip | `48850ec76eb069eb97de5cd89d430d4159536283f082a700c5f6caf1c0877c28` |

Local report: `dist/PULSE-Copia-NAS-0.2.8.json`. Functional tests were recorded
separately in [verification](VERIFICHE_0.2.8.md), not repeated for the copy.
No store-PC installation occurred during the copy.

## GitHub publication

Stable v0.2.8 included original packages, signed GitHub/blog/update.json manifests,
Aruba/Mint ZIPs and instructions. Source/Docs were committed under the tag;
store data, credentials and private key were excluded.

Before publication, isolated PHP checks were rerun: core 34, Team Targets 46,
updates 77, seasons/motto 44, relay 31 and signatures. Three signatures and
source/package correspondence were verified. ZIPs/manifests were not regenerated;
new distribution docs remained in the repository without replacing the signed
Aruba package. GitHub responses may be cached briefly. Publication alone did
not establish successful installation on the Mint PC.
