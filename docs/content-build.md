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
- [`docs/content-build-queued-2.md`](content-build-queued-2.md) — rows 166-251

When every row in the Queue table below is `live`, move those rows into
[`docs/content-build-archive.md`](content-build-archive.md) and pull the
next contiguous block up from `content-build-queued-2.md`, keeping every
file at or under 195 lines.

Reserved marquee bios with empty `notable_song_ids` (Country Joe and the
Fish, The 13th Floor Elevators, Love, Joan Baez, Burt Bacharach) are not
in the rotation; their pages land in a later phase per
`docs/architecture.md`.

## Queue

Live rows (1-138) are in [`docs/content-build-archive.md`](content-build-archive.md).

| # | Title | Slug | Type | Genre | Status | Focus Keyword | YouTube ID | Flag |
|---|-------|------|------|-------|--------|----------------|------------|------|
| 139 | Henry Mancini bio | /blog/artists/henry-mancini/ | artist-bio | jazz-easy-listening | not started | Henry Mancini | CYcSiHRPYKA |  |
| 140 | Moon River | /blog/songs/moon-river-henry-mancini/ | song-story | jazz-easy-listening | not started | Moon River by Henry Mancini | CYcSiHRPYKA |  |
| 141 | Days of Wine and Roses | /blog/songs/days-of-wine-and-roses-henry-mancini/ | song-story | jazz-easy-listening | not started | Days of Wine and Roses | bY55VayUW9I |  |
| 142 | The Grateful Dead bio | /blog/artists/the-grateful-dead/ | artist-bio | psychedelic-rock | not started | The Grateful Dead | AlWqitKLnfs |  |
| 143 | Dark Star | /blog/songs/dark-star-grateful-dead/ | song-story | psychedelic-rock | not started | Dark Star by The Grateful Dead | AlWqitKLnfs |  |
| 144 | The Kingsmen bio | /blog/artists/the-kingsmen/ | artist-bio | garage-surf-rock | not started | The Kingsmen | CfRZNNyQoF0 | yt |
| 145 | Louie Louie | /blog/songs/louie-louie-kingsmen/ | song-story | garage-surf-rock | not started | Louie Louie by The Kingsmen | CfRZNNyQoF0 | yt |
| 146 | The Mamas & The Papas bio | /blog/artists/the-mamas-and-the-papas/ | artist-bio | folk-rock | not started | The Mamas & The Papas | N-aK6JnyFmk | yt |
| 147 | California Dreamin' | /blog/songs/california-dreamin-mamas-and-the-papas/ | song-story | folk-rock | not started | California Dreamin' by The Mamas & The Papas | N-aK6JnyFmk | yt |
| 148 | Monday, Monday | /blog/songs/monday-monday-mamas-and-the-papas/ | song-story | folk-rock | not started | Monday, Monday by The Mamas & The Papas | h81Ojd3d2rY | yt |
| 149 | Stevie Wonder bio | /blog/artists/stevie-wonder/ | artist-bio | motown-soul | not started | Stevie Wonder | l3qi3E40aWE |  |
| 150 | For Once in My Life | /blog/songs/for-once-in-my-life-stevie-wonder/ | song-story | motown-soul | not started | For Once in My Life | l3qi3E40aWE |  |
| 151 | Uptight (Everything's Alright) | /blog/songs/uptight-everythings-alright-stevie-wonder/ | song-story | motown-soul | not started | Uptight by Stevie Wonder | kZf3Byq8oLA | yt |
| 152 | Fingertips, Pt. 2 | /blog/songs/fingertips-pt-2-stevie-wonder/ | song-story | motown-soul | not started | Fingertips, Pt. 2 | 2cSjOxqldFs |  |
| 153 | Glen Campbell bio | /blog/artists/glen-campbell/ | artist-bio | country-60s | not started | Glen Campbell | mfMnNqn-hKg |  |
| 154 | Gentle on My Mind | /blog/songs/gentle-on-my-mind-glen-campbell/ | song-story | country-60s | not started | Gentle on My Mind | mfMnNqn-hKg |  |
| 155 | Wichita Lineman | /blog/songs/wichita-lineman-glen-campbell/ | song-story | country-60s | not started | Wichita Lineman by Glen Campbell | Q8P_xTBpAcY |  |
| 156 | By the Time I Get to Phoenix | /blog/songs/by-the-time-i-get-to-phoenix-glen-campbell/ | song-story | country-60s | not started | By the Time I Get to Phoenix | aMb681nTLIo |  |
| 157 | The Shirelles bio | /blog/artists/the-shirelles/ | artist-bio | pop-brill-building | not started | The Shirelles | Y2e8B2CmicQ | yt |
| 158 | Will You Love Me Tomorrow | /blog/songs/will-you-love-me-tomorrow-shirelles/ | song-story | pop-brill-building | not started | Will You Love Me Tomorrow | Y2e8B2CmicQ | yt |
| 159 | Tony Bennett bio | /blog/artists/tony-bennett/ | artist-bio | jazz-easy-listening | not started | Tony Bennett | mP2ZaQ7Wq24 |  |
| 160 | The Shadow of Your Smile | /blog/songs/the-shadow-of-your-smile-tony-bennett/ | song-story | jazz-easy-listening | not started | The Shadow of Your Smile | mP2ZaQ7Wq24 |  |
| 161 | I Left My Heart in San Francisco | /blog/songs/i-left-my-heart-in-san-francisco-tony-bennett/ | song-story | jazz-easy-listening | not started | I Left My Heart in San Francisco | r6DUwMnDxEs |  |
| 162 | Lucy in the Sky with Diamonds | /blog/songs/lucy-in-the-sky-with-diamonds-beatles/ | song-story | psychedelic-rock | not started | Lucy in the Sky with Diamonds | naoknj1ebqI |  |
| 163 | Strawberry Fields Forever | /blog/songs/strawberry-fields-forever-beatles/ | song-story | psychedelic-rock | not started | Strawberry Fields Forever | HtUH9z_Oey8 |  |
| 164 | The Standells bio | /blog/artists/the-standells/ | artist-bio | garage-surf-rock | not started | The Standells | 5apEctKwiD8 | yt |
| 165 | Dirty Water | /blog/songs/dirty-water-standells/ | song-story | garage-surf-rock | not started | Dirty Water by The Standells | 5apEctKwiD8 | yt |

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
