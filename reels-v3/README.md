# XPM Tutors - reels v3 (Pakistan O Level / A Level)

New format from 30 Dec 2026: hook moving from frame 0, word-by-word captions, 17-21 s, no ad card, loop ending, voice = macOS Daniel.
Renderer and scripts live on Zubair's Mac: /Users/apple/Documents/xpm-reels-v3 (render.py, scripts_pk.py).

- `queue.csv`: posting order. Columns n,id,title,caption_instagram,media_url,media_url_alt,yt_title,yt_description,yt_tags (captions contain newlines; use a CSV parser).
- `posted.csv`: `id,platform,<UTC ISO>,ok <id>` or `error: <short message>`; platform = instagram | facebook | youtube.

## Instagram (used by the master-queue task, Part B, 23:13 PKT run only)
ONE reel a day. Post the first row with no `ok` line for instagram, using the container flow (POST /media with media_type=REELS, share_to_feed=true, video_url, caption=caption_instagram; poll status_code every 30 s up to 10 min; media_publish once). Before posting, check the last 10 posts: if one starts with the row's title, log ok with its id. Never use Zapier "Publish Video".
When every row is ok, fall back to ../instagram-queue/queue.csv.

## YouTube Shorts
One a day, scheduled via YouTube Studio in Chrome on Zubair's Mac, per ../youtube-tiktok/README.md (channel UC8GzCucy5QEVBGRI8oyhVLw only). Title yt_title, description yt_description, tags yt_tags.
