# Built-in temporary countdowns · PULSE 0.3.1

Since 0.3.2, administrators can also [create custom countdowns](COUNTDOWN_PERSONALIZZATI.md).
This page records the two themed events included in the application. They do not
change content, awards or other pages' calendars.

## Configured dates and original sources

| Event | Last visible day | Automatic expiry |
|---|---|---|
| GTA VI | 18 November 2026 | 19 November 2026, 00:00 Europe/Zurich |
| Avengers: Doomsday | 15 December 2026 | 16 December 2026, 00:00 Europe/Zurich |

Sources consulted on 13 November 2026 for this release:

- [Rockstar Games · GTA VI](https://www.rockstargames.com/VI): 19 November 2026.
- [ProCinema Swiss release schedule](https://www.procinema.ch/db_data/cfg/content/ProCinema_Startliste.pdf),
  10 November edition, page 3: 16 December for all three Swiss language regions.
  The source may replace this PDF.
- [Disney · Avengers: Doomsday](https://movies.disney.com/avengers-doomsday): the
  listed US date, 18 December, is not the date configured for Dietikon.

These are the application's fixed 2026 dates, not a live release-date feed.
The counter ends at the start of the release day, not a screening time. Official
postponements require a PULSE update; events do not recur annually.

## Administrator controls

In **Settings → Temporary countdowns**, choose pages and save. Both start enabled
while their dates are in the future. Hide/re-enable each independently before expiry.
They join normal TV rotation and use its page duration. Connected TVs normally
refresh within 30 seconds. Keep at least one ordinary page enabled for after expiry.

At expiry, the page, TV navigation button and toggle disappear. Once both have
expired, their Settings section disappears. This also works on an already-open
page; no restart/manual removal is needed. Suspended tabs check when visible again.

## Artwork and behavior

- GTA VI: 23 images, pink/purple palette and four counter groups.
- Doomsday: six images, dark green palette and metallic title.
- All 29 images came from the project owner's ZIP. [Asset inventory](COUNTDOWN_ASSETS.json)
  records original files, dimensions and SHA-256. No license beyond the rights
  holders' terms is presumed.
- JPEG copies up to 1920 × 1080 preserve aspect ratio and remove metadata.
  The NAS original is untouched. Full-screen backgrounds can crop, especially ultrawide images.
- Random full cycles before reuse, avoiding immediate repeats where possible.
  No image/video service requests during playback; one active background, no video.
- EN/DE/FR date/unit labels. Reduced motion or disabled effects remove entrance
  animation without stopping the counter.
- Seasonal decorations hide on countdown pages. Space pauses rotation, not time.
- Initial time comes from the server; local expiry continues offline. The system
  clock must be correct. Historical archives never show countdowns.

## Updating and data

0.3.1 preserves SQLite schema and updater service. Preferences use existing
settings; accounts, employees, uploads, content and backups are not deleted.
Expiry removes UI, not bundled assets.

With v4 use **Updates → Check for updates → Download and install now**, or wait
for the night window. A verified backup precedes installation. Do not repeat
first-time setup. [Mint commands and recovery](../AGGIORNAMENTO_LINUX_MINT.txt).

[GitHub v0.3.1](https://github.com/ITALIANJOB97/Pulse/releases/tag/v0.3.1).
For Aruba, extract `PULSE-Blog-0.3.1.zip` and upload the contents of `Pulse`, keeping
the inner `pulse-0.3.1.zip` compressed. [Upload guide](../PUBBLICAZIONE_BLOG.txt).
