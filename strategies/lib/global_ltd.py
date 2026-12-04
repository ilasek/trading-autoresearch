"""GLOBAL-POOL LOWER TAIL DEPENDENCE — the paired control for the within-market operator.

ONE NODE DIFFERENT FROM `strategies/lib/market_ltd.py`, AND THE NODE IS THE OPERATOR. The
estimator, the window, the overlap floor, the zero-pinning at tau <= 0, the quota cells, the
refresh schedule, K, the sleeve count and the pool fallback are all identical. The only
change is the leg each name's return is paired with: the GLOBAL equal-weight average of all
eligible printing names, instead of the leave-one-out average of the name's own
trailing-trading-calendar peer group.

WHY THIS IS A SCORE NODE AND NOT A CONSTRUCTION NODE. `learnings.md` (2026-11-06/07) says to
spend trials on scores rather than on construction nodes. The conditioning leg is part of
the definition of a dependence statistic -- a copula is a statement about a PAIR -- and
research `#557` treats the leg as the object under test. Measured at score level on 2026-12-04
(Block A, 72 validation month-ends, true listing regions, free): the within-market score
reads rank rho **+0.044** to an Asia (JP+HK) indicator and **-0.109** to a US one, while this
global-leg score reads **-0.440** and **+0.360**. The two scores agree at rank rho **+0.728**,
so this is a genuinely different book and not a relabelling, and the difference is exactly
the ~15-hour non-synchronous-close confound `learnings.md` (2026-12-01) puts on every
same-dated statistic on this panel: a Japanese name's return against a same-dated GLOBAL
average is measured against a leg that trades up to fifteen hours later, so its measured
dependence is mechanically weaker.

WHAT THIS CONTROL IS FOR. Trial `#63 rv_market_ltd_quota` finished at the 88th percentile of
its own region-matched null with skill +0.034, selection +0.060 and a NEGATIVE composition
term of -0.026. Attributing that to the dependence statistic rather than to the operator
needs the leg varied and nothing else. Pre-registered before this file existed
(`experiments/prereg-2026-12-04.md`, amendment 3): this book should show HIGHER skill and a
LOWER null percentile, because a US tilt paid against the whole pool over 2018-2023 while the
region-matched null replicates a book's region composition and so cannot be beaten by a
geography bet.

Nothing here is an argument that the global leg is a better score. It is the control that
says what the within-market one measured.
"""

from __future__ import annotations

import numpy as np
import pandas as pd
from scipy.stats import kendalltau

from strategies.lib.calendar_peers import calendar_peers, peer_quota_select

WINDOW = 252
MIN_OBS = 150
REFRESH = 3
K = 100
HOLD = 6
CELL_BINS = 3
MIN_NAMES = 50


def _ltd_from_tau(tau: float) -> float:
    if not np.isfinite(tau) or tau <= 0.0:
        return 0.0
    if tau >= 1.0:
        return 1.0
    return 2.0 ** (-1.0 / (2.0 * tau / (1.0 - tau)))


def global_ltd_scores(rets: pd.DataFrame, names, date: pd.Timestamp) -> pd.Series:
    """Clayton LTD of each name against the GLOBAL equal-weight eligible average, on the
    window ending `date`. The leg is leave-one-out for exact symmetry with the
    within-market version, where leaving the name out of its own market is required."""
    names = list(names)
    win = rets.loc[:date, names].iloc[-WINDOW:]
    if len(win) < MIN_OBS:
        return pd.Series(dtype=float)
    R = win.to_numpy(dtype=float)
    present = np.isfinite(R)
    filled = np.where(present, R, 0.0)
    s = filled.sum(axis=1)
    n = present.sum(axis=1)
    out: dict[str, float] = {}
    for j in range(R.shape[1]):
        cnt = n - present[:, j]
        with np.errstate(invalid="ignore", divide="ignore"):
            leg = np.where(cnt > 0, (s - filled[:, j]) / np.maximum(cnt, 1), np.nan)
        ok = present[:, j] & np.isfinite(leg) & (cnt > 0)
        if ok.sum() < MIN_OBS:
            continue
        out[names[j]] = _ltd_from_tau(kendalltau(R[ok, j], leg[ok]).statistic)
    return pd.Series(out, dtype=float)


