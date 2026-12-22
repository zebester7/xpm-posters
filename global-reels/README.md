# XPM Tutors - Global reels (USA, UK, Australia, Gulf)

20 animated reels (1080x1920, about 30-40 s, female voice, background music, no burnt-in captions), 5 per market.
Asked for by Zubair on 22 Dec 2026: more reels for Instagram AND Facebook to win clients in the USA, UK, Australia and the Gulf.
This replaces, for THIS folder only, the 13 Dec "Instagram is Pakistan only" rule. The Pakistan queue (../instagram-queue) is separate; do not touch it.

- `schedule.csv`: id, market, time_utc, time_local (market time), time_pkt, title, caption, media_url, media_url_alt. 2 a day, 23 Dec 2026 to 2 Jan 2027.
- `posted.csv`: log, `id,instagram|facebook,<UTC ISO>,ok <id>` or `error: <short message>`.
- `scripts.py`, `heroes.py`, `render.py`, `make_schedule.py`: scripts, drawings, renderer, captions. `python3 render.py US1` re-renders one reel.

## Runbook (scheduled task)
1. `git pull`. Due = `time_utc` at or before now with no `ok` line for that id + platform. Take the OLDEST due id only (one reel per run, both platforms). Missed runs are caught up, never skipped.
2. Instagram (account 17841480452221517), container flow, never Zapier "Publish Video": check the last posts, and if one starts with the row's title, log it ok. Otherwise POST /media (media_type=REELS, share_to_feed=true, video_url, caption), poll status_code every 30 s up to 10 min, publish once with /media_publish.
3. Facebook Page 937535929440088: Create Page Video (source=media_url, title, description=caption).
4. Log one line per platform. Stage ONLY global-reels/posted.csv by name, check `git diff --cached --diff-filter=D --name-only` is empty, commit, push.

## Why this format
YouTube data to 22 Dec 2026: "X is NOT Y" trap Short 269 views, "What is a good SAT score" 225; "SAT Math Tip: ..." titles 4-11; ad-style titles 2-5.
So: a claim that feels wrong on frame 1, a 3-second countdown, the tempting answer struck out, payoff late, offer only at the end.

API notes: in `output_hint` ask for ids "as a quoted string, not converted to a number" (they are too long for a JSON number). If a container ends in ERROR with media_url, make ONE new container with media_url_alt.
