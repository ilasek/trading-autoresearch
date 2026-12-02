"""Garman-Klass low volatility on a quota that also matches the benchmark's geography.

ONE NODE CHANGED, AND THE PARENT ASKED FOR IT. This file is
`pt_lowvol_gk_typequota` with the quota cells widened from (instrument type) to
(trailing-trading-calendar peer group x instrument type). Score, window, quarterly
grid, K, the coverage rule, the minimum-name rule and equal weighting are
byte-identical. The parent's own docstring pre-committed this trial and it was
never run:

    "(iii) The quota is allotted on type only, so the book's GEOGRAPHY is still
     chosen by the score ... Fixing it would need the peer quota too, and that is
     the second trial."

WHY NOW, AND WHY IT IS NOT A RE-TEST OF A REFUTED IDEA. Tonight's free block A
re-ran the 2026-12-01 three-term fit of `null_median - pool` on **all 54** recorded
v3 books rather than the 24 chosen for their residuals (the handover's own idea
(ii)). It confirms:

    null_median - pool = +0.0026 - 0.01144*turn + 0.43429*d_us + 0.27044*d_etf
    R2 0.897, residual sd 0.0251, all |t| >= 7.5, n = 54

The handover's ETF coefficient (+0.414) was inflated 1.5x by its selected sample;
turnover and US-stock transport. The census that follows names the largest
re-attribution on the board, and it is **not** one of the three books the handover
listed: this file's parent carries a composition term of **-0.114 of skill**
(d_us **-0.261**, d_etf -0.000), so its recorded -0.036 is composition-free
**+0.078**, which would be fourth on a board of 54.

Low volatility is refuted in this lab many times over. Every one of those
measurements was taken on a book carrying an unmeasured region bet now quantified
at -0.114 of skill -- larger than the whole spread between the board lead and the
median trial. This is the first measurement of the object with that confound
removed, and `CLAUDE.md`'s requirement is a specific stated reason: that is the
reason, and it is a number rather than a hope.

MEASURED HOLDINGS-ONLY BEFORE THE RUN (free block E, the same 24 validation
rebalance rows for both arms, no return scored):

    book                             US-stock       ETF        pos   name turn
    parent  ..._typequota             -0.2614     -0.0004     100.0    2.18x/yr
    THIS    ..._peertypequota         +0.0007     -0.0004      99.9    2.07x/yr

The region axis lands on the pool at the fourth decimal, the type axis was already
matched and stays matched, breadth moves 0.1 of a name and name churn goes very
slightly DOWN, so this is a composition change with no turnover penalty to
confound it.

PRE-REGISTERED, BOTH PARTS, BEFORE THE RUN.
 (i) **d(gap) = +0.1138** from the all-54 refit on the composition change above
     (0.43429*(+0.2621) + 0.27044*(+0.0000)), so with the parent's selection at
     +0.086 this book is predicted to score about **+0.078** of validation skill
     against the parent's -0.036. The engine-counted turnover term is not knowable
     holdings-only; name churn fell, so it should be small and positive, and it is
     read at the same time as the result and disclosed.
 (ii) **Selection is retained to within 0.03**, and the direction is pre-signed:
     a small POSITIVE move, following arm 1 of tonight's set, which missed the
     same band at +0.036 on a 19pp swap while arm 2 landed it at 0.001 on a 7pp
     swap. A ~26pp swap is the tie-breaker between those two readings.
 **Falsified by**: skill not rising, or selection moving by more than 0.06.

WHAT THIS DOES NOT CLAIM. No low-volatility premium. If it scores well, that is a
composition correction to one recorded number; the risk-axis refutations rest on
their own evidence and `learnings.md`'s "Sharpe is flat in beta on this panel" is
untouched by a quota change. Three further riders, all of which survive the
change. (i) The parent is a quarterly book: 24 rebalance rows over validation, and
2026-10-27/28's phase-lottery finding says a coarse grid is a draw as well as a
schedule -- this arm shares the parent's phase exactly, so the pair is matched on
it, but neither arm's level is protected from it. (ii) A low-volatility book runs
at roughly 0.7x the pool's volatility, and trial #1 closed the de-risking
construction; nothing here re-opens it, and skill is scale-free. (iii) The peer
quota is 0.94-0.96 pure against the true listing region, so a residual geography
bet survives neutralisation; the region-matched null is the gate that prices it,
and this book will be read at its percentile as well as its skill.
Scout track: no champion comparison, so no holdout look and no forced stop.
"""

