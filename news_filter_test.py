"""#36: on big-news days (Fed decisions, CPI), are BTC's tails cheap instead of rich?

#23 sells the tails of the daily 5pm BTC market at 11am ET. If it loses on scheduled news
days, skipping about 20 days a year would cut its crash risk at little cost.
  Fed  the day of the FOMC statement (2:00pm ET, inside the 11am-5pm holding period).
  CPI  the day of the BLS release (8:30am ET, before the 11am entry).
Official dates, read on Dec 24, 2026: federalreserve.gov/monetarypolicy/fomccalendars.htm,
bls.gov/bls/news-release/cpi.htm and bls.gov/schedule/2026/home.htm (the two BLS pages agree).
Trades: #23's rule unchanged, BTC only, 6 h quote, after the fee. Days: the old sample
(Dec 12, 2025 to Oct 13, 2026) plus #35's window (Oct 16 to Dec 23, 2026).
Pass = adopt the filter, only if all three hold (written before running):
  1. the news days average below zero;
  2. news days minus the other days: the whole 95% range is below zero (days resampled whole);
  3. that difference is negative in the old sample and in #35's window separately.
Otherwise there is no filter. Even a pass would be a hint, not proof: the news days hold far
fewer than the log's 1,000 trades, so the filter would be judged again on the paper ledger.
Run: python news_filter_test.py          (needs forward_test.py's download)
     python news_filter_test.py power    (what this few news days can show; prints no result)
"""
import sys

import numpy as np
import pandas as pd

import forward_test as f

FED = ("2026-01-28", "2026-03-18", "2026-04-29", "2026-06-17", "2026-07-29", "2026-09-16", "2026-10-28", "2026-12-09")
CPI = ("2025-12-18", "2026-01-13", "2026-02-13", "2026-03-11", "2026-04-10", "2026-05-12", "2026-06-10", "2026-07-14",
       "2026-08-12", "2026-09-11", "2026-10-14", "2026-11-10", "2026-12-10")
NEWS = FED + CPI
avg = lambda d: d[0].sum() / d[1].sum()


def decide(old_news, old_rest, new_news, new_rest, reps=20000):
    """The pre-registered rule. Each argument: (P&L per day, trades per day)."""
    join = lambda a, b: (np.concatenate([a[0], b[0]]), np.concatenate([a[1], b[1]]))
    news, rest = join(old_news, new_news), join(old_rest, new_rest)
    diff = f.boots(*news, reps) - f.boots(*rest, reps)
    ok = (avg(news) < 0 and np.percentile(diff, 97.5) < 0 and avg(old_news) < avg(old_rest) and avg(new_news) < avg(new_rest))
    return ok, avg(news) - avg(rest), diff


def split(t):
    news = t.day.isin(NEWS)
    return t[news], t[~news]


def power(sims=1000):
    """Random old days stand in for the news days, so nothing about the real ones is shown."""
    m, c = f.old_samples()
    t = f.rule(m[m.series == "KXBTCD"], c)
    s, n = f.by_day(t)
    old_news = len(set(t.day) & set(NEWS))
    new_news, window = sum(f.FIRST.isoformat() <= d <= f.LAST.isoformat() for d in NEWS), (f.LAST - f.FIRST).days + 1
    print(f"News days: {old_news} with BTC trades in the old sample, {new_news} in #35's window; "
          f"about {(old_news + new_news) * n.mean():.0f} trades")
    for edge in (0.0248, 0.0, -0.025, -0.05, -0.075):
        hits, diffs = 0, []
        for _ in range(sims):
            o, w = f.rng.permutation(len(s)), f.rng.integers(0, len(s), window)
            move = lambda i: (s[i] + (edge - 0.0248) * n[i], n[i])
            same = lambda i: (s[i], n[i])
            ok, d, _ = decide(move(o[:old_news]), same(o[old_news:]), move(w[:new_news]), same(w[new_news:]), 500)
            hits += ok
            diffs.append(d)
        print(f"  if news days truly average {edge * 100:+.1f}c: the filter is adopted {hits / sims:.0%} of the time "
              f"(the measured difference has a standard error of {np.std(diffs) * 100:.1f}c)")


def report():
    om, oc = f.old_samples()
    nm, nc, _ = f.forward_sample(f.ro(f.DB))
    old, new = f.rule(om, oc), f.rule(nm, nc)
    btc = lambda t: t[t.series == "KXBTCD"]
    both = pd.concat([old, new])
    print(f"#36 news-day filter: {len(FED)} Fed days, {len(CPI)} CPI days on the official calendars, Dec 2025 to Dec 2026\n")
    for name, t in (("BTC, both samples", btc(both)), ("BTC, old sample", btc(old)), ("BTC, #35's window", btc(new)),
                    ("five coins, both samples", both)):
        news, rest = split(t)
        print(name)
        print(f.line(news, "news days"))
        print(f.line(rest, "all other days"))
        d = f.boots(*f.by_day(news)) - f.boots(*f.by_day(rest))
        print(f"  {'news minus other':26s} {(news.pnl.mean() - rest.pnl.mean()) * 100:+.2f}c {f.span(d)}")
    print("BTC, by kind of news")
    print(f.line(btc(both)[btc(both).day.isin(FED)], "Fed decision days"))
    print(f.line(btc(both)[btc(both).day.isin(CPI)], "CPI days"))

    (on, orest), (nn, nrest) = split(btc(old)), split(btc(new))
    ok, d, diff = decide(f.by_day(on), f.by_day(orest), f.by_day(nn), f.by_day(nrest))
    print(f"\nVerdict by the pre-registered rule: {'ADOPT THE FILTER' if ok else 'NO FILTER'}")

    q = pd.concat([f.quoted(om[om.series == "KXBTCD"], oc), f.quoted(nm[nm.series == "KXBTCD"], nc)])
    print("\nCheap or rich? BTC tails (the side priced under 20c), average price vs how often it paid")
    q["longshot"] = np.where(q.mid < 0.5, q.mid, 1 - q.mid)
    q["paid"] = np.where(q.mid < 0.5, q.won_yes, 1 - q.won_yes)
    for name, g in (("news days", q[q.day.isin(NEWS)]), ("all other days", q[~q.day.isin(NEWS)])):
        g = g[g.longshot < 0.20]
        print(f"  {name:16s} {len(g):5,d} tails priced {g.longshot.mean() * 100:.1f}c, paid {g.paid.mean() * 100:.1f}% of the time")
    old_days = [d for d in sorted(set(btc(old).day)) if d <= "2026-10-12"]  # the old minute prices end on Oct 13
    move = pd.concat([f.btc_moves(f.ro(f.DB_PATH), old_days), f.btc_moves(f.ro(f.DB), sorted(set(btc(new).day)))])
    size = move.move.abs()
    for name, days in (("Fed days", FED), ("CPI days", CPI)):
        print(f"  BTC's 11am-5pm move, {name}: median {size[size.index.isin(days)].median():.2f}%")
    print(f"  BTC's 11am-5pm move, other days: median {size[~size.index.isin(NEWS)].median():.2f}%")
    b = btc(both)
    b = b[b.day.isin(NEWS)].groupby("day").agg(pnl=("pnl", "sum"), trades=("pnl", "size"), lost=("won", lambda w: int((w == 0).sum())))
    b.insert(0, "news", ["Fed" if d in FED else "CPI" for d in b.index])
    print("\nEach news day (BTC)\n    " + b.join(move.move).round(2).to_string().replace("\n", "\n    "))


if __name__ == "__main__":
    power() if sys.argv[1:2] == ["power"] else report()
