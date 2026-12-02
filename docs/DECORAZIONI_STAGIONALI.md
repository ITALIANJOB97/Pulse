# Seasonal decorations

All periods use Europe/Zurich and include their last day.

| Season | Automatic period | Decorations |
|---|---|---|
| Halloween | 20 October–5 November | Four random full-screen bats, corner webs and three descending spiders |
| Christmas | 1 December–6 January | Lit garland, gold bells, stars/baubles, candy canes, articulated nutcrackers, reindeer, trees/presents and Santa's reindeer-drawn sleigh |
| Easter | Palm Sunday–Easter Monday | Rabbits, eggs, flowers, petals and butterflies on random paths |
| Carnival | Schmutziger Donnerstag–Güdisdienstag | Flying masks, side ribbons and confetti |

## Swiss and local calendar

Switzerland has no single Carnival period. PULSE defaults to the Swiss cycle
from 52 to 47 days before Gregorian Easter (4–9 February in 2027).
Original reference: [Lucerne Tourism](https://www.luzern.com/de/highlights/fasnacht-in-luzern).

For a local Dietikon event, enter a start/end in Settings → Carnival. The override
applies **only to that year**. Both dates must be present, valid, ordered, in the
same year and at most 60 days apart. Clear both to restore automatic calculation.
No external calendar is downloaded to the device.

## Controls and performance

Seasonal decorations toggles the entire layer. Disabled celebratory animations
or reduced motion retain static scenes. Space and hidden tabs pause movement.
Decorations do not intercept controls and never appear in archives.

Web Animations uses transform/opacity without a per-frame JavaScript loop.
Seasonal limits: four flying elements, 24 confetti pieces, 32 snow particles or
10 petals. Christmas adds 32 lights and 12 side stars, with varying snow size,
speed, opacity and drift. Counts stay bounded across polling. Five reusable local
transparent PNGs accompany SVG/CSS; no video or external downloads. Server-based
expiry continues offline. Actual Mint/Pi performance still requires device testing.

The frame leaves controls and most reading space clear. Light snow crosses the
screen; the sleigh follows a varying lower-edge curve and faces its travel
direction. Santa waves continuously; canes sway/lift. These are layered
illustrations with a three-dimensional appearance, not 3D models. Countdown pages
hide the whole decoration layer. The automatic season dates remain unchanged.

## Random Christmas visitors

Reindeer and nutcrackers enter, move and completely leave instead of staying at
the sides. Each visit chooses direction, path and behavior. Reindeer hop along
the lower edge or peek from a random side height with head tilt. Nutcrackers march
with alternating legs or peek and retreat. Each character, including the sleigh,
has an invisible interval of 5–15 seconds between visits.

At most three routes run: sleigh, reindeer and nutcracker. Waiting is part of
Web Animations and pauses with the dashboard. Completed animations are released
before the next cycle. With reduced motion/effects off, reindeer and nutcrackers
remain in static edge positions.

## Release 0.3.3 — 20 November 2026

The visually approved scene was included in 0.3.3. The personalized Luigi character
is separate, unfinished work. Offline preview:
`dist/PULSE-Natale-Anteprima-v3/Anteprima-Natale.html`. Revision v3 adds random
visits and larger movements than v2.

Checks: JS syntax; `tests/seasonal.cjs` with 100 sleigh routes and 240 visits in
both directions, behaviors, invisible waits, paused waits and cleanup; 44 PHP
season/motto checks; Full HD browser preview with demo data. The ZIP builder
includes only five approved Christmas PNGs and preserves their binary bytes.
Installable package: `pulse-0.3.3.zip`; the preview is a separate demonstration.
[Release verification](VERIFICHE_0.3.3.md). No store database/data changes.

Browser checks covered pause/resume for sleigh, glove, legs, head, tree lights
and canes; effects-off mode; standalone preview with embedded images. No console
errors. Store-device performance was not measured.

Artwork was created with the integrated image generator and stored in
`public/assets/christmas/`. [Prompts/provenance](DECORAZIONI_NATALE_ASSETS.json).
Original generated images were retained; no personal or employee photographs
were used. Tests: `php tests/seasonal-motto.php`, `php tests/hall-awards.php`,
`node tests/seasonal.cjs`.
