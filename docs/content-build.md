# Content Build Queue

Single source of truth for what gets written next on 1960smusic.net. Read
this file at the start of every content session before touching anything
else.

## How this works

Work the first `not started` row only; never start a row while an earlier
one is `in progress` or `drafted`. Build, gate, push and post-push steps are
CLAUDE.md "Content Pipeline" steps 1-6 (shell: `docs/article-template.html`;
facts from `data/*.json` first, web search only for verified gaps). After
going live: status here → `live`, then `link-map.md`, then the next row.

Status values: `not started` · `in progress` (page being written) ·
`drafted` (written, not yet passing check_article.py or not yet reviewed
locally) · `live` (pushed to main and confirmed responding 200).

`_yt_flagged` = the YouTube ID came back flagged in `gen/yt_cache.json`
(non-obviously-official source or unconfirmed embeddability). Spot-check
before embedding; swap for a verified ID if the flagged one doesn't hold up.

## Rotation and pagination

Rows 36+ round-robin across the 8 genres in `data/genres.json`:
british-invasion → psychedelic-rock → garage-surf-rock → folk-rock →
motown-soul → country-60s → pop-brill-building → jazz-easy-listening, one
full artist cluster (bio row first, then its song-story rows) per genre per
pass; a genre drops out once its clusters are spent. Never stack many rows of
one genre. Why: spreads internal-link equity (each story links its bio and
hub, each bio its hub) evenly for SEO and AI citations.

Do not reorder rows already in the queue; new rows append in rotation order
only (rotation applies to future rows, not ones already locked in). Row 62
("I Walk the Line", 1956) was dropped by Charlie 2026-09-29; the number is
retired, not reused.

Each session loads only the rows in this file. The rest of the rotation
lives, in order, in:

- [`docs/content-build-queued.md`](content-build-queued.md) — empty (rows 139-165 pulled up 2026-12-07)
- [`docs/content-build-queued-2.md`](content-build-queued-2.md) — rows 193-251

When every row in the Queue table below is `live`, move those rows into
[`docs/content-build-archive.md`](content-build-archive.md) and pull the
next contiguous block up from `content-build-queued-2.md`, keeping every
file at or under 195 lines.

Reserved marquee bios with empty `notable_song_ids` (Country Joe and the
Fish, The 13th Floor Elevators, Love, Joan Baez, Burt Bacharach) are not
in the rotation; their pages land in a later phase per
`docs/architecture.md`.

## Queue

Live rows (1-165) are in [`docs/content-build-archive.md`](content-build-archive.md).