def global_ltd_book(prices: pd.DataFrame, aux: dict, eligible=None, sign: float = 1.0,
                    k: int = K, hold: int = HOLD) -> pd.DataFrame:
    """Top-`k` GLOBAL-pool lower-tail-dependence names under the same (calendar peer x
    depth tercile) entry quota and the same overlapping monthly sleeves."""
    elig = (eligible if eligible is not None
            else pd.DataFrame(True, index=prices.index, columns=prices.columns))
    elig = elig.reindex(index=prices.index, columns=prices.columns).fillna(False).astype(bool)
    volume = aux["volume"].reindex(index=prices.index, columns=prices.columns)
    printed = volume.notna()
    rets = prices.pct_change(fill_method=None).where(printed & elig)
    depth = printed.cumsum().astype(float)
    px = prices.ffill()

    sleeves: dict[int, pd.Series] = {}
    formed: set[int] = set()
    rows: dict = {}
    cached: pd.Series | None = None
    seen = 0
    for date in prices.groupby(pd.Grouper(freq="ME")).tail(1).index:
        live = elig.loc[date].to_numpy() & prices.loc[date].notna().to_numpy()
        names = prices.columns[live]
        if len(names) < MIN_NAMES:
            continue
        if sleeves:
            ok = set(names)
            sleeves = {s: sh[[n in ok for n in sh.index]] for s, sh in sleeves.items()}
            sleeves = {s: sh for s, sh in sleeves.items() if len(sh)}
        p = px.loc[date]
        vals = {s: float((sh * p.reindex(sh.index)).fillna(0.0).sum())
                for s, sh in sleeves.items()}
        value = float(sum(vals.values()))

        groups = calendar_peers(volume, date, names).dropna()
        picked = None
        if len(groups) >= MIN_NAMES:
            if cached is None or seen % REFRESH == 0:
                cached = global_ltd_scores(rets, groups.index, date)
            seen += 1
            sc = (cached.reindex(groups.index) * sign).dropna()
            if len(sc) >= MIN_NAMES:
                g2 = groups.reindex(sc.index)
                cv = depth.loc[date].reindex(sc.index)
                try:
                    bins = pd.qcut(cv.rank(method="first"), CELL_BINS, labels=False)
                except ValueError:
                    bins = pd.Series(0, index=cv.index)
                cell = g2.astype(str) + "|" + bins.fillna(0).astype(int).astype(str)
                cand = peer_quota_select(sc, cell, k)
                if len(cand) >= 20:
                    picked = cand

        if picked is None:
            if value == 0.0:
                rows[date] = pd.Series(1.0 / len(names), index=names)
            continue

        sleeve = (date.year * 12 + date.month - 1) % hold
        if value == 0.0:
            target = 1.0
        elif sleeve not in formed:
            target = value / hold
            sleeves = {s: sh * ((value - target) / value) for s, sh in sleeves.items()}
        else:
            target = vals.get(sleeve, 0.0)

        pp = p.reindex(picked)
        pp = pp[pp > 0].dropna()
        if len(pp) < 20 or target <= 0:
            continue
        sleeves[sleeve] = (target / len(pp)) / pp
        formed.add(sleeve)

        held = pd.Series(0.0, index=prices.columns, dtype=float)
        for sh in sleeves.values():
            held = held.add((sh * p.reindex(sh.index)).reindex(prices.columns).fillna(0.0),
                            fill_value=0.0)
        total = float(held.sum())
        if total > 0:
            rows[date] = held[held > 1e-12] / total

    if not rows:
        return pd.DataFrame(index=prices.index[:0], columns=prices.columns)
    return pd.DataFrame(rows).T.reindex(columns=prices.columns).fillna(0.0).sort_index()
