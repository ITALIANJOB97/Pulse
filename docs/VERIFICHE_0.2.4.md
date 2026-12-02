# PULSE 0.2.4 — decimals and public GitHub

- 20 PHP podium regressions: 0.6, 0.8, 1.25, comma, zero, small values and limits;
  invalid inputs do not overwrite data; inactive employees/months/history retained;
  manual Team Targets unaffected.
- Browser with three fictional employees saved/reloaded 0.6, 0,8 and 1.25.
  TV ranked 1.25, 0.8, 0.6 without integer rounding.
- 33 core checks, 0.2.0 feature tests and Ed25519 checks passed.
- Real PHP 0.2.3→0.2.4 migration preserved tables, accounts/passwords, images,
  archives, settings and TV key.
- 34 Linux/WSL updater tests passed: installation, backup, rollback, interruption,
  integrity, windows and GitHub downloads. Public mode ignores missing/obsolete/
  unsafe legacy credentials; private mode retains its checks.
- 31 relay/source checks passed, including public API access without Authorization.
- SQLite schema and public key distributed since 0.2.0 unchanged.

Blog package retains v1 compatibility. Direct public GitHub requires v3, installed
once through deploy/upgrade-mint.sh; automatic app packages do not change the root
service. Tests use temporary/synthetic data and do not certify the store PC or Aruba
Cron. Values truncated by previous versions must be re-entered.
