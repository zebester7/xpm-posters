#!/usr/bin/env python3
"""Find Facebook/LinkedIn posts that were due but never went live, and print the next one.
usage: next.py facebook|linkedin LIVE_FILE [--now ISO] [--list]
LIVE_FILE: any text/JSON holding the texts of the platform's latest ~100 live posts."""
import csv, json, re, sys, os
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
UTC = timezone.utc
L = lambda p: list(csv.DictReader(open(p, encoding='utf-8')))
def at(d, hm, tz):
    h, m = map(int, hm.split(':')); y, mo, da = map(int, d.split('-'))
    return datetime(y, mo, da, h, m, tzinfo=ZoneInfo(tz)).astimezone(UTC)
norm = lambda s: re.sub(r'[^a-z0-9]', '', re.sub(r'\\u[0-9a-fA-F]{4}|\\n', '', s).lower())
key = lambda s: norm(s)[:45]
items = []
def add(id, plat, due, kind, title, text, media, alt=''):
    items.append(dict(id=id, platform=plat, due=due, kind=kind, title=title, text=text, media=media, media_alt=alt))
for r in L('uk/schedule.csv'):
    add('UK-'+r['n'], 'facebook', at(r['date_uk'], '18:37', 'Europe/London'), 'photo', r['title'], r['caption'], [r['media_url']], r['media_url_alt'])
for r in L('lantite/schedule.csv'):
    for p in ('facebook', 'linkedin'):
        add('LANTITE-'+r['n'], p, at(r['date_au'], '12:37' if r['slot']=='A' else '19:37', 'Australia/Sydney'), 'photo', r['title'], r['caption'], [r['media_url']], r['media_url_alt'])
for r in L('lantite-reels/schedule.csv'):
    add('LREEL-'+r['id'], 'facebook', at(r['date_au'], '17:07', 'Australia/Sydney'), 'video', r['title'], r['caption'], [r['media_url']], r['media_url_alt'])
for r in L('carousels-q1/schedule.csv'):
    if r['id'] == 'C01': continue   # 12-week plan for 6 March: out of date by the time of the catch-up
    m = r['media_urls'].split('|')
    add('CAR-'+r['id'], 'facebook', at(r['date_pkt'], '21:07', 'Asia/Karachi'), 'photo', r['title'], r['caption'], m, r['media_url_alt_cover'])
    if r['linkedin'].strip() == 'yes':
        add('CAR-'+r['id'], 'linkedin', at(r['date_pkt'], '14:07', 'Asia/Karachi'), 'photo', r['title'], r['linkedin_text'], m[:1], r['media_url_alt_cover'])
S = {r['id']: r for r in L('social-schedule/schedule.csv')}
for i in ('D24-math', 'D24-english', 'D25-math', 'D25-english'):
    r = S[i]; add('SAT-'+i, 'facebook', datetime.strptime(r['time_utc'], '%Y-%m-%dT%H:%MZ').replace(tzinfo=UTC), 'video', r['title'], r['caption_facebook'], [r['media_url']], r['media_url_alt'])
R = {r['id']: r for r in L('reels-schedule/schedule.csv')}; Dl = L('daily-series/schedule.csv'); D = {r['id']: r for r in Dl}
RAW = 'https://raw.githubusercontent.com/zebester7/xpm-posters/main/'
U = {}
for l in open('catchup/posters.txt', encoding='utf-8'):
    n, hook, b, tags = [x.strip() for x in l.split('|')]
    U[n] = hook+'\n\n'+'\n'.join('✅ '+x.strip() for x in b.split(' ; '))+'\n\n📍 For students across the UAE: Dubai, Abu Dhabi, Sharjah, Ajman, Al Ain, RAK, Fujairah & UAQ\n📲 WhatsApp: +92 300 9508592\n🌐 www.xpmtutors.com/ae\n\n'+tags
Q = {int(a.split(':')[0]): a.split(':')[1] for a in open('catchup/master_queue.txt').read().split()}
byday = {int(r['day']): r['id'] for r in Dl}
for k in range(109, 265): Q[k] = byday[k-64]
for k, i in Q.items():
    due = at((datetime(2026,12,1)+timedelta(days=k//2)).strftime('%Y-%m-%d'), '23:13' if k%2 else '19:13', 'Asia/Karachi')
    if i == 'GP-20': add(i, 'facebook', due, 'photo', 'GP 20', open('catchup/gp20.txt', encoding='utf-8').read().strip(), [RAW+'gp/xpm-gp-20.jpg'])
    elif i.startswith('UAE-'): add(i, 'facebook', due, 'photo', i, U[i[4:]], [RAW+f'xpm-uae-{i[4:]}.jpg'])
    else:
        r = R.get(i) or D.get(i) or S[i]
        add(i, 'facebook', due, 'video' if r['type']=='video' else 'photo', r['title'], r['caption_facebook'], [r['media_url']], r['media_url_alt'])
for x in json.load(open('linkedin/academy/schedule.json', encoding='utf-8'))['posts']:
    add(f"LI-{x['date_pkt']}-{x['slot']}", 'linkedin', at(x['date_pkt'], dict(A='17:47',B='21:47',C='01:47',D='09:47')[x['slot']], 'Asia/Karachi'), 'photo', x['title'], x['text'], [x['image_url']])

plat, livef = sys.argv[1:3]
now = datetime.fromisoformat(sys.argv[sys.argv.index('--now')+1]) if '--now' in sys.argv else datetime.now(UTC)
live = norm(open(livef, encoding='utf-8').read())
if len(live) < 1500: sys.exit('STOP: live file looks empty or failed; do not post')
done = {(r['id'], r['platform']) for r in L('catchup/posted.csv') if r['result'].startswith(('ok', 'skip'))}
errs = [(r['id'], r['platform']) for r in L('catchup/posted.csv') if r['result'].startswith('error')]
FIRST = ['CAR-C04','CAR-C03','UK-17','LI-2026-12-15-C','LI-2026-12-22-D']      # time-sensitive
start = datetime(2026,12,14,12,0,tzinfo=UTC)
miss = [x for x in items if x['platform']==plat and start <= x['due'] <= now-timedelta(hours=3)
        and (x['id'],plat) not in done and errs.count((x['id'],plat)) < 3 and key(x['text']) not in live]
exp = {'CAR-C04': '2027-01-03', 'CAR-C03': '2026-12-31', 'UK-17': '2026-12-31', 'LI-2026-12-15-C': '2026-12-31', 'LI-2026-12-22-D': '2026-12-31'}
miss = [x for x in miss if now.strftime('%Y-%m-%d') <= exp.get(x['id'], '9999')]
miss.sort(key=lambda x: (FIRST.index(x['id']) if x['id'] in FIRST else 99, x['due']))
if '--list' in sys.argv:
    for x in miss: print(x['id'], x['due'].isoformat()[:16], x['kind'], x['title'][:60])
print('missed_remaining:', len(miss))
if miss and '--list' not in sys.argv: print(json.dumps({**miss[0], 'due': miss[0]['due'].isoformat()}, ensure_ascii=False, indent=1))
