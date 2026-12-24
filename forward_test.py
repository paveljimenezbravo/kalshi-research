"""#35: forward test of #23 (BTC) and #28 (ETH, SOL, XRP, DOGE) on days the rule has never seen.

The daily paper log was never started, so every 5pm ET event from Oct 16, 2026 on is unseen
data. The rule is frozen as of commit 491efab; nothing here is re-tuned:
  Window   the 69 event days Oct 16 to Dec 23, 2026, all five coins.
  Strikes  BTC: $500 multiples within 5% of Coinbase's price 20 h before the close (#23).
           The others: the 14 closest to the previous day's settlement, within 4% (#28).
  Trade    6 h before the close (11am ET) at Kalshi's hourly quote, at most 2 h old: buy NO at
           1 - the YES bid when the YES mid is under 20c, YES at the ask when it is over 80c.
           Fee 0.07 x P x (1 - P). Hold to the 5pm settlement.
Verdict, written before any price after Oct 15 was downloaded. All five coins pooled, one
contract per signal, ranges resample whole days:
  STOP          the average is below zero with at least 300 trades (the existing stop rule).
  PASS          at least 1,000 trades, and more than +0.5c with a 95% range above zero, both
                at the 6 h quote and at the next hour's (the existing go rule plus #28's check).
  INCONCLUSIVE  anything else.
Data: data\\forward35.sqlite. #23's and #28's own databases are only read, never written.
Run: python forward_test.py          (download what's missing, then the report)
     python forward_test.py report   (the report only)
     python forward_test.py check    (the same code on the old samples: must match the log)
     python forward_test.py power    (what 69 days can and can't show, from the old samples)
"""
import sqlite3
import sys
from datetime import date, datetime, timedelta, timezone

import numpy as np
import pandas as pd

import alt_daily_test as alt
from btc_daily_fetch import BAND, DB as BTC_DB, STEP, btc_at, event_markets
from config import DB_PATH, HOME
from fetch_data import Pacer, btc_prices, ts

DB = HOME / "data" / "forward35.sqlite"
TRADES_CSV = HOME / "logs" / "forward35_trades.csv"
FIRST, LAST = date(2026, 10, 16), date(2026, 12, 23)
STOP_TRADES, GO_TRADES, BAR = 300, 1000, 0.005
BIG = 0.02    # a big BTC move from 11am to 5pm ET: the top 5% of days in the old sample
SCHEMA = alt.SCHEMA + """
CREATE TABLE IF NOT EXISTS btc_1m (ts INTEGER PRIMARY KEY, open REAL, high REAL, low REAL, close REAL, volume REAL);
CREATE TABLE IF NOT EXISTS btc_refs (event TEXT PRIMARY KEY, ref20 REAL, ref6 REAL);
"""
rng = np.random.default_rng(35)


# ---- download ------------------------------------------------------------------------------

def list_btc(con, pacer, first, last):
    """#23's strikes for each day, as in btc_daily_fetch.py. Also keeps the strikes within 5% of the
    11am price, which is what paper_tails.py uses, to compare the two choices."""
    d = first
    while d <= last:
        event = f"KXBTCD-{d:%y%b%d}17".upper()
        if not con.execute("SELECT 1 FROM events WHERE event=?", (event,)).fetchone():
            source, ms = event_markets(pacer, event)
            close, value = None, None
            if ms:
                close = ts(ms[0]["close_time"])
                try:
                    value = float(str(ms[0].get("expiration_value") or "").replace(",", ""))
                except ValueError:  # Kalshi sometimes puts text here; it's only kept for a sanity check
                    pass
                refs = btc_at(con, close - 20 * 3600), btc_at(con, close - 6 * 3600 - 60)
                rows = []
                for m in ms:
                    k = round(m.get("floor_strike") or 0)
                    if m.get("result") in ("yes", "no") and k % STEP == 0 and min(abs(k / r - 1) for r in refs) <= BAND:
                        rows.append((m["ticker"], event, "KXBTCD", close, float(m["floor_strike"]), m["result"], source))
                con.executemany("INSERT OR IGNORE INTO markets (ticker, event, series, close_ts, strike, result, source) "
                                "VALUES (?,?,?,?,?,?,?)", rows)
                con.execute("INSERT OR REPLACE INTO btc_refs VALUES (?,?,?)", (event, *refs))
            con.execute("INSERT OR REPLACE INTO events VALUES (?,?,?,?,?)", (event, "KXBTCD", d.isoformat(), close, value))
            con.commit()
        d += timedelta(days=1)
    print(f"  KXBTCD: {con.execute('SELECT COUNT(*) FROM btc_refs').fetchone()[0]} days listed", flush=True)


