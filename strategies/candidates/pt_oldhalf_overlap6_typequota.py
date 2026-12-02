"""The board lead with the instrument-type axis added to its quota cells, and nothing else.

ONE NODE CHANGED. This file is `pt_oldhalf_overlap6` -- the lab's only v3 object
with positive skill, positive train skill and a 100th-percentile null reading --
with one substitution: the quota cells become
(calendar peer x depth tercile x instrument type) instead of
(calendar peer x depth tercile). The score, LAG, SPAN, MIN_MONTHS, DEPTH_BINS, K,
HOLD, the six-sleeve machinery, the pruning rule, the warm-up rule and the
monthly grid are byte-identical. Nothing is swept and no parameter is added.

WHY, AND IT IS NOT THE REASON THE HANDOVER GAVE. 2026-12-01's F3 reported the
lead as 6.7pp US-stock UNDERweight and proposed a region term in the quota, which
on the F3 fit would be worth +0.457*0.067 = +0.031 of skill. Tonight's free block
C and block D say that reading is wrong in a way that matters:

  * Block C: the lead's realised book sits within +0.009 of its OWN per-date
    quota on both axes (quota -0.074 US-stock / +0.071 ETF; book -0.065 /
    +0.069), so unlike a banded book its inventory adds no drift and the tilt
    lives in the quota.
  * Block D refutes my own first explanation. I predicted the tilt was quota mass
    dropped by `peer_quota_select`'s `n < 1` rule at 11.4 cells; a largest-
    remainder allotment that drops nothing gives the IDENTICAL tilt (-0.074
    against -0.074), and coarsening the cells to peer-only makes it WORSE
    (-0.123).
  * What is left is arithmetic: the US-stock deficit (-0.065) and the ETF surplus
    (+0.069) are equal and opposite. The peer quota IS region-neutral; it simply
    does not say whether a US slot is filled by a US stock or by a US-listed ETF,
    and this score prefers the ETF. In the F3 fit's own units the two tilts
    cancel -- 0.457*(-0.065) + 0.414*(+0.069) = **-0.001** -- and the lead's
    measured gap (-0.016) is already its turnover term alone (-0.01048 * 1.64 =
    -0.017). **There is no region correction available to this book, and the
    handover's +0.031 is double-counted.**

WHAT THE CANCELLATION EXPOSES, WHICH IS THE REAL QUESTION. The lead holds
**11.4% of its book in the 42 ETFs** against an eligible pool at 4.4%, i.e. about
a sixth of its slots and two and a half times its benchmark's share.
`learnings.md` (2026-11-16) records, from reading `benchmarks.random_null_v3`,
that the null matches type and -- for stocks only -- listing region, so **an ETF
book's replicas are drawn from all eligible ETFs and do not inherit its
asset-class mix**; that entry files the point as a structural note and
deliberately does not build on it. It bears on this book: the lead's
100th-percentile null reading and its +0.140 selection are the lab's one positive
result, and they are measured on a book a sixth of which is broad baskets.

So this trial asks one question: **is the board lead a stock-selection claim or
an ETF-selection claim?** Adding type to the cells answers it by forcing the
ETF share to the pool's. Measured holdings-only before the run (free block E,
same 72 validation rebalance rows for both arms, no return scored):

    book                               US-stock       ETF       pos   name turn
    parent  pt_oldhalf_overlap6         -0.0674     +0.0707    143.7    0.60x/yr
    THIS    ..._typequota               +0.0027     +0.0005    144.5    0.60x/yr

Both axes land on the pool at the third decimal, breadth moves 0.8 of a name and
name churn does not move at all, so unlike arm 1 this is a composition change
with no turnover change to confound it.

PRE-REGISTERED, BOTH PARTS, BEFORE THE RUN.
 (i) **d(skill) ~ 0**: the forecast from the F3 fit is
     0.457*(+0.0701) + 0.414*(-0.0702) = **+0.0030**, so this book should score
     about **+0.127** against the parent's +0.124, inside one residual sd (0.0213)
     either way. A material move in EITHER direction refutes the fit, and the
     pair is turnover-matched, which is what makes that a clean test.
 (ii) **Selection is RETAINED**, |d(selection)| <= 0.03. The direction is
     pre-signed rather than left open: the score is a 60-month mean of monthly
     returns already lagged 60 months, and 42 broad baskets have a thin
     cross-section in a decade-old mean, so the ranking that pays ought to be the
     stock one. **If selection falls materially instead, the lab's one positive
     object is substantially an ETF effect** -- a sixth of its book earning its
     null percentile against replicas that were never required to match its
     asset-class mix -- and that is the night's finding rather than a
     disappointment. Either way the trial is a result.

WHAT ARGUES AGAINST THE BOOK. (i) This is mechanism M3 for the sixth time; no
breadth is added and the file says so. (ii) The parent's own anti-candidate list
(2026-11-16) closes the ETF/country-index UNIT on the 2026-11-02/03 benchmark
argument -- this trial does not re-open it, it does the opposite, removing ETF
weight rather than trading it. (iii) The type axis takes the cell count from 11.4
to about 17 on validation, and block D measured cell refinement as neutral on the
region axis, not free in general: a finer cell can leave a group's best names
unpicked. Breadth is measured above and does not move, so that cost is bounded.
Scout track: no champion comparison, so no holdout look and no forced stop.
"""

