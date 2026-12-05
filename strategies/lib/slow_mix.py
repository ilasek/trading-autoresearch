"""A rank MIX of SLOW, CHEAP legs, in six overlapping sleeves.

THE CORNER THIS OCCUPIES. `portfolio-learning` has seven recorded v3 trials and
every one of them carries a FAST leg: train churn 4.6-5.3x, validation churn
11.7-13.6x, train skill -0.089 to -0.144, and `learnings.md` (2026-11-27) prices
charged turnover board-wide at **+111 bps of Sharpe per 1x** on a fit with
R2 0.974. Those books clear the null gate (95th-100th percentile) and fail the
TRAIN gate, and 2026-11-27 explains why the two gates disagree: the
random-selection null inherits the candidate's own schedule, so it pays the same
bill, which makes `selection` a PRE-COST statistic and the objective a NET one.
The un-occupied corner is therefore a composite in which EVERY leg is slow enough
to be held in sleeves, so the book pays ~0.005 of bill instead of ~0.13.

THE LEGS, AND WHY THESE. Three legs in the v3 record have POSITIVE recorded train
skill, live in different families, and are individually cheap:

    leg                                     train skill   train turn   trial
    old half, months -120..-61                 +0.057        1.32x      #58
    falling share-turnover trend (>=24m)       +0.042        1.07x      #19

`learnings.md` (2026-10-28/29) records the turnover trend's rank rho to the old
half as **-0.164** -- negative, not merely small -- and records the trend leg as
"price-free by construction", so the 2026-10-22 back-adjustment contaminant in
stored price LEVELS cannot enter it. Both legs are measured negation-invariant in
their own entries (the trend leg -0.075 negated against +0.050; the old half's
+0.027 against -0.070 on its anniversary sibling).

WHAT ARGUES AGAINST IT. (i) `learnings.md` (2026-11-26) closed the ALLOCATION axis
and measured LEG COUNT to be inert at a fixed fast share, so a second leg is not
expected to add through breadth; the claim here is specifically about the BILL, not
about breadth. (ii) Neither leg clears the null gate alone on validation -- the
trend leg sat at the 55th and 66th percentile against the 90th the gate wants --
so a mix of them has no recorded right to clear it either. (iii) 2026-10-28/29
measured that the sleeve operator's GROSS term is object-specific and was negative
on six objects of seven, so the operator is not a free lunch for a new score.

CONSTRUCTION. Byte-identical to `pt_oldhalf_overlap6_typequota` (trial #58) except
the score: the mean of the within-eligible cross-sectional percentile ranks of the
legs, each with its own sign. The quota is (trailing-trading-calendar peer group x
price-history-depth tercile x instrument type), which 2026-12-02 measures to be the
minimum quota for a mixed stock/ETF panel -- peer alone controls geography and says
nothing about whether a US slot is filled by a US stock or a US-listed ETF.
"""

from __future__ import annotations

import pandas as pd

from engine import data
from strategies.lib.calendar_peers import calendar_peers, peer_quota_select
from strategies.lib.vol_trend_book import falling_turnover_score, trend_frames
from strategies.lib.window_mix import history_depth, window_means

K = 100
HOLD = 6
DEPTH_BINS = 3
OLD_LAG = 60       # months skipped before the old-half window starts


def old_half_leg(prices: pd.DataFrame):
    """-(mean monthly return over months -120..-61). High = a long-horizon loser."""
    frame = window_means(prices, (OLD_LAG,))[0]

    def leg(date, names):
        rows = frame.loc[:date]
        if not len(rows):
            return pd.Series(dtype=float)
        return (-rows.iloc[-1].reindex(names)).dropna()

    return leg


def turnover_trend_leg(aux: dict, sign: float = 1.0):
    """Trial #19's score: the mean within-eligible normal score of
    log(mean share volume over the last r months / mean over the o months before),
    over the six (r, o) pairs with r >= 24, negated so that a HIGH score is a name
    whose share turnover is FALLING. `sign = -1` buys rising turnover instead.
    """
    frames = trend_frames(aux["volume"])

    def leg(date, names):
        return float(sign) * falling_turnover_score(frames, date, names)

    return leg