def download(con):
    kalshi = Pacer(12)
    btc_prices(con, Pacer(6), int(datetime(2026, 10, 15, tzinfo=timezone.utc).timestamp()))
    list_btc(con, kalshi, FIRST, LAST)
    alt.FIRST_DAY = FIRST - timedelta(days=1)  # one day earlier, for the first day's reference price
    alt.download(con, kalshi)                  # #28's own code: its strikes, then hourly quotes for all five coins


# ---- the rule ------------------------------------------------------------------------------

def ro(path):
    return sqlite3.connect(f"file:{path.as_posix()}?mode=ro", uri=True)


def load(con):
    m = pd.read_sql("SELECT * FROM markets WHERE candles_done = 1", con)
    m["series"] = m.event.str.split("-").str[0]
    m["day"] = pd.to_datetime(m.close_ts, unit="s").dt.strftime("%Y-%m-%d")
    return m, pd.read_sql("SELECT * FROM candles WHERE bid IS NOT NULL AND ask IS NOT NULL", con).sort_values("ts")


def quoted(m, c, delay=0):
    """Each market's quote 6 h before the close (plus delay): the same lines as btc_daily_test.py / alt_daily_test.py."""
    x = m.assign(t=m.close_ts - 6 * 3600 + delay)
    q = pd.merge_asof(x.sort_values("t"), c.rename(columns={"ts": "tq"}), left_on="t", right_on="tq",
                      by="ticker", direction="backward")
    q = q[(q.t - q.tq <= 7200) & (q.bid > 0) & (q.ask < 1)].copy()
    q["won_yes"] = (q.result == "yes").astype(float)
    q["mid"] = (q.bid + q.ask) / 2
    return q


def rule(m, c, delay=0):
    q = quoted(m, c, delay)
    t = pd.concat([q[q.mid < 0.20].assign(side="NO", price=lambda z: 1 - z.bid, won=lambda z: 1 - z.won_yes),
                   q[q.mid > 0.80].assign(side="YES", price=lambda z: z.ask, won=lambda z: z.won_yes)])
    t["pnl"] = t.won - t.price - alt.fee(t.price)
    return t


def old_samples():
    """#23's and #28's markets and quotes, pooled (nothing after Oct 15, 2026)."""
    (mb, cb), (ma, ca) = load(ro(BTC_DB)), load(ro(alt.DB))
    return pd.concat([mb, ma]), pd.concat([cb, ca]).sort_values("ts")


def forward_sample(con):
    """The window's markets with the frozen strikes, the quotes, and BTC's strikes chosen at 11am instead."""
    m, c = load(con)
    m = m[(m.day >= FIRST.isoformat()) & (m.day <= LAST.isoformat())]
    b = m[m.series == "KXBTCD"].merge(pd.read_sql("SELECT * FROM btc_refs", con), on="event")
    near = lambda ref: b[(b.strike.round() / ref - 1).abs() <= BAND].drop(columns=["ref20", "ref6"])
    return pd.concat([near(b.ref20), m[m.series != "KXBTCD"]]), c, near(b.ref6)


# ---- statistics ----------------------------------------------------------------------------

def by_day(t):
    g = t.groupby("day").pnl.agg(["sum", "count"])
    return g["sum"].to_numpy(), g["count"].to_numpy()


def boots(s, n, reps=20000):
    """Average per trade in `reps` resamples of whole days (s: P&L per day, n: trades per day)."""
    idx = rng.integers(0, len(s), (reps, len(s)))
    return s[idx].sum(1) / n[idx].sum(1)


def span(b, level=95.0):
    lo, hi = np.percentile(b, [(100 - level) / 2, (100 + level) / 2]) * 100
    return f"[{lo:+.2f}, {hi:+.2f}]"


def line(t, label):
    if t.day.nunique() < 5:
        return f"  {label:26s} {len(t)} trades on {t.day.nunique()} days"
    return (f"  {label:26s} {len(t):5,d} trades on {t.day.nunique():3d} days, won {t.won.mean():.1%} at "
            f"{t.price.mean():.3f}: {t.pnl.mean() * 100:+.2f}c {span(boots(*by_day(t)))}")


def verdict(s6, n6, s5, n5, reps=20000):
    """The pre-registered rule, from daily P&L and trade counts at the 6 h quote and an hour later."""
    avg, trades = s6.sum() / n6.sum(), n6.sum()
    if avg < 0 and trades >= STOP_TRADES:
        return "STOP"
    ok = all(s.sum() / n.sum() > BAR and np.percentile(boots(s, n, reps), 2.5) > 0 for s, n in ((s6, n6), (s5, n5)))
    return "PASS" if ok and trades >= GO_TRADES else "INCONCLUSIVE"


