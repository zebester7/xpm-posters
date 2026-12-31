# XPM story videos, 2 a day, 2 to 15 January 2027
`schedule.csv` has 28 rows, one per video: two a day at 17:00 and 21:00 Pakistan time.
A cloud task posts each due row to Instagram, Facebook and Google Business and logs it in `posted.csv` (`id,platform,time_utc,ok <id>` or `error: <message>`).
YouTube and TikTok are scheduled inside those apps, so the task never touches them.
`v/` holds the French and exam board videos, `c/` the covers (`sq-` files are the square images for Google).
