# XPM Tutors - French tutoring campaign (organic)

6 reels (FR1-FR6, 1080x1920, about 30 s) and 8 posters (xpm-french-01..08, 1080x1350). Approved by Zubair on 22 Dec 2026.
Voice: Kokoro af_heart (the voice of the other XPM reels) at speed 1.0; French words = 70 % af_heart + 30 % ff_siwis. Do not use a British voice.

- `schedule.csv`: one item a day, 23 Dec 2026 to 5 Jan 2027, 15:20 PKT: id, type, time_utc, time_pkt, platforms, title, caption, media_url, media_url_alt.
- `posted.csv`: log for all platforms, `id,facebook|instagram|linkedin|google|youtube|tiktok,<UTC ISO>,ok <id>` or `error: <short message>`.
- `youtube.csv`: 6 Shorts, 24-29 Dec 13:00 PKT. `tiktok.csv`: 1 a day at 05:00 PKT, 7 to 12 Jan 2027 (digital-products has 31 Dec to 6 Jan; max 1 TikTok a day). Both through Chrome on Zubair's Mac ("Browser 2"), steps in ../youtube-tiktok/README.md.

## Runbook (scheduled task)
1. Due = `time_utc` at or before now with no `ok` line for that id + platform. OLDEST due id only, every platform in its `platforms` column.
2. Instagram (17841480452221517): container flow, never Zapier "Publish Video". Reels: media_type=REELS, share_to_feed=true, video_url. Posters: image_url. Facebook Page 937535929440088. LinkedIn company 145487362 (posters only). Google Business location locations/6876537121242511926 (posters only, caption WITHOUT the WhatsApp line and hashtags: Google rejects phone numbers in posts).
3. LinkedIn "Could not find entity" can appear even when the post HAS gone live: never retry on it, check first.
4. Stage ONLY french/posted.csv by name; `git diff --cached --diff-filter=D --name-only` must print nothing.