def btc_moves(con, days):
    """BTC's move from 11am to 5pm ET in %, and the furthest it went either way in between (Coinbase minutes)."""
    p = pd.read_sql("SELECT ts, close FROM btc_1m ORDER BY ts", con).set_index("ts").close
    out = {}
    for d in days:
        close = int(pd.Timestamp(f"{d} 17:00", tz="America/New_York").timestamp())
        w = p.loc[close - 6 * 3600 - 60:close - 60]
        out[d] = [(w.iloc[-1] / w.iloc[0] - 1) * 100, (w.max() / w.iloc[0] - 1) * 100, (w.min() / w.iloc[0] - 1) * 100]
    return pd.DataFrame.from_dict(out, orient="index", columns=["move", "high", "low"])


# ---- reports -------------------------------------------------------------------------------

def check():
    m, c = old_samples()
    print("The same code on the old samples, against the numbers in RESEARCH_LOG.md:")
    for name, sub, logged in (("#23 BTC", m[m.series == "KXBTCD"], ((1847, 2.48), (None, 2.78))),  # 2.78: "5 h" in the log
                              ("#28 other coins", m[m.series != "KXBTCD"], ((None, 1.12), (None, 1.59)))):
        for label, delay, (n, avg) in (("6 h", 0, logged[0]), ("next hour", 3600, logged[1])):
            t = rule(sub, c, delay)
            ok = abs(t.pnl.mean() * 100 - avg) < 0.006 and n in (None, len(t))
            print(f"  {name:16s} {label:9s} {len(t):5,d} trades, {t.pnl.mean() * 100:+.2f}c (logged {avg:+.2f}c) "
                  f"{'match' if ok else 'MISMATCH'}")
    print(line(rule(m, c), "five coins pooled, 6 h"))
    print(line(rule(m, c, 3600), "five coins pooled, +1 h"))


def power(sims=2000):
    m, c = old_samples()
    six, nxt = rule(m, c), rule(m, c, 3600)
    days = sorted(set(six[six.series == "KXBTCD"].day))
    table = lambda t: t.groupby("day").pnl.agg(["sum", "count"]).reindex(days).fillna(0).to_numpy().T
    (s6, n6), (s5, n5) = table(six), table(nxt)
    avg6, avg5, window = s6.sum() / n6.sum(), s5.sum() / n5.sum(), (LAST - FIRST).days + 1
    print(f"Old sample, days with BTC trades: {len(days)} days, {n6.sum():,.0f} trades, {avg6 * 100:+.2f}c pooled")
    pick = rng.integers(0, len(days), (sims, window))
    trades = n6[pick].sum(1)
    se = (s6[pick].sum(1) / trades).std() * 100
    print(f"{window} days: about {trades.mean():,.0f} trades ({np.mean(trades >= GO_TRADES):.0%} chance of at least "
          f"{GO_TRADES:,}); the average has a standard error of {se:.2f}c, so its 95% range is about +/-{1.96 * se:.1f}c")
    for label, share in (("the full backtest edge", 1), ("half of it", 0.5), ("no edge", 0)):
        a6, a5 = s6 + (share - 1) * avg6 * n6, s5 + (share - 1) * avg5 * n5
        v = [verdict(a6[i], n6[i], a5[i], n5[i], 1000) for i in pick]
        enough = [(a6[i].sum() / n6[i].sum() > BAR) and np.percentile(boots(a6[i], n6[i], 1000), 2.5) > 0 for i in pick]
        print(f"  if the truth is {label:22s} ({share * avg6 * 100:+.2f}c): stop {v.count('STOP') / sims:.0%}, inconclusive "
              f"{v.count('INCONCLUSIVE') / sims:.0%}, pass {v.count('PASS') / sims:.0%} "
              f"(6 h range above zero, ignoring the trade count: {np.mean(enough):.0%})")


