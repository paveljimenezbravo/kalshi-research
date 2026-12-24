# Research log

Every idea gets a line, including the ones that failed. If you try enough ideas,
one will look good by luck, so the log shows how many were tried. A lead only
counts once it holds up on data it was never tuned on.

Results are per $1 contract after fees. Brackets are the 95% range. "Older/newer"
compares the first 70% of the data with the last 30%.

| # | Date | Idea | Data | Result | Status |
|---|---|---|---|---|---|
| 1 | Oct 13 | Buying the side priced 55–65¢ wins more than 61% of the time (the 60% / bet-20% thesis) | BTC, 10–14k windows | won 59.8%, needed 61.3%: −1.5¢ | Dead: priced in |
| 2 | Oct 13 | Same at 65–75¢ and 70–80¢ | BTC | −1.4¢ and −0.8¢ | Dead |
| 3 | Oct 13 | A fair-value model (btc_mc.py replay, walk-forward) finds mispriced minutes | BTC Jun–Oct, minute data | −0.9¢. Kalshi's prices were more accurate than the model (Brier 0.1536 vs 0.1565) | Dead at minute speed |
| 4 | Oct 13 | Bid instead of paying the ask (maker), counting only fills where the price fell through you | BTC, 14k windows | −1.0 to −2.1¢; favorites −0.1¢ | Inconclusive: fill rule too pessimistic |
| 5 | Oct 13 | Thinner copies (ETH/SOL/XRP/DOGE 15-min) are priced worse | ~5.7k windows each | Long shots overpriced everywhere; nothing beats costs reliably | Dead for taking; maker within ±1¢ |
| 6 | Oct 13 | Kalshi lags BTC, so a fast bot can buy before it catches up | Recorder, 4 windows (1 with Binance) | Against Coinbase+Kraken, ~52% of each move shows up in Kalshi before our feed sees it. Against Binance futures (the fastest feed we can get), 60% shows up in the same quarter second, 93% within 0.5 s, and a third before our Binance feed sees it. | Dead for a home PC |
| 7 | Oct 13 | Some kinds of takers are reliably uninformed (markouts) | Recorder, 172k trades, 3 windows | Makers earn about +0.2¢ per contract overall; no clear losing group yet | Needs 1–2 days of recording |
| 8 | Oct 13 | Pricing is sloppier overnight or on weekends | BTC May–Oct, then Dec–May out of sample | In sample: model +0.65¢ on weeknights 0–8 ET [−1.0, +2.3]; the other 11 cells were negative. **Out of sample (13,810 windows): +0.44¢ [−1.41, +2.28]**, again the only positive cell. | Not proven: same direction, but far from the +0.5¢-with-the-range-above-zero bar. Watch, don't trade. |
| 9 | Oct 13 | Traders overbet YES (Bartlett & O'Hara 2026) | All 5 markets, then BTC Dec–May out of sample | In sample: BTC YES takers lose ~1.2¢ more than NO takers in every zone. **Out of sample: reversed. YES takers did better in all 4 zones**, and maker buying in every zone lost (−0.2 to −1.9¢). | Dead. It looks regime-dependent, not a YES bias. |
| 14 | Oct 13 | (Post-hoc, from #9) Traders overpay for the side of the recent BTC trend | — | Not tested. Even if true, counter-trend maker buying lost money in both periods (minute data), so it's unlikely to pay. | Parked |
| 10 | Oct 13 | Hourly "above $X" vs the 15-min window ending on the hour (same settlement) | Recorder, 1 window so far | Nearest strike ($3.92 from target): never a locked-in profit; best moment −0.76¢ after both fees. Before fees the prices disagreed by up to ~2.7¢. | Running; likely no taker arbitrage |
| 11 | Oct 13 | Kalshi's ETH market lags ETH or BTC prices | Recorder | pending | Running |
| 12 | Oct 13 | A $20 order can't actually fill at the best price (depth) | Recorder books | BTC: median 4,500 contracts at the best ask; 99% of $20 orders fill at the best price. ETH: median 159; 99th-percentile slippage 1.2¢. | Not a problem at our size |
| 13 | Oct 13 | Queue-aware maker test (back vs front of the line), recorder trades | 2 windows | Too little data | Running nightly in the morning report |
| 15 | Oct 15 | Buy the heavy favorite (80-99c) late in the window: "87% win rate, +14% per win" | BTC Dec-Oct, 28,095 windows, first qualifying minute per window, taker at the ask | Win rates match the prices almost exactly (85-90c bucket: 86-88% wins). Last 3 minutes, 85-90c: **-1.61c per contract [-2.77, -0.45]**; 80-85c: -1.84c; 90-95c: -0.95c. No cell of 12 reaches +0.5c with a range above zero. | Dead. The price already is the probability; the fee makes it negative, and in the last 3 minutes it's reliably negative. |
| 16 | Oct 15 | Weather: a forecast-based probability (NBM+GFS+ECMWF average, walk-forward 90-day error model per city) beats Kalshi's daily-high brackets | 7 cities (NY, CHI, MIA, AUS, LAX, DEN, PHIL), Jan 2025-Oct 2026; in sample before 2026-04-01, out of sample after; taker at the hourly quote; decision A = 12:00 UTC on the day (forecast issued ~1 day earlier), B = 18:00 UTC the day before (~2 days earlier); margins 3/5/10c after the fee, chosen in sample | 27,358 markets, 23,073 settled with a high. Kalshi's mid is clearly more accurate: out-of-sample Brier 0.1227 vs model 0.1536 (A), 0.1157 vs 0.1374 (B). Every margin loses: A out of sample -2.93c [-4.09, -1.83] at 5c, B -3.86c [-4.83, -2.75]; in sample just as bad. | Dead. Weather traders use fresher forecasts than the 'issued a day earlier' runs we can rebuild; the same-day test (#22) uses information they also have, but at a different speed. |
| 17 | Oct 15 | Chart indicators call BTC's next move: TTM/LazyBear squeeze (BB 20,2 inside KC 20,1.5), ADX>25 with +DI/-DI, plain momentum | Coinbase 1-min BTC Dec 2025-Oct 2026; 5-min, 15-min and 1-hour bars; next 15 min to 4 h; split into halves (`indicator_test.py`) | Squeeze direction right 43-51%, no consistent edge in either half; the move after it fires is x0.95-1.11 of normal size (no reliable expansion). ADX: 46-52% right, moves within noise. Momentum: right 47-49%, i.e. a slight reversal. | Dead as direction calls |
| 18 | Oct 15 | (From #17) Bet that each 15-min window reverses the previous one | Kalshi KXBTC15M, 28,557 back-to-back windows; taker at minute 1, 2 or 5 | Real: windows reverse 51.8% (52.4% / 51.1% by half). But Kalshi already prices it: the reversal side costs ~51.3c at minute 1; after the fee (0.07 x P x (1-P), about 1.75c), -0.37c [-1.29, +0.54] in the 1st half and -1.94c [-2.73, -1.16] in the 2nd (same at the next minute's price). Minutes 2 and 5 also negative. | Dead: priced in, and the effect is shrinking |
| 19 | Oct 15 | Chart indicators, alone or combined, add information beyond Kalshi's own price (KXBTC15M) | All windows with Coinbase 1-min BTC; decision at the end of minute 1 (also 5, 10) using only data up to then; ~30 indicators on 1-min, 5-min and 15-min bars (RSI, MACD, Bollinger %B/width, squeeze on/fired/momentum, ADX/DI, stochastic, Donchian, breakouts, EMA 9/21 and 50/200, VWAP, volume, realized vol, previous window, time of day) (`indicator_combo.py`) | Pre-registered: (a) each indicator's out-of-sample log-loss gain over Kalshi's price alone, walk-forward by month from Feb 2026, with a Bonferroni bar for the number tried; (b) 7 classic rule combos traded at the ask after the fee, also at the next minute's price; (c) all indicators combined (logistic regression and gradient-boosted trees, retrained monthly on earlier months), traded at a 2c margin after the fee, with a next-minute-price check. Pass = the acceptance criteria below. | (a) No indicator adds anything beyond Kalshi's price: best out-of-sample gain z = 1.08 (donch_15m) against a Bonferroni bar of 3.07; 1-min and 5-min returns *hurt* (z = -2.5, -2.2). (b) Rules, 1st / 2nd half, after the fee: trend-following loses reliably (MACD+EMA9/21+ADX>25: -5.96c / -3.51c; Donchian breakout + volume: -11.65c / -4.88c); squeeze fired + ADX>20: -8.56c / +0.35c; RSI+Bollinger fade: +3.11c [-1.50, +7.72] / +0.37c [-3.60, +4.35] (n = 408 / 564, not significant); stochastic dip in uptrend: +1.86c / -2.13c; 1-min RSI fade: +0.83c / -3.11c. (c) Combined models have *worse* log loss than Kalshi's mid at minutes 1, 5 and 10 (e.g. minute 1: 0.6620-0.6664 vs 0.6595). At the 2c margin: logistic +0.78c / -0.57c (minute 1), +2.09c [+0.69, +3.49] / -0.69c [-1.99, +0.60] (minute 5), -0.49c / -0.95c (minute 10); boosted trees between -1.15c and +0.31c everywhere. | Dead. Kalshi's minute-1 price already beats every indicator and every combination. The one thing that stood out (trend signals losing more than the fee) is post-hoc, so it goes to #20 for a fresh test. |
| 20 | Oct 15 | (Post-hoc, from #19) Fade short-term trend and breakout signals: trend-following rules lost more than the fee in both halves, so the opposite side may pay | To be tested on data #19 never saw: Kalshi's ETH/SOL/XRP/DOGE 15-min markets with each coin's own Coinbase prices; the rules are fixed exactly as in #19 (MACD+EMA9/21+ADX>25 and Donchian breakout + volume), traded the opposite way at minute 1 (`trend_fade_test.py`). Pass, written before running: pooled over the 4 coins, more than +0.5c with a 95% range above zero (resampling whole time slots, since the coins move together), at minute 1's price and at the next minute's | ETH/SOL/XRP/DOGE, Aug 14-Oct 13, 22,342 windows. Faded MACD+EMA+ADX: **+0.22c [-1.49, +1.95]** at minute 1, +0.60c [-1.08, +2.26] at the next minute. Faded Donchian breakout: +0.29c [-3.61, +4.56] / -0.43c. The trend rules themselves lost again on every coin (MACD+EMA+ADX -4.77c [-6.50, -3.14]; Donchian -4.78c), and so did the previous-window reversal (-2.16c). The only rule positive on every coin: RSI<30 below the band / RSI>70 above it, faded, +2.01c [-2.49, +6.30] (n = 760; ETH +2.5, SOL +2.7, XRP +1.4, DOGE +1.4), as in both BTC halves. | Dead. Buying with the short-term trend is overpriced on Kalshi, but the other side costs the spread and fee, so fading only breaks even. The RSI+Bollinger fade goes on a watch list: positive in 6 of 6 samples, but about 10,000 trades would be needed to confirm an edge that size. |
| 21 | Oct 15 | Kalshi's own prices contradict each other somewhere (riskless after fees): mutually exclusive events whose YES bids sum above $1 + fees, complete bracket sets whose asks sum below $1 - fees, or ladders where a higher strike's bid beats a lower strike's ask | Live scan of every open event (`arb_scan.py`) | 15,247 events, 148,568 markets: **0 candidates**. Closest: -0.09c after fees (Michigan State Senate, YES bids sum to $1.01). A first version wrongly paired different players/teams as ladders; fixed with Kalshi's `custom_strike` subject tag. | Dead today. Kalshi keeps its own books consistent. Cheap to re-run now and then. |
| 22 | Oct 15 | Same-day weather: the observed high-so-far plus how much a similar day still warms up beats Kalshi's intraday bracket prices | 7 cities; METAR from Iowa State's ASOS archive (`weather_obs.py`); decisions at 11am, 1pm, 3pm, 5pm, 7pm local standard time; model = same city's earlier days at that hour with the nearest forecast-minus-so-far gap (150 neighbours, days at least 2 days earlier); taker at the hourly quote; also at the next hour's quote (`weather_intraday.py`) | Pre-registered: margin 5c after the fee, out of sample from 2026-04-01, pass = acceptance criteria (and still positive at the next hour's price) | METAR high-so-far at 7pm matches the settlement within 1F on 98% of days (exactly on 97%), so the observations are right. But Kalshi is far more accurate at every hour (out of sample, Brier: 11:00 0.131 vs model 0.168; 15:00 0.085 vs 0.141; 17:00 0.043 vs 0.100). Pre-registered 5c margin: in sample -2.81c [-3.75, -1.86], out of sample **-1.48c [-2.76, -0.28]**; worse at the next hour's price (-2.10c). Negative in all 7 cities. | Dead. Weather traders watch the stations minute by minute (and fast-updating short-range forecast models); hourly METAR plus a day-old forecast is far behind them. |
| 23 | Oct 15 | Kalshi's daily 5pm BTC markets (KXBTCD) overprice big moves (a live snapshot vs Deribit showed Kalshi's YES ~3-4c rich 2-3% above BTC and ~3-4c cheap 1-2% below), so 'sell the tails' pays | KXBTCD daily 5pm events from Dec 2025, strikes on $500 multiples within 5% of BTC; decisions 20 h and 6 h before the close at the hourly quote (`btc_daily_fetch.py`, `btc_daily_test.py`) | Pre-registered: buy the favourite side of every strike priced under 20c / over 80c, after the fee; pass = acceptance criteria in both halves (split 2026-05-12), 95% ranges resampling whole days | **6 h before the close: passes.** 252 days, 1,847 trades: **+2.48c [+1.65, +3.27]**; 1st half +3.01c [+1.91, +3.89], 2nd half +2.08c [+0.76, +3.18]. Strict 99.8% ranges (26 ideas tried): all +2.48c [+1.08, +3.66], 2nd half [-0.08, +3.72]. Filled at the next hour's quote instead: +2.74c [+2.10, +3.29]. Calibration at 6 h: YES priced 5-10c won 1.7%, 10-20c won 8.0%, 20-35c won 19%; 80-90c won 94.5%. Both sides pay (NO on longshots +2.34c, YES on favourites +2.62c), above and below BTC alike; positive in 10 of 11 months. Neighbouring times: 4 h +2.41c, 5 h +2.78c, 7 h +2.14c, 8 h +1.32c, 10 h +0.83c (n.s.), 12 h +0.34c, 20 h +0.40c. **20 h before (also pre-registered): fails**, +2.13c / -0.77c. Worst day -$2.63 per one-contract-per-signal set; max drawdown $4.03 vs +$45.79 total. Order books on the tails hold hundreds to thousands of contracts at the best price; fee is the standard one. | **First candidate.** Goes to 2 weeks of paper trading at live order-book prices (`paper_tails.py`). Bear case below. |
| 24 | Oct 15 | Deribit's options-implied probability beats Kalshi's daily BTC price | Same markets; volatility smile fitted to the Deribit trades in the 2 hours before each decision, interpolated to Kalshi's settlement time | Pre-registered: buy the side Deribit says is cheap by more than 2c after the fee; pass = acceptance criteria in both halves | Brier: Deribit 0.1061 vs Kalshi 0.1062 (20 h), 0.0650 vs 0.0667 (6 h), so the options market is barely more accurate. Trades where Deribit disagreed by >2c: 20 h +6.10c / -6.08c, 6 h +5.29c [+1.39, +8.26] / -0.41c [-4.12, +2.98]. | Dead as a trading signal (fails in the 2nd half at both times). The live snapshot's rich tails were the #23 effect, which doesn't need Deribit. |
| 25 | Oct 15 | Some Kalshi category misprices its tails enough to beat the fee (favourite-longshot bias): buy NO on YES priced 3-20c and YES on YES priced 80-97c | Up to 80 random series per category, each one's settled markets (~last 2 months), then up to 800 markets per category, at most 2 per event, volume >= 1,000; no parlays, crypto or weather (the first sampling attempt read Kalshi's all-series settled list, which is >1 million parlays deep, and found nothing; fixed before any results); decisions 24 h and 2 h before the close at the hourly quote, each series' own fee (`calibration_atlas.py`) | Pre-registered: a category passes only if > +0.5c with a 99.5% range above zero (about 12 categories tried; ranges resample whole events) at both decision times | 2,280 markets in 11 categories (Aug 6-Oct 15, 2026); 8 categories had no qualifying markets. Selling longshots lost in every big category: Sports -9.57c (24 h) / -13.45c (2 h), other weather series -14.13c / -0.81c, Commodities -11.35c / +1.12c. Crypto, Elections, Financials and Science & Tech had 1-21 trades each, so their 'passes' are meaningless (criterion 3 requires 1,000; the script now enforces it). Calibration across categories: YES at 10-20c won 28% (24 h) and 25% (2 h), so longshots looked *underpriced*, the opposite of daily BTC (#23). Exploratory, post-hoc: buying sports longshots at the ask 2 h before the close +9.3c (n = 215), but the hourly quotes can be up to 3 h stale (some during live games), and weather/commodities flip sign between 24 h and 2 h. | Dead as pre-registered. The sports observation goes to #27 for a clean test with fresh minute quotes. |
| 26 | Oct 15 | AAA national gas price tomorrow (KXAAAGASD): retail gas trends slowly, so a simple walk-forward forecast (tomorrow's change from the last 3 daily changes, 120-day fit) beats Kalshi's half-cent strikes | Every settled KXAAAGASD market; AAA's daily price taken from each event's settlement value; decisions at 16:00 and 23:00 UTC the day before at the hourly quote (`gas_test.py`) | Pre-registered: buy the side the model says is cheap by more than 3c after the fee; pass = acceptance criteria in both halves (days resampled whole) | 229 days of AAA prices (204 in 2026; the series had long gaps). A first run wrongly chained across gaps; fixed so a forecast needs the previous calendar day. Brier: model 0.153 vs Kalshi 0.097 (16:00 UTC), 0.189 vs 0.081 (23:00 UTC). Trades: -1.19c / -5.80c and -3.98c / -7.62c. | Dead. Kalshi's gas traders clearly see fresher data than yesterday's AAA print (likely live station-price feeds). |
| 27 | Oct 15 | (Post-hoc, from #25) Cheap sports contracts are underpriced shortly before the close | Up to 200 random sports series that #25 did not sample; settled markets with volume >= 1,000, at most 2 per event; minute quotes no more than 5 min old, spread <= 3c (`sports_longshots.py`) | Pre-registered: 2 h before the close, buy YES at the ask on every contract priced 3-20c (mid), after the series' fee; pass = acceptance criteria incl. >= 1,000 trades; 1 h and 30 min reported as checks | 4,000 markets, 68 series, 2,713 events. With fresh tight quotes, sports prices are close to fair. Pre-registered 2 h: **+1.30c [-1.50, +4.38]** (544 trades, under the 1,000 minimum; YES at 10-20c won 18.1% at 14.8c). 1 h: -1.99c [-4.30, +0.47]; 30 min: -3.97c [-6.16, -1.51]. | Dead. #25's hint came from stale hourly quotes. Observation only (post-hoc): 30 min before the close, sports longshots were *over*priced (3-10c won 3.4%) and favourites underpriced (85c won 90.5%; 94c won 100%), the same last-minute lottery-ticket pattern as #23. |
| 28 | Oct 15 | #23's rule, unchanged, holds on other coins' daily 5pm markets | KXETHD, KXSOLD, KXXRPD, KXDOGED daily 5pm events since Dec 2025; the 14 strikes closest to the previous day's settlement, within 4% (known at decision time); hourly quotes (`alt_daily_test.py`) | Pre-registered: pooled over the 4 coins, > +0.5c with a 95% range above zero (days resampled whole), at the 6 h quote and at the next hour's | 5,236 markets, 304 days. Pooled, 6 h quote: **+1.12c [+0.02, +2.19]**; next hour's quote: **+1.59c [+0.60, +2.53]**. By coin (6 h): DOGE +3.66c (143 trades), ETH +1.32c (748), XRP +0.87c (546), SOL +0.66c (833). Calibration repeats #23's shape: YES at 5-10c won 4.0%, 10-20c won 7.8%; 90-95c won 97.3%. **Disclosure:** the first run dropped DOGE (its strikes live only in the ticker); without DOGE the 6 h result was +0.95c [-0.22, +2.09], a fail. DOGE was in the pre-registered set, so it belongs in. | Passes, barely: the effect replicates on independent markets at about half BTC's size, which supports #23's mechanism but doesn't settle it. Both go to paper trading. |
| 29 | Oct 15 | #23's mechanism (cheap tails overpriced 6 h before the close) holds on stock indexes | Kalshi's daily 4pm ET S&P 500 (KXINXU) and Nasdaq-100 (KXNASDAQ100U) 'above $X' events; rule unchanged (10am ET, NO on YES<20c, YES on YES>80c, after the fee); the 14 strikes closest to the previous trading day's settlement, within 3% (`index_daily_test.py`) | Pre-registered: pooled over both, > +0.5c with a 95% range above zero (days resampled whole), at the 6 h quote and at the next hour's | 6,132 markets on 219 days. 6 h quote: **-0.34c [-2.15, +1.29]** (S&P -0.13c, Nasdaq -0.57c); next hour: -0.40c [-2.26, +1.28]. Calibration has the same shape but milder: YES at 5-10c won 4.0%, 10-20c won 12.5%; 90-95c won 95.9%. | Dead on stocks. The tail mispricing is strongest on BTC (#23), weaker on other coins (#28) and too small to pay on stock indexes, which are hedgeable with futures and better market-made. That fits a retail 'lottery ticket' story specific to crypto. |
| 30 | Oct 15 | #23's rule on the daily BTC *range* brackets (KXBTC, $250-wide 'between' brackets plus two tails, 5pm ET) | Daily 5pm events since Dec 2025; the 20 brackets closest to the previous day's settlement, within 5%; hourly quotes (`range_tails_test.py`) | Pre-registered: 6 h before the close, NO on brackets priced under 20c, YES over 80c, after the fee; pass = pooled > +0.5c with a 95% range above zero (days resampled whole), at the 6 h quote and at the next hour's | 5,510 brackets on 302 days; every trade was a NO (brackets are rarely over 80c). 6 h: **-1.95c [-2.39, -1.52]**; next hour -1.68c; both halves negative. Calibration is close to fair: brackets at 5-10c won 7.7% (at 7.7c), 10-20c won 16.2% (at 14c), 20-35c won 25.8% (at 24.7c); only the far ones are rich (2-4c won 0.3-1.9%). | Dead, and informative: the daily range brackets are priced fairly while the 'above $X' ladder's tails are rich (#23), although both settle on the same number. That points to a hedged version (#32). |
| 31 | Oct 15 | #23's rule on crypto max/min 'touch' markets (will the price hit $X this month/week) | Monthly max/min for BTC, ETH, SOL, XRP, DOGE and weekly BTC/DOGE max; markets still open 2 days before a month ends (1 day for weeks); hourly quotes (`maxmin_test.py`) | Pre-registered: at that time, NO on YES priced under 20c, YES over 80c, after the fee; pass = > +0.5c with a 95% range above zero (events resampled whole) and at least 1,000 trades, otherwise 'inconclusive' | 129 trades on 62 events: +1.00c [-1.20, +2.67]. The direction matches (YES at 10-35c hit 0 of 17 times; 2-5c hit 1 of 107), but the sample is tiny. | Inconclusive (< 1,000 trades). |
| 32 | Oct 15 | (From #30) Hedge #23: sell the rich ladder tail (KXBTCD 'above $K') and buy every range bracket above $K (KXBTC), which pays $1 in every outcome | Live check of tomorrow's 5pm events, all 14 strikes priced 2-98c | Every combination loses: selling the ladder and buying the brackets -3c to -70c; the reverse -3c to -29c. The brackets above any strike cost more than the ladder (at $82,000: brackets 67.5c vs ladder 53.5c), because each far bracket carries a 1-2c price floor and 20-33 of them add up. | Dead. No way to hedge the crash risk inside Kalshi; it has to be managed by position size. |
| 33 | Oct 15 | #23's tail mispricing also exists on Polymarket's daily 'Bitcoin above ___' markets (noon ET, Binance BTC/USDT) | Polymarket public data since Dec 2025, all strikes of each daily event; hourly prices only (no bid/ask), so cost = price + an assumed half-spread, plus Polymarket's crypto taker fee 0.07 x P x (1-P) (`polymarket_tails_test.py`) | Pre-registered: #23's rule unchanged (6 h before the close, NO under 20c, YES over 80c), 1c spread assumed (0c and 2c shown); pass = > +0.5c with a 95% range above zero (days resampled whole), at 6 h and an hour later. Research only: Polymarket's global site is closed to US residents. | 3,341 strikes on 301 days (median volume ~$211,000 per strike). Polymarket is well calibrated 6 h before its noon close: YES at 5-10c won 6.1% (at 7.3c), 10-20c won 15.8% (at 14.2c), 80-90c won 81.8% (at 85.2c). The rule: **-0.57c [-0.97, -0.21]** with a 1c spread (pre-registered), -0.10c even with no spread, -1.03c with 2c; an hour later -0.65c. | Dead. The tail mispricing in #23 is specific to Kalshi's order flow (likely the retail traffic it gets through brokers), not to BTC daily markets in general, so it can't be scaled by trading the same thing on Polymarket. |
| 34 | Oct 16 | Audit of #23: is the edge real or an artifact? | Same 3,739 KXBTCD markets; independent recomputation from the raw tables, random trades re-checked against fresh API data, and a re-test with minute-level quotes at 11:00 ET (`audit_23.py`) | Pre-registered: confirmed only if (1) the independent recomputation matches the original within 0.05c, (2) spot checks match the API, (3) with fresh quotes (minute candles no more than 5 min old) the rule is still > +0.5c with a 95% range above zero (days resampled whole), (4) it stays positive without the 5 best days, (5) the skipped days aren't unusually volatile BTC days | (1) Independent code: +2.48c [+1.64, +3.23], identical to #23 (1,847 trades). (2) 6 of 6 random trades match fresh API quotes and results. (3) Minute quotes at 11:00 ET (<= 5 min old): **+2.50c [+1.66, +3.29]**; the quotes are identical to the hourly ones (not stale); halves +3.06c / +2.09c; by spread 1c +2.04c (n = 1,098), 2c +2.49c, 3c+ +4.31c. (4) Without the 5 / 10 best days: +2.39c / +2.29c; 88% of days profitable; the best 10 days are 13% of the profit. (5) Skipped days weren't more volatile: BTC's 11am-5pm move median 0.47% vs 0.48% on traded days. | **Confirmed as a backtest result**: not a bug, not stale quotes, not a few lucky days, not missing crash days. What a backtest can't confirm: that it continues, how it behaves in a crash, and fills at size. That's what paper trading is for. |
| 35 | Dec 24 | Forward test: the frozen rule (#23 on BTC, #28 on ETH/SOL/XRP/DOGE) still pays on days nobody had seen when it was written. The paper trading planned from Oct 16 never ran (no ledger, no log, no scheduled task), so these days stand in for it | The 69 daily 5pm ET events of Oct 16-Dec 23, 2026, five coins. Rule and code as in commit 491efab: BTC strikes on $500 multiples within 5% of Coinbase's price 20 h before the close, the other coins' 14 strikes closest to the previous day's settlement, within 4%; 6 h before the close; hourly quotes; same fee (`forward_test.py`, which gives #23's and #28's logged numbers on the old samples) | Pre-registered before any price after Oct 15 was downloaded. Five coins pooled, one contract per signal, days resampled whole. **Stop:** average below zero with at least 300 trades. **Pass:** at least 1,000 trades and > +0.5c with a 95% range above zero, both at the 6 h quote and at the next hour's. **Inconclusive:** anything else (paper trading goes on under the go/stop rules). Power, from the old samples: 69 days give about 1,026 trades (78% chance of 1,000+) and a 95% range of about +/-1.7c. If the true edge is the backtest's (+1.7c pooled): pass 35%, inconclusive 61%, stop 4%. If it is half: 12% / 72% / 16%. If there is none: 1% / 52% / 47%. So 'inconclusive' is the likeliest answer whatever the truth is. Even a pass doesn't open the live step: history has no order-book sizes, which the go rule also needs. Reported without a verdict: 99.8% ranges, per coin, per side, worst days, the backtest side by side, days when BTC moved 2%+ between 11am and 5pm (old sample: 16 of 305 days, -16.7c per trade on them vs +2.7c on the rest), and BTC strikes chosen around the 11am price, as `paper_tails.py` does. A sub-agent recomputes the headline from the raw API, given only the written rule | 1,918 markets, 950 trades on 69 days, won 95.9% at 94.3c. **6 h quote: +1.26c [-1.63, +3.59]**, 99.8% range [-3.51, +4.50]; next hour: +0.68c [-2.37, +3.17] (891 trades). The old samples pooled gave +1.73c, so this is 0.47c lower, well inside the noise [-3.41, +2.04]. By coin: BTC +2.22c [-0.40, +4.38] (432 trades; backtest +2.48c), DOGE +2.55c (28), ETH +1.03c (148), SOL +0.87c (219), XRP -1.43c (123); the four other coins together +0.46c [-2.71, +3.15] (backtest +1.12c). By side: NO on longshots +2.70c [-0.71, +5.18], YES on favourites -0.41c [-5.41, +3.55]. 81% of days made money; +$11.98 in total per one-contract-per-signal set, deepest drawdown -$8.76. Worst days: Oct 29 -$6.26, Nov 25 -$5.11, Nov 8 -$4.57, Dec 22 -$4.43, Nov 23 -$4.25. **Big moves do hit the tails.** BTC moved 2%+ between 11am and 5pm on 10 of 69 days (14%, against 5% in the old sample). Those days averaged -21.8c per trade and hold 31 of the 39 losing trades; the other 59 days averaged +4.35c. The biggest rise (Dec 22, +5.4%) cost $4.43. The biggest fall (Dec 4, -6.1%) cost nothing, by luck of the strike choice: strikes set from the price 20 h earlier sat mostly above a price that was already falling. With strikes around the 11am price, as `paper_tails.py` picks them, BTC lost $1.57 that day; over the whole window that version made +2.05c [-0.49, +4.16] on BTC against +2.22c. **Independent check:** a sub-agent with only the written rule and raw API data got 949 trades at +1.363c, and the identical 891 trades at +0.678c an hour later. The one extra trade here is a SOL market on Oct 28 quoted 5c/35c: its mid is exactly 20c, which computer rounding turns into 19.999...c, so the frozen code trades it (and lost 95c) while the written rule doesn't. With exact decimals the two lists are identical and the verdict is the same. Data gap: Kalshi's archive has no quotes for BTC's Oct 28 event after the evening before, so BTC has 68 days | **Inconclusive**: 950 trades (the bar is 1,000) and a range that includes zero. Not a stop, since the average is above zero and near the backtest; not a confirmation either, since no edge at all would also fit. Next: the daily paper log, under the go/stop rules in Candidates. |
| 36 | Dec 24 | Big-news-day filter for #23: on Fed-decision and CPI days BTC's tails are cheap rather than rich, so skipping those days would cut the crash risk | BTC only, #23's rule unchanged, 6 h quote: the old sample (Dec 12, 2025-Oct 13, 2026) plus #35's window. Official dates: 8 FOMC decision days (federalreserve.gov) and 13 CPI releases (bls.gov, two pages that agree) (`news_filter_test.py`) | Pre-registered before #35's prices were downloaded. Adopt the filter only if (1) news days average below zero after the fee, (2) news days minus the other days has a 95% range entirely below zero (days resampled whole), and (3) that difference is negative in the old sample and in #35's window separately; otherwise no filter. Power is low: 17 news days with BTC trades (13 old, 4 new), about 125 trades, so the difference has a standard error of ~1.7c and only a big effect (news days averaging about -2.5c) would show. Even a pass would be a hint to re-check on the paper ledger. Disclosure: while sizing #35 I saw the old sample's 8 worst days and its 16 biggest BTC moves; none of those with BTC trades was a news day, which leans against the idea | 16 news days with BTC trades (13 old, 3 new; BTC's Oct 28 event, a Fed day, has no quotes in Kalshi's archive), 117 trades. News days averaged **+4.06c [+2.05, +5.37]** against +2.34c [+1.48, +3.14] on the other 304 days: **+1.72c [-0.51, +3.41] better, not worse**, in the old sample (+1.47c) and in #35's window (+3.26c). Fed days +4.95c (5 days, no losing trade), CPI days +3.56c (11 days). Tails priced at 6.0c on average paid 0.9% of the time on news days and 2.4% on other days, so they were rich, not cheap. 1 of 16 news days lost money (Sep 11, CPI, -$0.62). BTC moved more on Fed days (median 1.04% from 11am to 5pm, against 0.48% on ordinary days) but never 2%. With all five coins: +0.32c [-2.41, +2.66], no difference. Disclosure: the script crashed twice in side tables after it had printed the verdict (a column named like a pandas method, and a missing cutoff for Oct 13); both fixed, no number above the crash changed | Dead. No reason to skip news days. No reason to prefer them either: that would be a new idea found after the fact on 16 lucky-looking days. What hurts #23 is a big unscheduled move (#35), which a calendar can't see coming. |

## Acceptance criteria (written before seeing results)

A strategy is a candidate for paper trading only if all of these hold:
1. **The edge after all costs is above +0.5¢ per contract**, and the 95% range excludes zero.
2. **It holds on data it was never tuned on**: a later period, or another coin where that makes sense.
3. **Enough data.** At least 100 windows for markout tests and at least 1,000 windows for results-at-settlement tests.
4. **It survives realistic execution**: our latency, joining the back of the line, and $20 orders.
5. **The bear case below is answered in writing.**

Then two weeks of paper trading (logged before outcomes are known, settled afterwards) must agree before any real money is used. The human approves every order.

## Candidates

### #23: sell the tails of the daily 5pm BTC market, 6 hours before the close

**Status (Dec 24): forward-tested, not confirmed.** The paper trading announced here for Oct 16
never ran (it wasn't scheduled, and no ledger existed). #35 tested the frozen rule on the 69 days
it missed: +1.26c [-1.63, +3.59], inconclusive. The daily paper log for BTC, ETH, SOL, XRP and
DOGE (`paper_tails.py`) isn't running yet: its scheduled task is set up but switched off until
Pavel approves it. No real money.

**Rule.** At 11am ET, for today's 5pm "BTC above $X" event (KXBTCD), on strikes that are
$500 multiples within 5% of BTC: buy NO on every strike whose YES is priced under 20c (pay
1 - the YES bid), buy YES on every strike priced over 80c (pay the YES ask). Hold to the 5pm
settlement (60-second average of CF Benchmarks' BRTI).

**Why it might work.** Late in the day, cheap "BTC makes a big move by 5pm" contracts behave
like lottery tickets: YES priced 5-10c won 1.7% of the time, 10-20c won 8.0%. That is the
favourite-longshot bias known from betting markets, here in a market where retail crypto
traders are active.

**Evidence for**
- Pre-registered and passed in both halves: +3.01c and +2.08c per contract; all 252 days
  +2.48c [+1.65, +3.27]; still above zero at the strict 99.8% level on the full sample.
- Holds when filled at the next hour's price (+2.74c); positive in 10 of 11 months, on both
  sides (NO on longshots +2.34c, YES on favourites +2.62c), above and below BTC.
- A smooth time profile: 4 h +2.41c, 5 h +2.78c, 7 h +2.14c, 8 h +1.32c, fading to ~0 by 10-20 h.
- Replicates, weaker, on ETH/SOL/XRP/DOGE (#28: +1.12c [+0.02, +2.19], all four positive).
- Audited (#34): independent code reproduces it exactly; random trades match fresh API data;
  minute-fresh quotes give +2.50c; +2.04c even on 1c-spread markets; not driven by a few days.
- Forward test (#35), 69 unseen days: +1.26c [-1.63, +3.59] over the five coins, BTC alone
  +2.22c [-0.40, +4.38]. Near the backtest, though not significant; an independent recompute agrees.

**Evidence against**
- 32 ideas have been tried, so a lucky winner is expected; the 2nd half alone touches zero
  at the strict level, and the 20 h version failed.
- #28 only passed once DOGE was added (it was pre-registered, but the margin is thin).
- Big moves decide the result (#35): on the 10 of 69 days when BTC moved 2%+ between 11am and 5pm,
  trades averaged -21.8c and gave back two thirds of what the other 59 days made.
- (Corrected Dec 24; this used to say the 252 days had no crash day.) They had one: Feb 5, -6.4%
  from 11am to 5pm. The rule missed it by luck: its strikes, set from the price 20 h before the
  close, all sat above a price that had already dropped. On Dec 4 (-6.1%, in #35) it was lucky
  again. `paper_tails.py` sets strikes at 11am and lost on Dec 4, so the backtest probably flatters
  the version that would be traded; by how much is untested (see Next).
- Not a general law: absent on stock indexes (#29) and on the range brackets of the same
  BTC event (#30, priced fairly). It is specific to the crypto "above $X" ladders.
- No hedge inside Kalshi (#32), and Deribit is not open to US residents.
- Not on Polymarket's equivalent daily BTC markets, which are priced fairly (#33): the
  effect lives in Kalshi's order flow, so it can't be scaled by moving venue.

**Odds (my judgment, Oct 15).** A real edge exists right now after fees at small size: ~65%.
At least +1.5c per contract going forward: ~40%. The full +2.5c: ~20%. Plan on live results
around half the backtest (the best of many ideas tends to be the luckiest).

**Economics (backtest, 6 h).** +2.48c per contract on an average price of 95c, about +2.7% per
dollar staked; median 7 trades a day. Return on the day's stake: mean +2.77%, median +4.86%,
sd 7.4%, 12% losing days, worst day -39.8%. At $1,000 staked a day: about +$28 a day on
average, +$48 on a median day, -$398 on the worst backtest day; a real crash day could cost
60-90% of the stake.

**Sizing.** Kalshi is fully collateralised (no leverage for individuals), and borrowing to
do this is how this payoff shape (small wins, rare big losses) blows up accounts. Kelly on the
backtest days says stake ~1x the bankroll a day (a warning sign); with one -90% day per 250
it says 0.92x, with three it says 0.60x. Use a quarter of that: **15-25% of the bankroll a day**.
One-year simulation (365 days, backtest days resampled, a -90% day 1 in 250, 20% staked a day,
$5,000 daily cap), starting from $1,000: median $5,486 if the edge is as backtested, $2,076 at
half the edge, $820 if there is no edge (loses money in 76% of runs). All-in every day: median
$38,015 but a 48% chance of a 50%+ drawdown on the way.
**Dec 24:** #35's bad days were worse than this assumed. Over the five coins, 3 of 69 days lost
40-54% of the day's stake (1 of 306 in the old samples). Redo the sizing before any live step.

**Liquidity.** On Oct 15, the tails of the next BTC event held ~$11,000 at the best prices
(~$38,000 within 1c, but each cent costs ~40% of the edge). The strikes the rule trades turn
over a median ~670,000 contracts a day (the whole event ~3.1 million). Kalshi's position
accountability level is $25,000 per strike per member (contract terms). Practical ceiling:
**~$10,000 staked a day, ~$150-250 a day of profit if the edge holds**; the other coins add
~$1,000-2,000 a day (thin books). Below ~$5,000 a day there is no meaningful price impact.

**Scaling (asked on Oct 15: $300-500 a day from $20,000?).** 90-day simulation from $20,000,
crash day 1 in 250, stake capped by liquidity; "no edge" keeps the same daily swings with a
zero average:

| Stake a day | Edge | Avg per day | Chance of a 30%+ drawdown | 50%+ |
|---|---|---|---|---|
| 20% ($4k) | as backtested | $120 | 2% | 0% |
| 20% | half | $45 | 6% | 0% |
| 20% | none | -$13 | 16% | 1% |
| 50% ($10k, Kalshi's ceiling) | as backtested | $249 | 22% | 4% |
| 50% | half | $108 | 38% | 12% |
| 75% ($15k, beyond Kalshi's book) | as backtested | $472 | 43% | 19% |
| 75% | half | $182 | 63% | 34% |

$300-500 a day from $20,000 needs 50-75% of the bankroll every day, the full backtest edge
(~20% likely) and more liquidity than Kalshi's BTC tails hold; Polymarket doesn't have the
edge (#33). Realistic at a safe 20% stake: ~$45-120 a day if the edge is real.

**Go / stop rules for paper and early live trading**
- Needs ~1,000 trades for a real verdict (about 2-3 months across the five coins).
- Stop if the average is below zero after 300 trades.
- The count starts at zero with the first paper day; #35's trades are a separate test and aren't
  added in.
- Go to small live size only if, after ~1,000 trades, the average is above +0.5c with a 95%
  range above zero, and the fills recorded in the ledger had enough size at the logged price.
- Live: quarter-Kelly sizing, a daily cap, and never more than the account can lose in one
  crash day without stopping the plan.

## Bear cases for the open leads

**#8, the model on weeknights 0–8 ET (+0.65¢):**
1. It was 1 positive cell out of 12. With that many cells, one positive result is roughly what luck alone would give.
2. Its 95% range includes zero.
3. Overnight books are thinner, so real fills may be worse than the minute snapshots suggest.

Test: Dec–Jun history, which it has never seen.

**#9, YES overbetting (BTC YES takers lose ~1.2¢ more than NO takers):**
1. A trend in BTC over the sample could favor one side. YES won 50.2% of BTC windows, so this is probably not the cause, but Dec–Jun will tell.
2. ETH and XRP don't show it, so it may not be a general rule.
3. Even if it's real, a maker buying NO gets about +0.1¢: the bias is roughly the size of the spread and adverse selection.

Test: Dec–Jun history, plus the queue-aware maker test (#13) restricted to the NO side.

**#23, selling the tails of the daily BTC market 6 hours before the close (+2.48c):**
1. It is selling insurance: about 98% of trades win a few cents and each loss costs ~95c. The 252
   days had no crash (corrected Dec 24: they had one, on Feb 5, which the rule missed by luck; see
   Candidates). One 5% move inside 6 hours would hit every strike on that side at once, so
   the backtest understates the worst day. Size it so a full one-sided loss on one day is survivable.
2. A calm stretch of BTC can make tail-selling look good (the variance risk premium). It held in
   10 of 11 months and in both halves, but a high-volatility regime could shrink or reverse it.
3. The prices are hourly snapshots. The next-hour check held and the books look deep, but only
   live fills prove it.
4. 26 ideas have been tried. At the strict 99.8% level the full sample still clears zero; the 2nd
   half alone just touches it (-0.08c). That is why it goes to paper trading, not money.

Test: 2 weeks of paper trades logged at 11am ET from the live order book, settled after 5pm.

## Blind-spot review (Oct 13, overnight)

| Blind spot | Why it mattered | Status |
|---|---|---|
| Speed was judged against slow price feeds (Coinbase/Kraken spot) | Kalshi moves about half of each BTC move *before* those feeds see it, so its bots watch something faster | Fixed: Binance futures are now recorded. Re-test in the morning report. |
| Fees were assumed, not checked | Maker results depend on them | Checked: these series use the standard fee type, where makers pay 0 and takers pay 0.07×P×(1−P) |
| The maker test posted blindly and never cancelled | Real makers quote around fair value and cancel when BTC moves | Partly fixed: queue-aware test (#13). Next: quote only when the bid is below fair value. |
| Depth at the best price was ignored | $20 orders might not fill at the quoted price | Checked: not a problem at our size (#12) |
| No acceptance criteria and no count of tries | With many tries, something looks good by luck | Fixed: the criteria above, and this log |
| Battlefield: BTC 15-min is Kalshi's most automated market | Edges are most likely where analysis beats speed (thinner or slower markets) | Open: worth a separate look if BTC stays dead |
| Kalshi's settlement index is a weighted median of several exchanges; we use 2–3 of them | Final-minute pricing depends on it | Open |
| Execution facts (queue priority, resting orders before the open, real latency) can't be measured without an account | The maker edge depends on them | Open: needs paper trading on Kalshi's demo exchange |

## Next (updated Dec 24)

The full, ranked list with context is in [`HANDOFF.md`](HANDOFF.md#open-leads-ranked).

1. Start the daily paper log (#23 with #28's coins, 11am ET), by hand or by switching on its
   scheduled task; apply the go/stop rules in Candidates.
2. #23's old sample again with BTC strikes around the 11am price, the version `paper_tails.py`
   trades, with the Feb 5 crash in it.
3. Can #23's big-move days be spotted at 11am? (An idea from #35's results: needs its own
   pre-registration.)
4. Maker (resting-order) version of #23, simulated with Kalshi's public trade history.
5. #13, the queue-aware maker test on the 15-minute markets, once the recorder has a day of data.
6. Retail-heavy venues (DraftKings Predictions, FanDuel Predicts, ForecastEx, Polymarket US):
   check listings and same-event price gaps, starting with manual price logging.
