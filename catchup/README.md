# XPM catch-up (Facebook + LinkedIn)

Approved by Zubair on 22 Dec 2026: anything missed because of a usage limit or a lost connection gets posted once things work again.
Used by the scheduled task "XPM catch-up – missed Facebook + LinkedIn posts". Instagram is not handled here: `instagram-queue/` catches up by itself.

- `next.py facebook|linkedin LIVE_FILE [--list]` compares every schedule since 14 Dec 2026 with the live page and prints the next missed post (date-sensitive first, then oldest). Posts count as missed 3 hours after their time.
- `posted.csv`: `id,platform,time_utc,result` (`ok <id>` | `error: <msg>` | `skip: <why>`). An item is dropped after 3 errors.
- Carousel C01 (12-week plan for 6 March) is left out on purpose: out of date.

**LinkedIn returns "Could not find entity" even when the post HAS gone live.** Never retry on that error without checking the live page first; blind retries caused about 30 duplicate posts in December.
