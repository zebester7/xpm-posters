# XPM Tutors – YouTube Shorts + TikTok queue

`queue.csv` = every XPM Short to publish (YouTube + TikTok, both done from Zubair's Mac in Chrome), 2 a day at 18:00 and 04:00 Pakistan time (PKT, UTC+5).
Columns: id, type, publish_at_pkt, publish_at_utc, youtube_title, youtube_description, youtube_tags (comma list),
tiktok_caption, media_url, media_url_alt, youtube_done, tiktok_done.
`posted.csv` = log, one line per platform: `id,youtube|tiktok,<UTC ISO>,ok <id/url>` or `error: ...`.
A row counts as done on a platform if queue.csv says `yes` OR posted.csv has an `ok` line for it.

Rows B1–B8 were uploaded to YouTube by hand on 9 Dec 2026 (youtube_done=yes). B1 is already scheduled on TikTok.

## TikTok v2 (14 Dec 2026) – READ FIRST
All 0-view TikTok posts were caused by bot-like bulk scheduling + long ad captions. On 14 Dec the 16 scheduled TikTok posts (rows 1–16)
were deleted and re-uploaded ONE A DAY at 05:00 PKT (= 7 PM US Eastern) with short captions, per `tiktok-plan-v2.csv`
(id,file,date,caption). Rows 1–16 on TikTok now follow that file ONLY; the queue.csv tiktok_caption/publish_at are no longer used for TikTok.
TikTok rules from now on: max 1 post a day at 05:00 PKT; caption = one hook line + 4 hashtags; no phone number or link in captions (bio only);
first frame must show the title (kit/ad videos: overlay the 1.2 s frame on the first 0.1 s before upload).
All v2 rows 1–16 are scheduled (last: row 15, Dec 30 05:00 PKT). Rows 17+ have no TikTok v2 plan yet (needs a plan file entry: 1/day at 05:00 PKT, short caption).

## YouTube (needs Zubair's Mac: Claude in Chrome, YouTube Studio signed in to the XPM Tutors channel)
Windsor.ai is NOT used (its plan allows 1 upload a day). Upload through YouTube Studio in Chrome.
Channel check: the Studio URL must contain channel/UC8GzCucy5QEVBGRI8oyhVLw and the channel name must be "XPM Tutors".
Never upload to the personal "Zubair Ahmad" channel (UC7F0xyF5QuBuaJ6CyNo4-Eg).
1. Copy the video from this repo (path after `/xpm-posters/` in media_url) into the session's working folder (Chrome file_upload only accepts files there).
2. Open https://studio.youtube.com/channel/UC8GzCucy5QEVBGRI8oyhVLw/videos/upload?d=ud ; `find` "hidden file-input in Upload videos dialog" → file_upload. Wait ~5 s.
3. Title: click the title box (~x630,y263 at 1547-wide frame), cmd+a, type youtube_title. Description: click the description box (~x625,y500), type youtube_description.
4. Run in javascript_tool (one call):
   const d=document.querySelector('ytcp-uploads-dialog');d.querySelector('tp-yt-paper-radio-button[name="VIDEO_MADE_FOR_KIDS_NOT_MFK"]').click();d.querySelector('#toggle-button').click();await new Promise(r=>setTimeout(r,800));const ti=d.querySelector('#tags-container input, #text-input');ti.scrollIntoView({block:'center'});ti.focus();
   then type youtube_tags followed by a trailing comma.
5. Open the language menu with javascript (`d.querySelector('#language-input, ytcp-form-language-input')` → click its ytcp-dropdown-trigger), `find` "option exactly named English" → click it. Category is remembered as Education; check it says Education.
6. javascript: click d.querySelector('#next-button') three times (1.5 s apart), then d.querySelector('#second-container-expand-button').click() (Schedule), then d.querySelector('#datepicker-trigger').click().
7. Triple-click the date text box at the top of the calendar (~x478,y117), type e.g. "Dec 15, 2026", Enter. Click the time field (~x620,y445), `find` "option 6:00 PM" (or "option 4:00 AM"), scroll_to + click it. Zoom to confirm date/time; time zone is GMT+5 local.
8. Click Schedule (~x1141,y709). The confirmation dialog shows the date/time and the shorts link (sometimes titled "Video published" – check the video is "Scheduled" in Content if unsure). Log the video id.
Before uploading, check Content → Shorts for a video with the same title; if found, log ok without uploading again.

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

## Repo safety (all tasks)

On 14 Dec 2026 commit 13ba9ab was made from a partial checkout and deleted about 1,500 files, which stopped posts. Before every commit:
stage only the files you changed by name (never `git add -A`, `git add .` or `git commit -a`), then run `git diff --cached --diff-filter=D --name-only`.
If it lists any file, do not commit: unstage and fix it first.

## Titles and new reels (22 Dec 2026)
- Titles are a claim or question that opens a curiosity gap ("+20% then −20% is NOT zero"). Never "SAT Math Tip: ..." or "... | Online SAT Prep with XPM Tutors"; no emoji or hashtag strings in titles.
- Rows `GR-*` (files in ../global-reels) are the new-format reels: YouTube only, one a day at 23:00 PKT ("option 11:00 PM"). They are marked tiktok_done=yes on purpose, because TikTok follows tiktok-plan-v2.csv.
- `retitle-plan.csv`: new titles for 48 Shorts already uploaded and scheduled. APPLIED on YouTube 22 Dec 2026 (approved by Zubair).
