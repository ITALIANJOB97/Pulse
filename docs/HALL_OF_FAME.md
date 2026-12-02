# Hall of Fame and shared monthly awards

Introduced in PULSE 0.3.0; entry-date display added in 0.4.1.

## Add a person

In Administration → Employees, choose **Remove…**:

1. **Hall of Fame:** optionally add a tribute in EN/DE/FR, up to 500 characters
   per language, then confirm. The name/photo are retained and the person leaves
   the active team.
2. **Delete:** remove the person without a Hall card, with explicit confirmation.

Archived photos and history remain available. Current awards, roles and podiums
require active employees, so reassign them to the current team after removal.
In **Hall of Fame**, edit name/photo/tribute or remove a card. Editing does not
recreate an active employee. Tributes follow the TV language, falling back to
available EN/DE/FR text.

## Original entry date

The original timestamp is saved automatically when an employee enters the Hall.
Since 0.4.1, its date appears below the name on TV cards, stories, administration
cards and the editor. Example: **Inducted on 22.10.2026**. Labels support EN/DE/FR.

Dates use **Europe/Zurich** and `DD.MM.YYYY`, even if the browser is in another
timezone. Existing members retain their saved date, not the update date. Changing
the name, photo or tribute neither changes the entry date nor renews priority.
The date is read-only. Missing/invalid imported timestamps show an unavailable
label rather than an invented date. No SQLite migration.

Available in [0.4.1 for Mint and Raspberry](https://github.com/ITALIANJOB97/Pulse/releases/tag/v0.4.1).
Existing members do not need to be re-entered.

## Two TV pages

- **Hall of Fame:** centered title/gold emblem and cards with full photo, name
  and date. At most six cards per screen, with automatic pagination.
- **Hall of Fame · Stories:** photo, name, date and centered tribute. Each visit
  selects a person; the random cycle covers all eligible members before repeating
  and avoids consecutive repeats when possible.

Enable the pages separately in Settings. Empty collections are skipped.
New members receive priority until the same Swiss local time seven days after
entry. Stories rotate among newcomers during that period, then use the full
collection. The grid always includes everyone. Edits do not extend priority.
Expiry continues while offline using server time from the last successful refresh.

## Two Employees of the Month

In Content → Employee of the Month, choose the month and first employee. The
optional second employee must be different. Both share the page equally and use
one message. Leave the second blank for a single award, or both blank to remove
that month's award. Existing single awards and archives remain readable.

## Data, backups and checks

Hall content is stored as `hall/all`, with no SQLite schema change. Transfer is
transactional: a failed save leaves the employee active. Daily, weekly and manual
backups include tributes/photos. Existing archives are not rewritten.
Tests: `php tests/hall-awards.php` and `node tests/people.cjs`.

1 December verification: 65 PHP checks and the people JavaScript suite passed,
including with process timezone Pacific/Honolulu, Swiss midnight, DST and invalid
dates. Browser checks covered six Full HD cards, stories, EN/DE/FR labels and
390 px administration without horizontal clipping. All previews use fictional
people/data, separate from store installations.
