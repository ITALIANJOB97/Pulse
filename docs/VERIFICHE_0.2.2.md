# PULSE 0.2.2 — historical private GitHub verification

Updater v2 reads stable ITALIANJOB97/Pulse releases through the GitHub API.
Signed Ed25519 manifests bind version, package size and SHA-256. The system
token is separate from application data and is not distributed.

33 Linux tests passed in WSL/Ubuntu temporary paths: installation, data/backup,
failures, interruption recovery, night windows, blog configuration migration,
credential permissions, dropping Authorization on CDN redirects, rejecting bad
repositories/URLs/tags and matching the package to the signed version.
Configuration tests also reject unknown sources before replacing the service.

At this version the repository was private; Mint required a Contents: Read-only
credential and a one-time manual v1→v2 service upgrade. SQLite schema was unchanged.
Tests were not a physical store-PC installation. Follow the current GitHub guide
for current public releases rather than reproducing this historical private setup.
