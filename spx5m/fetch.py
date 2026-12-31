"""S&P 500 index 5-minute bars (Yahoo ^GSPC, regular session, finished days only), merged into spx5m/spx_5m.json
as {date: [["HH:MM" New York, open, high, low, close], ...]}. Yahoo keeps about 60 days; the file keeps everything."""
import json, os, sys, datetime as dt
from zoneinfo import ZoneInfo
import yfinance as yf
NY = ZoneInfo('America/New_York')
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'spx_5m.json')
try: old = json.load(open(OUT))
except OSError: old = {}
h = yf.Ticker('^GSPC').history(period='60d', interval='5m', prepost=False)
if h.empty: sys.exit('no bars from Yahoo')
h.index = h.index.tz_convert(NY); new = {}
for t, r in h.iterrows():
    if '09:30' <= t.strftime('%H:%M') < '16:00':
        new.setdefault(t.strftime('%Y-%m-%d'), []).append([t.strftime('%H:%M')] + [round(float(r[c]), 2) for c in ('Open', 'High', 'Low', 'Close')])
now = dt.datetime.now(NY)
for d, b in new.items():
    if d == now.strftime('%Y-%m-%d') and now.strftime('%H:%M') < '16:10': continue
    if len(b) >= len(old.get(d, [])): old[d] = b
json.dump(dict(sorted(old.items())), open(OUT, 'w'), separators=(',', ':'))
print(len(old), 'days', min(old), 'to', max(old))
