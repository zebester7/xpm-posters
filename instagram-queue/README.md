# XPM Tutors - Instagram queue (Pakistan O/A Level reels)

## RULE FROM 29 DEC 2026 (Zubair approved): ONE reel a day only
Instagram now gets ONE reel a day, at the 23:13 PKT run only. At the 19:13 PKT run, skip Part B (Instagram) entirely and post nothing to Instagram; write no line to posted.csv. Facebook (Part A) is unchanged.
Reason: the account had 315 posts and 13 followers; posting about 6 a day to 7 different audiences stopped Instagram from finding an audience. Instagram is now only for Pakistan O/A Level content.
If `../reels-v3/queue.csv` exists, post its first row that has no `ok` line in `../reels-v3/posted.csv` INSTEAD of this queue (same container flow, log to ../reels-v3/posted.csv).


Set up 22 Dec 2026. Instagram gets 2 reels a day (19:13 and 23:13 PKT) for Pakistan O Level / A Level students, separate from the Facebook queue.
Used by the scheduled task "XPM Facebook + Instagram - 2 posts/day (master queue, PKT)".

- `queue.csv`: reels in posting order. Each run posts the FIRST row with no `ok` line in `posted.csv`, so a missed run is caught up, never lost.
- `posted.csv`: `id,time_utc,result` (`ok <media id>` or `error: <short message>`).
- Post with the container flow in `../reels-schedule/README.md`.

## Notes for the API calls

- Container ids are longer than a JSON number can hold. In `output_hint` always ask for the id "as a quoted string, not converted to a number"; a rounded id gives "Unsupported get request" (seen 22 Dec 2026).
- If a container ends in ERROR (e.g. code 2207076) with `media_url`, create one new container with `media_url_alt` (raw.githubusercontent.com). Tested and working on 22 Dec 2026.
