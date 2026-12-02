# Custom countdowns · PULSE 0.3.2

Use the administrator **Countdowns** menu or overview card to create and manage
events with your own image.

## Create an event

1. Open **Countdowns → New countdown**.
2. Enter a title (up to 100 characters) and optional caption (up to 280).
3. Choose a future date and optional time, always in **Europe/Zurich**.
4. Upload JPEG/PNG/WebP, at most 8 MB and 12 megapixels. Landscape 16:9 is recommended.
5. Select **Show on TV** and save.

Without a time, expiry is 00:00 at the start of the selected day. Enter 19:00
explicitly for an evening event. Future dates through 2099 are supported;
nonexistent/past dates and DST-skipped times are rejected.

Up to 20 events can be retained, including expired ones. Title/caption are shared
across languages; date/time units follow the TV language. Text is not automatically translated.

## Edit and choose visibility

Each card offers **Edit**, **Show/Hide on TV** and **Delete**. Leave the file field
empty to retain the image, or select a new file to replace it. Active events can
also be toggled independently in **Settings → Temporary countdowns**. Connected
TVs normally receive changes within 30 seconds without restarting.

A Settings page opened before a new countdown was created does not accidentally
change that event's visibility. At least one ordinary dashboard page must stay
enabled. Validation errors retain title, caption, date, time and visibility;
the browser requires selecting the file again.

## Expiry and deletion

At expiry, the TV page, navigation button and visibility controls disappear,
including while rotation is paused or temporarily offline. Administration keeps
an **Expired** card with Edit/Delete. To reuse it, set a future date, select Show
on TV and save. The creation menu remains available.

Delete requires confirmation and removes the event from the list/TV. Previous
images remain in storage/backups like other historical PULSE media. Restoring a
deleted event requires an earlier backup; there is no countdown recycle bin.

## TV appearance

Blue theme, full-screen image, title/caption on the left and counter on the right.
The background fills the screen and may crop at its edges. Uploads are normalized
up to 1920 × 1080 with aspect ratio preserved. Titles adapt to available space;
day counts support five digits. Disabling effects does not stop timekeeping.
Seasonal decorations and historical TV archives do not show countdown effects/pages.

Built-in GTA VI/Doomsday themes, backgrounds and dates remain independent.
[Built-in countdown guide](COUNTDOWN_TEMPORANEI.md).

## Data, backups and updating

No SQLite schema change. Records use `countdowns/all`; preferences use the
`countdowns` settings key; images use existing `media` storage. Administrator
uploads are never added to the public repository/package.

Creation, editing, visibility and deletion are transactional. A failed upload/save
restores old data and removes only its newly generated file; old images are not
overwritten. Full backups contain records, preferences and images. The 0.3.2
restore test used separate storage and checked existing users/team too.
[Verification and limits](VERIFICHE_0.3.2.md).

Use **Updates → Check for updates → Download and install now**, or the night window.
The existing service backs up before installation. Do not repeat initial setup.
[Mint update guide](../AGGIORNAMENTO_LINUX_MINT.txt) ·
[Aruba files](../PUBBLICAZIONE_BLOG.txt) ·
[0.3.2 release](https://github.com/ITALIANJOB97/Pulse/releases/tag/v0.3.2).