| # | Title | Slug | Type | Genre | Status | Focus Keyword | YouTube ID | Flag |
|---|-------|------|------|-------|--------|----------------|------------|------|
| 166 | Donovan bio | /blog/artists/donovan/ | artist-bio | folk-rock | live | Donovan | YsX2FhBf9nY (queue id GU35oCHGhJ0 returned LOGIN_REQUIRED) |  |
| 167 | Catch the Wind | /blog/songs/catch-the-wind-donovan/ | song-story | folk-rock | live | Catch the Wind | Iuc9_46wf7I (Donovan - Topic; queue id J8hjEYTpwE8 was a fan upload) |  |
| 168 | Universal Soldier | /blog/songs/universal-soldier-donovan/ | song-story | folk-rock | live | Universal Soldier by Donovan | PP6juBpX9CI (Donovan - Topic; queue id jBF3K1J9wHI was a fan upload) |  |
| 169 | Smokey Robinson & The Miracles bio | /blog/artists/smokey-robinson-and-the-miracles/ | artist-bio | motown-soul | live | Smokey Robinson & The Miracles | H33pBjhZpq0 (Smokey Robinson - Topic; queue id rNS6D4hSQdA was a fan upload) |  |
| 170 | The Tracks of My Tears | /blog/songs/the-tracks-of-my-tears-smokey-robinson-and-the-miracles/ | song-story | motown-soul | live | The Tracks of My Tears | H33pBjhZpq0 (Smokey Robinson - Topic; queue id rNS6D4hSQdA was a fan upload) |  |
| 171 | I Second That Emotion | /blog/songs/i-second-that-emotion-smokey-robinson-and-the-miracles/ | song-story | motown-soul | live | I Second That Emotion | zp32JdgG6hg |  |
| 172 | Tammy Wynette bio | /blog/artists/tammy-wynette/ | artist-bio | country-60s | live | Tammy Wynette | AM-b8P1yj9w (queue id kept; table ids are Tammy Wynette VEVO/Topic; queue id zsaQoSBJ7PQ was a fan upload) |  |
| 173 | Stand by Your Man | /blog/songs/stand-by-your-man-tammy-wynette/ | song-story | country-60s | live | Stand by Your Man | AM-b8P1yj9w |  |
| 174 | Apartment No. 9 | /blog/songs/apartment-no-9-tammy-wynette/ | song-story | country-60s | live | Apartment No. 9 | PPwd-lC2CAg (Tammy Wynette - Topic; queue id zsaQoSBJ7PQ was a fan upload) |  |
| 175 | The Shangri-Las bio | /blog/artists/the-shangri-las/ | artist-bio | pop-brill-building | live | The Shangri-Las | 3-_GAhiKtMw (Topic; queue id Q8UKf65NOzM was a fan upload, LOGIN_REQUIRED) |  |
| 176 | Leader of the Pack | /blog/songs/leader-of-the-pack-shangri-las/ | song-story | pop-brill-building | live | Leader of the Pack | 3-_GAhiKtMw (Topic; queue id Q8UKf65NOzM was a fan upload, LOGIN_REQUIRED) |  |
| 177 | Astrud Gilberto bio | /blog/artists/astrud-gilberto/ | artist-bio | jazz-easy-listening | not started | Astrud Gilberto | sVdaFQhS86E | yt |
| 178 | The Girl from Ipanema | /blog/songs/the-girl-from-ipanema-astrud-gilberto/ | song-story | jazz-easy-listening | not started | The Girl from Ipanema | sVdaFQhS86E | yt |
| 179 | Eight Miles High | /blog/songs/eight-miles-high-byrds/ | song-story | psychedelic-rock | not started | Eight Miles High | NxyOhFBoxSY |  |
| 180 | The Seeds bio | /blog/artists/the-seeds/ | artist-bio | garage-surf-rock | not started | The Seeds | pNZwCNSSWlI | yt |
| 181 | Pushin' Too Hard | /blog/songs/pushin-too-hard-seeds/ | song-story | garage-surf-rock | not started | Pushin' Too Hard | pNZwCNSSWlI | yt |
| 182 | Leonard Cohen bio | /blog/artists/leonard-cohen/ | artist-bio | folk-rock | not started | Leonard Cohen | svitEEpI07E |  |
| 183 | Suzanne | /blog/songs/suzanne-leonard-cohen/ | song-story | folk-rock | not started | Suzanne by Leonard Cohen | svitEEpI07E |  |
| 184 | Hey, That's No Way to Say Goodbye | /blog/songs/hey-thats-no-way-to-say-goodbye-leonard-cohen/ | song-story | folk-rock | not started | Hey, That's No Way to Say Goodbye | b-bJPmasXKs |  |
| 185 | Martha and the Vandellas bio | /blog/artists/martha-and-the-vandellas/ | artist-bio | motown-soul | not started | Martha and the Vandellas | GuCBXTfoVq8 | yt |
| 186 | Dancing in the Street | /blog/songs/dancing-in-the-street-martha-and-the-vandellas/ | song-story | motown-soul | not started | Dancing in the Street | GuCBXTfoVq8 | yt |
| 187 | Heat Wave | /blog/songs/heat-wave-martha-and-the-vandellas/ | song-story | motown-soul | not started | Heat Wave by Martha and the Vandellas | 5k0GDQrK2jo | yt |
| 188 | Roger Miller bio | /blog/artists/roger-miller/ | artist-bio | country-60s | not started | Roger Miller | L4kvi5IG_KE | yt |
| 189 | King of the Road | /blog/songs/king-of-the-road-roger-miller/ | song-story | country-60s | not started | King of the Road | L4kvi5IG_KE | yt |
| 190 | Dang Me | /blog/songs/dang-me-roger-miller/ | song-story | country-60s | not started | Dang Me by Roger Miller | Lg7DcCI39GY | yt |
| 191 | The Turtles bio | /blog/artists/the-turtles/ | artist-bio | pop-brill-building | not started | The Turtles | sq3awlDqAVo | yt |
| 192 | Happy Together | /blog/songs/happy-together-turtles/ | song-story | pop-brill-building | not started | Happy Together by The Turtles | sq3awlDqAVo | yt |

Artist-bio YouTube IDs are the artist's first `notable_song_ids` entry in
`data/artists.json` (same convention used for The Beatles bio, which
embeds "She Loves You"). Song-story YouTube IDs come straight from the
matching record in `data/songs.json`.

## Trending branch check

A Monday Trending routine run must push a `trending/YYYY-MM-DD` branch every
week (peg ladder in `docs/trending-posts.md`, TIKTOK-EXEMPT when no TikTok).
No branch = something broke (before 2026-12-07 it was the stale default
branch lacking `docs/`, plus blocked domains). Only if rungs (a)-(e) all fail
to verify is "no peg" valid, and then it needs a dated row in
`docs/trending-log.md` with the reason. Read that log each Monday.

## Weekly refresh log

One refresh a week (Phase 3). Completed entries and the table format live in
`docs/content-build-archive.md` ("Weekly refresh log"); add new rows there.

## Future keywords (not queued, do not add to the rotation above)

Charlie-supplied keywords for articles that don't have a queue row yet.
These sit here until Charlie says to add them to the numbered rotation.
Adding a keyword here never changes queue order on its own.

| Keyword | Suggested article | Note |
|---|---|---|
| Sympathy for the Devil | Rolling Stones song story (not yet queued; queue currently has "(I Can't Get No) Satisfaction" as row 7) | 40,500 volume, low competition |
| 60s rock bands | Hub or list article | |
| British rock bands 1960s | Hub or list article | |
| 1960s music artists | Artist category hub | |
| Merseybeat | Sub-genre article | |
| Mod music 1960s | Sub-genre article | |
| British blues rock 1960s | Sub-genre article | |
| Lola by The Kinks | Kinks song story (not yet queued) | 27,100 volume, low competition |
| The Kinks Are the Village Green Preservation Society | Kinks album feature (not yet queued; no album-review type in the pipeline yet) | ~1,000-1,300 volume across variants, low competition |
| The Kinks Don't Forget to Dance | Kinks song story (not yet queued) | 480 volume, low competition |
| Kinda Kinks | Kinks album feature (not yet queued; no album-review type in the pipeline yet) | 480 volume, low competition |
| The Kinks Greatest Hits | Kinks compilation feature (not yet queued) | 2,900 volume, low competition |
