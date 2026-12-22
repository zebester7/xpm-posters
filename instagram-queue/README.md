# XPM Tutors - Instagram queue (Pakistan O/A Level reels, 2 a day)

Set up 22 Dec 2026. Instagram gets 2 reels a day (19:13 and 23:13 PKT) for Pakistan O Level / A Level students, separate from the Facebook queue.
Used by the scheduled task "XPM Facebook + Instagram - 2 posts/day (master queue, PKT)".

- `queue.csv`: reels in posting order. Each run posts the FIRST row with no `ok` line in `posted.csv`, so a missed run is caught up, never lost.
- `posted.csv`: `id,time_utc,result` (`ok <media id>` or `error: <short message>`).
- Post with the container flow in `../reels-schedule/README.md`.
