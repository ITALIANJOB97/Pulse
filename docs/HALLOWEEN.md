# Halloween on TV — PULSE 0.3.0

From 20 October through 5 November inclusive, Europe/Zurich, four bats cross the
entire TV. Each flight follows a new random curved path entering/exiting different
edges. Four cobwebs are anchored flush to the screen corners; three spiders descend
from above at different times/depths.

## Controls

- Settings → Seasonal decorations enables/disables the layer.
- Settings → Celebratory animations: disabling leaves static decorations.
- Browser/OS reduced motion is respected, including changes during a session.
- Space pauses/resumes TV pages and movement; hidden tabs also pause animations.
- Archives have no decorations. [Other seasons and full calendar](DECORAZIONI_STAGIONALI.md).

The current Halloween period ends on 5 November; local offline expiry remains.
The feature does not replace store content, accounts, photos or settings.

## Historical 0.3.0 publishing procedure

Extract `PULSE-Blog-0.3.0.zip` and upload the contents of `Pulse` to
`https://www.luigipranzo.com/myfile/Pulse/`. Upload `pulse-0.3.0.zip` and `guide/`
first, signatures next, then `stable.json` and `update.json` last. Keep the inner
application ZIP compressed and never edit signed JSON.
[Current upload instructions](../PUBBLICAZIONE_BLOG.txt).

EN/DE/FR guides are included. GitHub-only devices require the signed v0.3.0
release; a source commit or Aruba upload alone cannot update that channel.

## Implementation

Routes are calculated once per flight and animated through Web Animations with
transform/opacity, without per-frame JS. Limits: four bats and three spiders.
Webs/threads do not intercept clicks. Paths use PULSE's scaled 1920×1080 canvas.
Browsers without Web Animations show static bats.
Tests: `node tests/seasonal.cjs`, `php tests/seasonal-motto.php`.
Actual Mint/Pi 3 smoothness requires physical testing.