from __future__ import annotations

import pandas as pd

from engine import data
from strategies.lib import features as F
from strategies.lib.calendar_peers import calendar_peers, peer_quota_select

STRATEGY = {
    "name": "pt_lowvol_gk_peertypequota",
    "family": "price-trend",
    "track": "scout",
    "hypothesis": (
        "Widening pt_lowvol_gk_typequota's quota cells from (instrument type) to "
        "(trailing-trading-calendar peer group x instrument type), every other node "
        "byte-identical, RAISES validation skill from -0.036 to about +0.078 while leaving "
        "its selection term (skill minus the gap between its own null's median and the "
        "pool) within 0.03 of +0.086; because the parent's book is 26.1pp US-stock "
        "UNDERweight against the eligible pool and tonight's refit of the composition model "
        "on all 54 recorded books -- null_median - pool = +0.0026 - 0.01144*turn + 0.43429*"
        "d_us + 0.27044*d_etf, R2 0.897, residual sd 0.0251 -- prices that tilt at -0.114 "
        "of skill, the largest re-attribution available on the board. Measured holdings-only "
        "before the run, the change moves US-stock -0.2614 to +0.0007 with the already-matched "
        "ETF axis unchanged, at 100.0 to 99.9 positions and name churn falling 2.18x to 2.07x "
        "a year. This is the trial the parent's own docstring pre-committed and never ran; it "
        "is a measurement correction to a recorded number and claims no low-volatility premium."    ),
}

VOL_WINDOW = 252
TOP_N = 100
MIN_NAMES = 150
MIN_COVERAGE = 0.8


def generate_weights(prices: pd.DataFrame, aux: dict, eligible: pd.DataFrame = None) -> pd.DataFrame:
    rebalance_dates = prices.groupby(pd.Grouper(freq="QE")).tail(1).index

    if eligible is None:
        eligible = pd.DataFrame(True, index=prices.index, columns=prices.columns)
    elig = eligible.reindex(index=prices.index, columns=prices.columns).fillna(False)
    kinds = data.instrument_types("pit")

    vol = F.garman_klass_vol(aux["open"], aux["high"], aux["low"], prices, window=VOL_WINDOW)
    covered = prices.notna().rolling(VOL_WINDOW, min_periods=1).mean()

    rows = {}
    for dt in rebalance_dates:
        if dt not in vol.index:
            continue
        v = vol.loc[dt].where(elig.loc[dt] & (covered.loc[dt] > MIN_COVERAGE))
        v = v[v > 0].dropna()
        if len(v) < MIN_NAMES:
            continue
        # Lowest volatility, allotted across instrument-type cells in proportion to each
        # type's share of the scorable set. `peer_quota_select` takes the HIGHEST scores,
        # so the score handed to it is the negated volatility.
        peers = calendar_peers(aux["volume"], dt, v.index)
        cells = (pd.Series([str(kinds.get(n, "stock")) for n in v.index], index=v.index)
                 + "|" + peers.reindex(v.index).fillna("na").astype(str))
        picked = peer_quota_select(-v, cells, min(TOP_N, len(v)))
        if len(picked) < 20:
            continue
        w = pd.Series(0.0, index=prices.columns)
        w[picked] = 1.0 / len(picked)
        rows[dt] = w

    if not rows:
        return pd.DataFrame(0.0, index=prices.index[:1], columns=prices.columns)
    return pd.DataFrame(rows).T.sort_index()
