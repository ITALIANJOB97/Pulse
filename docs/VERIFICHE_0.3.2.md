# PULSE 0.3.2 verification

13 November 2026. Windows PHP 8.3.36, Node.js 26.13.0 and Python 3.14. Fictional
database/images/users in temporary directories separate from store installations.

## Application checks

- custom-countdowns.php: 65 checks; create/edit with or without photo replacement,
  retained history, independent visibility, expiry, deletion, capacity and unchanged schema.
- Invalid/past/too-distant dates, DST-skipped times, required initial image,
  size limits, overlong fields and unknown IDs checked.
- HTML/JSON escaping, CSRF rejection, retained validation-error form values and
  stale Settings forms preserving newly created countdowns.
- Simulated DB failures after upload/media insertion: rollback preserves old
  data/photos and removes only the new file.
- Full backup restored with bin/restore.php into separate storage: identical
  countdown records/image SHA256 and preserved existing team/credentials.
- countdowns.php: 112 checks. countdowns.cjs: 15 existing plus nine custom checks
  covering media paths/replacement, expiry/visibility and five-digit days.
- PHP core 34, Hall/awards 53, seasons/motto 44, podium 20, targets 46, protocol 77,
  relay 31, signatures, features-020 and restore passed. Node seasonal/people passed.

## Browser

Local administration and Full HD TV:

- Real create/upload; rejected non-image retained text, then valid upload succeeded.
- Edit title/caption/date without reupload. 100 wide title characters and 280
  caption characters had no horizontal overflow; 698 px content in 882 px available.
- 2099 expiry displayed 26,710 days without overflow. Fixed custom blue/accent CSS precedence.
- Hiding removed the event from open TV on next poll while GTA VI/Doomsday remained;
  re-enabling worked.
- Simulated 15-second expiry removed it from paused/offline TV; admin card became
  Expired without visibility control and remained editable.
- Final 0.3.2 previews saved; no TV console errors. Test routers/images excluded from Git.

## Package and limits

Schema/public key unchanged; Linux service untouched. Release checks cover
internal hashes, binary images, three signed manifests, commit/package correspondence
and current/0.2.4/0.2.7 validators. Final digests/sizes are in signed manifests and
.sha256 files; public-download/NAS-copy verification stays with artifacts.

No access to store Mint/Pi 3, so no new physical root install, systemd or performance
claim. Restore verification covered application storage on a test copy. Real data untouched.