from __future__ import annotations

import pandas as pd

from engine import data
from strategies.lib.calendar_peers import calendar_peers, peer_quota_select

K = 100
LAG = 60          # months skipped before the score window starts
SPAN = 60         # length of the score window, in months
MIN_MONTHS = 48   # of SPAN
DEPTH_BINS = 3
HOLD = 6          # sleeves; one is reformed each month and held HOLD months

STRATEGY = {
    "name": "pt_oldhalf_overlap6_typequota",
    "family": "price-trend",
    "hypothesis": (
        "Adding the instrument-type axis to pt_oldhalf_overlap6's quota cells -- so the "
        "cells become (trailing-trading-calendar peer group x price-history-depth tercile "
        "x instrument type), every other node of the board lead byte-identical -- leaves "
        "its validation skill within one residual standard deviation of +0.124 (forecast "
        "+0.003 from the 2026-12-01 three-term fit, whose US-stock and ETF terms cancel on "
        "this change) AND leaves its selection term within 0.03 of +0.140; because the "
        "lead's -6.7pp US-stock tilt and its +7.1pp ETF tilt are the same substitution "
        "seen twice -- a peer quota does not say whether a US slot is filled by a US stock "
        "or by a US-listed ETF -- so the book that results is region-neutral either way, "
        "and a 60-month mean of returns already lagged 60 months should rank stocks rather "
        "than 42 broad baskets. Measured holdings-only before the run, the change moves "
        "US-stock -0.0674 to +0.0027 and ETF +0.0707 to +0.0005 at 143.7 to 144.5 "
        "positions and identical 0.60x/yr name churn. Selection falling materially instead "
        "would show the lab's one positive object is substantially an ETF effect, scored "
        "against null replicas that never had to match its asset-class mix."
    ),
    "track": "scout",
}


def generate_weights(prices, aux, eligible=None):
    """Six overlapping sleeves of the old-half reversal's top-K peer/depth-quota
    pick. One sleeve is reformed each month-end and held six months as shares;
    the emitted row is the whole book's drifted weights, so only the reformed
    sleeve trades. Names that stop being eligible are pruned at every month-end.
    """
    volume = aux["volume"]
    kinds = data.instrument_types("pit")
    elig = (eligible if eligible is not None
            else pd.DataFrame(True, index=prices.index, columns=prices.columns))
    elig = elig.reindex(index=prices.index, columns=prices.columns).fillna(False).astype(bool)
    px = prices.ffill()

    # Monthly returns. A value published on a month label uses only returns realized at
    # or before that label; the daily reindex forward-fills, so a decision date reads the
    # latest label at or before it.
    monthly = prices.resample("ME").last()
    mret = monthly.pct_change(fill_method=None)

    # The old half of the decade window: shifted clear of the most recent LAG months.
    old = mret.shift(LAG).rolling(SPAN, min_periods=MIN_MONTHS).mean()
    score = (-old).reindex(prices.index, method="ffill")

    # History depth, as a candidate can count it: months of realized monthly return in
    # the visible window. A function of the window's start, not its end.
    depth = mret.notna().cumsum().reindex(prices.index, method="ffill")

    sleeves: dict[int, pd.Series] = {}   # sleeve -> share counts by name
    formed: set[int] = set()
    rows = {}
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

        # Mask to the eligible names BEFORE anything cross-sectional is taken.
        sc = score.loc[date].reindex(names).dropna()
        picked = None
        if len(sc) >= 50:
            groups = calendar_peers(volume, date, sc.index).dropna()
            if len(groups) >= 50:
                sc = sc.reindex(groups.index)
                dep = depth.loc[date].reindex(groups.index)
                try:
                    bins = pd.qcut(dep.rank(method="first"), DEPTH_BINS, labels=False)
                except ValueError:
                    bins = pd.Series(0, index=dep.index)
                cells = (groups.astype(str) + "|" + bins.astype(str) + "|"
                         + pd.Series(kinds, index=groups.index).astype(str))
                cand = peer_quota_select(sc, cells, K)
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
        sleeve = (date.year * 12 + date.month - 1) % HOLD
        if value == 0.0:
            target = 1.0
        elif sleeve not in formed:
            # Ramp-up: the sixth of the book this sleeve will hold comes pro rata out
            # of the sleeves that already exist. Happens once per sleeve.
            target = value / HOLD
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
