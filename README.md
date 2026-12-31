# main_public

Public jobs for Aneel's site (unlimited free GitHub Actions minutes). Pages stay on the private **main** site and read their data from here.

| Folder | Job | Schedule |
|---|---|---|
| `canslim/` | CANSLIM screen: S&P 500, MidCap 400, Tadawul | Nightly, 01:17 Riyadh, Mon-Fri |
| `sushi/` | SUSHI trend-pullback board: indices and ETFs, 1-hour bars, daily Moxie | Every 5 min in the US session |
| `gex` (code in main) | GEX & Pin: SPX gamma, pin, day character | Every 2 min in the US session |
| `etf-holdings` (code in main) | Index & ETF Inclusions: S&P 500 / Nasdaq-100 changes and candidates; daily holdings of SPY, QQQ, IWM, MDY, MTUM, SPMO, QUAL, ARKK, ARKW, SMH, SOXX (FFTY weekly); adds/cuts in `etf-holdings/data/` | Daily 01:41 Riyadh, Mon-Fri, and on each holdings update |
| `bias` (code in main) | Bias & Risk: daily bias, backdrop, Risk Regime | Every 30 min, lock 16:31 Riyadh, after the US close |
| `ajc-markets` (code in main) | AJC Market Monitor: regional/global indices, commodities, FX (Yahoo); static Excel + password page | Daily 07:30 KSA, Sun-Thu (yesterday's closes) |
| `today` (code in main) | US Today: Market Map and Earnings (map.json, earn.json) | 4x a day, 18:10-00:25 Riyadh, Mon-Fri |
| `options` (code in main) | Options: SPY, QQQ, SPX chains | Every 30 min in the US session |
| `gex-greeks` (code in main) | Dealer Greeks: all SPX expiries | Hourly pre-market, 30 min in session |
| `sd-zones` (code in main) | Supply & Demand: ES 4H + daily zones (Jon rule) | Every 4 hours |
| `lorna/` (code in main) | Lorna IC: paper SPX iron condor, state.json here | Every 30 min in the US session |
