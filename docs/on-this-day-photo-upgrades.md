# On This Day Photo Upgrades

Companion to `docs/on-this-day-build.md` (standing rule there). Pages whose
share image is still the generated date card (`og-card.png`, made by
`gen/build_share_cards.py`), oldest date first. Each On This Day session
upgrades the top `pending` row to a real photo, then deletes the row in the
same push it goes live. A date with no confirmable photo is marked
`card stays: <one-line reason>` and is skipped on later sessions.

Photo order: (a) a self-hosted image already on the page (or already
self-hosted elsewhere on the site with a confirmed free licence), then
(b) a freely licensed photo, Wikimedia Commons first, downloaded into the
page's `img/` folder. Never hotlink. **Videos before photos (Charlie,
2026-11-11): never remove or replace a card's video for a photo.** Show the
photo on a card only if that card has no findable video; otherwise the photo
is the share image only. Point `og:image` and the Article JSON-LD image at
it, set the JSON `image` field only on a card that shows it, delete
`og-card.png`. Pages upgraded before this rule stay as they are. Plumbing only: no
Updated/dateModified bump. `check_article.py` enforces the image rule.

Upgraded so far: September 5 (2026-11-10, The Animals 1964, public domain);
September 6 (2026-11-10, Jimi Hendrix Experience 1968 Reprise photo, public domain,
reused from the Hendrix bio);
September 7 (2026-11-11, Aretha Franklin 1967 Atlantic trade-ad photo, CC0, reused from
`/1960s/1967/`);
September 10 (2026-11-11, The Beatles 1963 Dezo Hoffmann/Capitol publicity photo, public
domain in the US, reused from October 3);
September 13 (2026-11-11, John Lennon and Yoko Ono 1969 bed-in photo, CC0, reused from
December 15; share image only, every card keeps its video).
September 14 (2026-11-12, Jimi Hendrix Experience 1968 Reprise photo, public
domain, reused from September 6; share image only, every card keeps its video).
September 15 (2026-11-12, The Doors 1968 Joel Brodsky publicity photo, public domain,
reused from the Doors bio; share image only, every card keeps its video).
September 16 (2026-11-13, The Beatles 1963 Dezo Hoffmann/Capitol publicity photo, public
domain in the US, reused from September 10; share image only, every card keeps its video).
September 20 (2026-11-13, John Lennon and Yoko Ono 1969 bed-in photo, CC0, reused from
September 13; share image only, every card keeps its video).
September 21 (2026-11-14, The Beatles 1964 UPI New York photo, public domain (Library of
Congress), reused from September 2; share image only, every card keeps its video).
September 22 (2026-11-16, Bob Dylan 1963 March on Washington photo by Rowland Scherman, public
domain (U.S. National Archives), reused from the Dylan bio; share image only, every card keeps its video).
September 23 (2026-11-16, The Rolling Stones at Schiphol Airport 1966, CC0, reused from
September 30; share image only, every card keeps its video).
September 24 (2026-11-19, Jimi Hendrix Experience 1968 Reprise photo, public domain,
reused from September 14; share image only, every card keeps its video).
September 25 (2026-11-27, The Beatles 1964 UPI New York photo, public domain (Library of
Congress), reused from September 21; share image only, every card keeps its video).
September 26 (2026-11-27, Bob Dylan 1963 March on Washington photo by Rowland Scherman, public
domain (U.S. National Archives), reused from September 22; share image only, every card keeps its video).
September 27 (2026-11-29, The Beach Boys 1965 Capitol Records trade photo, public domain, reused
from the Beach Boys bio; share image only, every card keeps its video).
October 4 (2026-11-29, The Beatles 1963 Dezo Hoffmann/Capitol publicity photo, public domain in
the US, reused from September 16; share image only, every card keeps its video).
October 5 (2026-11-30, The Beatles 1963 Dezo Hoffmann/Capitol publicity photo, public domain in
the US, reused from October 4; share image only, every card keeps its video).
October 6 (2026-12-01, The Beatles 1963 Dezo Hoffmann/Capitol publicity photo, public domain in
the US, reused from October 5; share image only, every card keeps its video).
October 7 (2026-12-01, The Beatles 1963 Dezo Hoffmann/Capitol publicity photo, public domain in
the US, reused from October 6; share image only, every card keeps its video).
October 8 (2026-12-02, The Beatles 1963 Dezo Hoffmann/Capitol publicity photo, public domain in
the US, reused from October 7; share image only, every card keeps its video).
October 9 (2026-12-13, The Beatles 1963 Dezo Hoffmann/Capitol publicity photo, public domain in
the US, reused from October 8; share image only, every card keeps its video).
October 10 (2026-12-13, The Beatles 1963 Dezo Hoffmann/Capitol publicity photo, public domain in
the US, reused from October 9; share image only, every card keeps its video).
October 11 (2026-12-14, The Beatles 1963 Dezo Hoffmann/Capitol publicity photo, public domain in
the US, reused from October 10; share image only, every card keeps its video).
October 12 (2026-12-18, The Beatles 1963 Dezo Hoffmann/Capitol publicity photo, public domain in
the US, reused from October 11; share image only, every card keeps its video).
October 13 (2026-12-18, The Beatles 1963 Dezo Hoffmann/Capitol publicity photo, public domain in
the US, reused from October 12; share image only, every card keeps its video).
October 14 (2026-12-20, The Beatles 1963 Dezo Hoffmann/Capitol publicity photo, public domain in
the US, reused from October 13; share image only, every card keeps its video).
October 15 (2026-12-20, The Beatles 1963 Dezo Hoffmann/Capitol publicity photo, public domain in
the US, reused from October 14; share image only, every card keeps its video).
October 16 (2026-12-21, The Beatles 1963 Dezo Hoffmann/Capitol publicity photo, public domain in
the US, reused from October 15; share image only, every card keeps its video).
October 17 (2026-12-22, The Beatles 1963 Dezo Hoffmann/Capitol publicity photo, public domain in
the US, reused from October 16; share image only, every card keeps its video).
October 18 (2026-12-22, The Beatles 1963 Dezo Hoffmann/Capitol publicity photo, public domain in
the US, reused from October 17; share image only, every card keeps its video).
October 19 (2026-12-24, The Beatles 1963 Dezo Hoffmann/Capitol publicity photo, public domain in
the US, reused from October 18; share image only, every card keeps its video).
October 20 (2026-12-24, The Beatles 1963 Dezo Hoffmann/Capitol publicity photo, public domain in
the US, reused from October 19; share image only, every card keeps its video).
October 21 (2026-12-27, The Beatles 1963 Dezo Hoffmann/Capitol publicity photo, public domain in
the US, reused from October 20; share image only, every card keeps its video).
October 22 (2026-12-27, The Beatles 1963 Dezo Hoffmann/Capitol publicity photo, public domain in
the US, reused from October 21; share image only, every card keeps its video).
October 23 (2026-12-30, The Beatles 1963 Dezo Hoffmann/Capitol publicity photo, public domain in
the US, reused from October 22; share image only, every card keeps its video).
October 24 (2026-12-30, The Beatles 1963 Dezo Hoffmann/Capitol publicity photo, public domain in
the US, reused from October 23; share image only, every card keeps its video).
October 25 (2026-12-31, The Beatles 1963 Dezo Hoffmann/Capitol publicity photo, public domain in
the US, reused from October 24; share image only, every card keeps its video).
October 26 (2027-01-01, The Beatles 1963 Dezo Hoffmann/Capitol publicity photo, public domain in
the US, reused from October 25; share image only, every card keeps its video).
October 27 (2027-01-01, The Beatles 1963 Dezo Hoffmann/Capitol publicity photo, public domain in
the US, reused from October 26; share image only, every card keeps its video).