def slow_mix_book(prices, aux, eligible=None, legs=None, k: int = K,
                  hold: int = HOLD) -> pd.DataFrame:
    """Six overlapping sleeves of the top-`k` rank-mix pick, quota-allocated across
    (calendar peer group x price-history-depth tercile x instrument type).

    `legs` is a sequence of callables (date, names) -> Series, each a score on a
    subset of `names` where a HIGH value is a buy. The mix is the mean of their
    within-`names` percentile ranks over the names every leg can score, so no name
    is ranked on less information than any other, and nothing cross-sectional is
    ever taken over the whole visible frame (the 2026-10-07 column-axis leak).

    One sleeve is reformed each month-end and held `hold` months as shares; the
    emitted row is the whole book's drifted weights, so only the reformed sleeve
    trades. Names that stop being eligible are pruned at every month-end.
    """
    if not legs:
        raise ValueError("slow_mix_book needs at least one leg")
    volume = aux["volume"]
    kinds = data.instrument_types("pit")
    elig = (eligible if eligible is not None
            else pd.DataFrame(True, index=prices.index, columns=prices.columns))
    elig = elig.reindex(index=prices.index, columns=prices.columns).fillna(False).astype(bool)
    px = prices.ffill()
    depth = history_depth(prices)

    sleeves: dict[int, pd.Series] = {}
    formed: set[int] = set()
    rows: dict = {}
    for date in prices.groupby(pd.Grouper(freq="ME")).tail(1).index:
        live = elig.loc[date].to_numpy() & prices.loc[date].notna().to_numpy()
        names = prices.columns[live]
        if len(names) < 50:
            continue

        # Hold only names that are still eligible: the engine zeroes the rest, so a
        # sleeve carrying a leaver would be asking for a book it does not get.
        if sleeves:
            ok = set(names)
            sleeves = {s: sh[[n in ok for n in sh.index]] for s, sh in sleeves.items()}
            sleeves = {s: sh for s, sh in sleeves.items() if len(sh)}

        p = px.loc[date]
        vals = {s: float((sh * p.reindex(sh.index)).fillna(0.0).sum())
                for s, sh in sleeves.items()}
        value = float(sum(vals.values()))

        # The mix, built only from names every leg can score.
        cols, ok_legs = [], True
        for fn in legs:
            v = fn(date, names)
            if len(v) < 50:
                ok_legs = False
                break
            cols.append(v)
        sc = pd.Series(dtype=float)
        if ok_legs and cols:
            block = pd.concat(cols, axis=1).dropna()
            if len(block) >= 50:
                sc = block.rank(pct=True).mean(axis=1)

        picked = None
        if len(sc) >= 50:
            groups = calendar_peers(volume, date, sc.index).dropna()
            if len(groups) >= 50:
                sc = sc.reindex(groups.index)
                dep = depth.loc[:date].iloc[-1].reindex(groups.index)
                try:
                    bins = pd.qcut(dep.rank(method="first"), DEPTH_BINS, labels=False)
                except ValueError:
                    bins = pd.Series(0, index=dep.index)
                cells = (groups.astype(str) + "|" + bins.astype(str) + "|"
                         + pd.Series(kinds, index=groups.index).astype(str))
                cand = peer_quota_select(sc, cells, k)
                if len(cand) >= 20:
                    picked = cand

        if picked is None:
            if value == 0.0:
                # Warm-up: hold the pool rather than cash, so the book is not scored
                # against a fully-invested benchmark while sitting out (2026-10-15/16).
                rows[date] = pd.Series(1.0 / len(names), index=names)
            continue

        # Which sleeve is due. Anchored on the calendar month, not on the position of
        # the date inside the visible window, so truncating the frame cannot move it.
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
    out = pd.DataFrame(rows).T.reindex(columns=prices.columns).fillna(0.0)
    return out.sort_index()
