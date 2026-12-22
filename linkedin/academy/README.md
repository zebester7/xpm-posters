# XPM Tutors – LinkedIn academy schedule

Replaces the SAT-only LinkedIn schedule (20 Nov – 6 Dec 2026).

- 485 posts, 6 Dec 2026 (21:47 PKT) to 6 Apr 2027, 4 posts a day to the XPM Tutors company page (id 145487362).
- Slots (Asia/Karachi): C 01:47 · D 09:47 · A 17:47 · B 21:47.
- Every program is introduced in the first five days, then posts rotate across all programs: tips, FAQs, parent and study-skills posts, program promos and dated seasonal posts.
- `schedule.json` is what the scheduled tasks read: find the entry whose `date_pkt` is today (PKT) and whose `slot` is the task's slot.
- `LinkedIn_Academy_Posts.csv` is the same content for review.
- Images: `img/post_NNN.jpg` (1080×1350).

To change content, edit `programs.py`, `subject_tips.py`, `more_posts.py` or `extra_posts.py`, then run `python3 build.py` (add `--no-render` if only text changed and post order is unaffected) and push.
Posting log: `posted.csv` (post,date_pkt,slot,linkedin_url_or_error).