| # | Page | Status |
|---|------|--------|
| 58 | /blog/on-this-day/october-28/ | pending |
| 59 | /blog/on-this-day/october-29/ | pending |
| 60 | /blog/on-this-day/october-30/ | pending |
| 61 | /blog/on-this-day/october-31/ | pending |
| 62 | /blog/on-this-day/november-1/ | pending |
| 63 | /blog/on-this-day/november-2/ | pending |
| 64 | /blog/on-this-day/november-3/ | pending |
| 65 | /blog/on-this-day/november-4/ | pending |
| 66 | /blog/on-this-day/november-5/ | pending |
| 67 | /blog/on-this-day/november-6/ | pending |
| 68 | /blog/on-this-day/november-7/ | pending |
| 69 | /blog/on-this-day/november-8/ | pending |
| 70 | /blog/on-this-day/november-9/ | pending |
| 71 | /blog/on-this-day/november-10/ | pending |
| 72 | /blog/on-this-day/november-11/ | pending |
| 73 | /blog/on-this-day/november-12/ | pending |
| 74 | /blog/on-this-day/november-13/ | pending |
| 75 | /blog/on-this-day/november-14/ | pending |
| 76 | /blog/on-this-day/november-15/ | pending |
| 77 | /blog/on-this-day/november-16/ | pending |
| 78 | /blog/on-this-day/november-17/ | pending |
| 79 | /blog/on-this-day/november-18/ | pending |
| 80 | /blog/on-this-day/november-19/ | pending |
| 81 | /blog/on-this-day/november-20/ | pending |
| 82 | /blog/on-this-day/november-21/ | pending |
| 83 | /blog/on-this-day/november-22/ | pending |
| 84 | /blog/on-this-day/november-23/ | pending |
| 85 | /blog/on-this-day/november-24/ | pending |
| 86 | /blog/on-this-day/november-25/ | pending |
| 87 | /blog/on-this-day/november-26/ | pending |
| 88 | /blog/on-this-day/november-27/ | pending |
| 89 | /blog/on-this-day/november-28/ | pending |
| 90 | /blog/on-this-day/november-29/ | pending |
| 91 | /blog/on-this-day/november-30/ | pending |
| 92 | /blog/on-this-day/december-1/ | pending |
| 93 | /blog/on-this-day/december-2/ | pending |
| 94 | /blog/on-this-day/december-3/ | pending |
| 95 | /blog/on-this-day/december-4/ | pending |
| 96 | /blog/on-this-day/december-5/ | pending |
| 97 | /blog/on-this-day/december-6/ | pending |
| 98 | /blog/on-this-day/december-7/ | pending |
| 99 | /blog/on-this-day/december-8/ | pending |
| 100 | /blog/on-this-day/december-9/ | pending |
| 101 | /blog/on-this-day/december-10/ | pending |
| 102 | /blog/on-this-day/december-11/ | pending |
| 103 | /blog/on-this-day/december-12/ | pending |
| 104 | /blog/on-this-day/december-13/ | pending |
| 105 | /blog/on-this-day/december-14/ | pending |
