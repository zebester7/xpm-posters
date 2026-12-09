# XPM Tutors – YouTube Shorts + TikTok queue

`queue.csv` = every XPM Short to publish, 2 a day at 18:00 and 04:00 Pakistan time (PKT, UTC+5).
Columns: id, type, publish_at_pkt, publish_at_utc, youtube_title, youtube_description, youtube_tags (comma list),
tiktok_caption, media_url, media_url_alt, youtube_done, tiktok_done.
`posted.csv` = log, one line per platform: `id,youtube|tiktok,<UTC ISO>,ok <id/url>` or `error: ...`.
A row counts as done on a platform if queue.csv says `yes` OR posted.csv has an `ok` line for it.

Rows B1–B8 were uploaded to YouTube by hand on 9 Dec 2026 (youtube_done=yes). B1 is already scheduled on TikTok.

## YouTube (cloud, via Windsor.ai connector `youtube`, action `upload_video`)
- video_url = media_url (retry once with media_url_alt), title = youtube_title, description = youtube_description,
  tags = youtube_tags split on ", ", category_id "27" (Education), made_for_kids false.
- If publish_at_utc is more than 30 min in the future: privacy_status "private" + publish_at = publish_at_utc (YouTube schedules it).
  Otherwise privacy_status "public".
- Quota: stop after 6 uploads per run, or at the first quota error.

## TikTok (needs Zubair's Mac: Claude in Chrome, TikTok Studio signed in as XPM Tutors)
TikTok schedules at most 10 days ahead. Only schedule rows whose publish_at is between now+30 min and now+9 days.
1. Get the file locally: it is in this repo at the path after `/xpm-posters/` in media_url; copy it into the session's working
   folder (e.g. /home/claude/tt/) because the Chrome file_upload tool only accepts files there (max 3.8 MB per call).
2. Open https://www.tiktok.com/tiktokstudio/upload in a new tab. `find` "video file input" → file_upload to that file-input ref.
3. Wait ~6 s. Dismiss any tip/pop-up ("Got it"; for "Turn on automatic content checks" press Cancel – do not change settings).
4. Click the Description box, cmd+a, Delete, type tiktok_caption, then press Escape (closes the hashtag suggestions).
5. `find` "schedule radio" → click it. First time only a dialog "Allow your video to be saved for scheduled posting?" → Allow.
6. Click the date field (combobox "Select date") → pick the day in the calendar. Click the time field (combobox "Select time")
   → `find` "Hours HH option and Minutes 00 option" → click "Hours 18" or "Hours 04", then "Minutes 00" → Escape.
   Zoom/screenshot to confirm date + time + "(GMT+5) Local Time" before going on.
7. `find` "Schedule submit button at bottom" → click. Then open https://www.tiktok.com/tiktokstudio/content and confirm the
   caption appears with the right "Dec N, H:00 AM/PM (GMT+5)" time. Log it.
Never post a row twice: before uploading, check the Posts list for a caption starting with the same first sentence.
