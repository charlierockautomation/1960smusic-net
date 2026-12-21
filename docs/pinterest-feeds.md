# Pinterest auto-publish (pins + slow-release RSS feeds)

Plumbing only: never changes article text, "Updated" dates or `dateModified`.
Added 2026-12-20. Runs inside `gen/publish_prep.py`, so every new page gets its
pin and its next-day release in the same commit that puts it live.

## Parts

- **Claim tag** on `index.html` only: `<meta name="p:domain_verify" content="c1414cd16e5e65540efd40a8e54f0460"/>`.
  No Pinterest link, icon or `sameAs` anywhere on the site.
- **Pins**: `gen/build_pins.py` writes one 1000x1500 JPEG (300 KB max) per
  eligible page to `pins/<type>-<slug>.jpg`. Text-only cards, four colour
  variants picked by slug hash, DejaVu Serif, double gold border. Text comes
  only from the page H1, its meta description and (song/artist) Key Facts in
  `gen/key_facts_data.py`. Default builds missing pins only; `--force` redraws
  all (do this after changing the design, then eyeball 24+ pins).
- **Schedule**: `gen/pinterest_schedule.py` keeps `worker/pinterest-schedule.json`
  (url, feed, type, title, description, image, bytes, published, first_seen,
  release, new, kind). `worker/` is private, so the JSON only ships inside the
  Worker bundle (imported by `worker/index.js`).
- **Worker**: `worker/pinterest.js` serves `/feeds/pinterest-<name>.xml` from the
  schedule. Only items with release date today (UTC) or earlier; an item stays
  once released. Unknown name = 404. Never create a static file under `feeds/`.
  `/pins/*` headers (cache 1 day, noindex) are in `_headers`.
- **Gate**: `gen/check_pinterest.py` (run last in `publish_prep.py`).

## Eligible pages

Every `sitemap.xml` URL except: home, `/about/`, `/about/charlie/`, `/contact/`,
`/privacy-policy/`, `/terms-of-use/` and the listing pages `/blog/`,
`/blog/genres/`, `/blog/artists/`, `/blog/songs/`, `/blog/trending/`,
`/blog/on-this-day/`, `/tools/`, `/data/`. List lives in `EXCLUDED` in
`gen/pinterest_lib.py`.

## Feeds (each eligible URL in exactly one)

| Feed URL | Pages |
|---|---|
| `/feeds/pinterest-60s-songs.xml` | `/blog/songs/*`, `/best-60s-songs/` |
| `/feeds/pinterest-60s-artists.xml` | `/blog/artists/*` |
| `/feeds/pinterest-on-this-day.xml` | `/blog/on-this-day/*` |
| `/feeds/pinterest-60s-music.xml` | `/blog/genres/*`, `/1960s/` and year pages, `/blog/trending/*`, `/tools/*`, `/data/*` |

RSS 2.0. Item: title (H1, 100 max), description (meta description, 500 max),
link, guid (same URL), pubDate (release date), one `<enclosure>` (pin URL, byte
length, image/jpeg). No `<image>` or `media:content`. Feeds and pins stay out of
`sitemap.xml` and `llms.txt`.

## Release rules (order of priority)

1. **Day one** (first run, 2026-12-20): exactly one item per feed.
2. **New pages first**: any URL not yet in the schedule releases the day after
   it is first seen, however many there are (can exceed 3 that day).
3. **On This Day already live**: releases 14 days before its next calendar date.
   Pages inside 14 days of day one release one a day from day one in calendar
   order (so up to two OTD items on those days).
4. **Backlog**: every other page; fills what is left of 3 items a day, newest
   `datePublished` first (first commit date when the page has none), different
   feeds first, same feed only when the others are spent. Re-flowed on every run
   (new pages push it back); only dates after today ever move.
5. A release date that has passed is never changed.

## Routine

Nothing manual: write the page, run `python3 gen/publish_prep.py`, commit
`pins/`, `worker/pinterest-schedule.json`, `sitemap.xml`. If the gate fails, fix
the cause; never edit the schedule by hand. Tests: `python3
gen/test_pinterest_schedule.py` and `node --test worker/pinterest.test.mjs`.
Local check: `npx wrangler dev`, then `curl -sI localhost:8787/feeds/pinterest-60s-songs.xml`.