def report(con):
    m, c, paper_btc = forward_sample(con)
    six, nxt = rule(m, c), rule(m, c, 3600)
    om, oc = old_samples()
    old = rule(om, oc)
    window = [(FIRST + timedelta(days=i)).isoformat() for i in range((LAST - FIRST).days + 1)]
    print(f"\n#35 forward test, {FIRST} to {LAST}: {len(m):,} markets on {m.day.nunique()} of {len(window)} days")
    for s in (("KXBTCD",) + alt.SERIES):
        missing = sorted(set(window) - set(m[m.series == s].day))
        print(f"  {s:8s} {len(m[m.series == s]):5,d} markets" + (f", no markets on: {', '.join(missing)}" if missing else ""))

    b6, b5 = boots(*by_day(six)), boots(*by_day(nxt))
    print(f"\nHEADLINE, five coins pooled\n{line(six, '6 h quote')}, 99.8% {span(b6, 99.8)}")
    print(f"{line(nxt, 'next hour (check)')}, 99.8% {span(b5, 99.8)}")
    print(f"  Verdict by the pre-registered rule: {verdict(*by_day(six), *by_day(nxt))}")

    print("\nBy coin (6 h), with the old sample below each")
    for s in ("KXBTCD",) + alt.SERIES:
        print(line(six[six.series == s], s))
        print(line(old[old.series == s], "  old sample"))
    print(line(six[six.series != "KXBTCD"], "four other coins (#28)"))
    print("\nBy side")
    for side, name in (("NO", "NO on longshots"), ("YES", "YES on favourites")):
        print(line(six[six.side == side], name))
        print(line(old[old.side == side], "  old sample"))
    print("\nBy month")
    for month, g in six.groupby(six.day.str[:7]):
        print(line(g, month))

    print("\nAgainst the backtest")
    print(line(old, "old sample, five coins"))
    ob = boots(*by_day(old))
    print(f"  forward minus backtest: {(six.pnl.mean() - old.pnl.mean()) * 100:+.2f}c {span(b6 - ob)}")
    bins = [0, 0.05, 0.10, 0.20, 0.80, 0.90, 0.95, 1.0]
    cal = lambda q: q.groupby(pd.cut(q.mid, bins), observed=True).agg(n=("won_yes", "size"), price=("mid", "mean"), won=("won_yes", "mean"))
    print("  calibration, YES mid -> how often YES won (forward | old sample):")
    print("    " + cal(quoted(m, c)).join(cal(quoted(om, oc)), rsuffix="_old").round(3).to_string().replace("\n", "\n    "))

    day = lambda t: t.groupby("day").agg(pnl=("pnl", "sum"), trades=("pnl", "size"), lost=("won", lambda w: int((w == 0).sum())))
    d = day(six).join(btc_moves(con, window))
    od = day(old)
    od = od.join(btc_moves(ro(DB_PATH), [x for x in od.index if x <= "2026-10-12"]))
    cum = d.pnl.cumsum()
    print(f"\nDays: {np.mean(d.pnl > 0):.0%} profitable (old sample {np.mean(od.pnl > 0):.0%}); total {d.pnl.sum():+.2f} per "
          f"one-contract-per-signal set; deepest drawdown {(cum - cum.cummax().clip(lower=0)).min():+.2f}. Worst days:")
    print("    " + d.sort_values("pnl").head(8).round(2).to_string().replace("\n", "\n    "))

    print(f"\nBig BTC moves (at least {BIG:.0%} between 11am and 5pm ET)")
    for name, x, t in (("forward", d, six), ("old sample", od, old)):
        big = x[x.move.abs() >= BIG * 100]
        g, r = t[t.day.isin(big.index)], t[t.day.isin(x.index[x.move.notna()]) & ~t.day.isin(big.index)]
        print(f"  {name}: {len(big)} of {x.move.notna().sum()} days, biggest {x.move.loc[x.move.abs().idxmax()]:+.2f}% on "
              f"{x.move.abs().idxmax()}")
        if len(g):
            print(f"    on those days {len(g)} trades, {np.mean(g.won == 0):.0%} lost, {g.pnl.mean() * 100:+.2f}c each, {g.pnl.sum():+.2f} "
                  f"in total; all other days {r.pnl.mean() * 100:+.2f}c each, {r.pnl.sum():+.2f} in total")
    print("    " + d[d.move.abs() >= BIG * 100].sort_values("move").round(2).to_string().replace("\n", "\n    "))

    print("\nBTC strikes chosen around the 11am price, as paper_tails.py does (not part of the verdict)")
    print(line(six[six.series == "KXBTCD"], "frozen rule (20 h price)"))
    print(line(rule(paper_btc, c), "paper version (11am price)"))

    cols = ["day", "series", "ticker", "strike", "side", "bid", "ask", "price", "result", "won", "pnl"]
    six.sort_values(["day", "series", "strike"])[cols].to_csv(TRADES_CSV, index=False)
    print(f"\nTrade list: {TRADES_CSV}")


def main():
    mode = (sys.argv[1:2] or ["all"])[0]
    if mode in ("check", "power"):
        return check() if mode == "check" else power()
    con = sqlite3.connect(DB, timeout=300)
    con.executescript(SCHEMA)
    if mode != "report":
        download(con)
    report(con)


if __name__ == "__main__":
    main()
