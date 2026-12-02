"""Illiquidity on a peer quota the retention band is no longer allowed to drift off.

ONE NODE CHANGED, AND IT IS NOT THE SCORE. This file is
`lv_illiq_peer_neutral_band` with one substitution: the band's addition step
(`additions = [c for c in target if c not in keep][:room]`) is replaced by
`lib/quota_maintain.maintain`. Score, window, peer grouping, K, band width,
equal weighting, monthly grid, the annual peer re-estimation and the
minimum-scored rule are byte-identical. Nothing is swept.

WHY. 2026-12-01's F2 census put the parent's book at +22.3pp US-stock against the
eligible pool on validation -- the second largest tilt on the board, in the book
whose own name says "peer neutral" -- and its selection at -0.139, the worst but
one. Its own docstring reports the opposite ("measured 79% US against the pool's
76%"), which is true: that is the TRAIN figure, where the gap is +6.8pp.
Tonight's free block B found the cause, and it is not the quota:

    split                  per-date quota `target`   realised book   additions
    train 1997-2017             -0.024 US-stock         +0.068      2.4 names
    validation 2018-2023        **+0.029**              **+0.220**  2.9 names

The quota is neutral on BOTH splits and the additions are nearly neutral too, on
2.9 names a month. The +0.220 is INVENTORY DRIFT: the band keeps 97.1 of 100
names a month, so the book is a multi-year moving average of the compositions its
quota used to target, and this panel's benchmark moves under it -- the eligible
pool's US-stock share falls 67% -> 47% as the eight non-US indices join in 2009,
and a 3%-a-month book cannot follow. Block C identifies the law by its negation:
`pt_oldhalf_overlap6`, whose inventory is six six-month sleeves rather than a
97%-keep band, sits within +0.009 of its own quota on both axes. The drift scales
with the holding period, and a band's effective holding period is not its width.

WHAT THE OPERATOR DOES. Each month, release exactly the excess from the groups
holding it, lowest-scoring first, and fill the vacancies from inside the band
within the groups below quota. It never widens the band, re-picks the book, or
touches the score, because a full monthly re-match would pay back the whole
saving the band was adopted for (`learnings.md` 2026-10-10). Measured
holdings-only before this file was run (free block E, same 72 validation
rebalance rows for both arms, no return scored):

    book                             US-stock       ETF        pos   name turn
    parent  peer_neutral_band        +0.2229     -0.0247      100.0    0.35x/yr
    THIS    quota_maintained         +0.0311     -0.0261      100.0    0.43x/yr

So the tilt is removed down to the quota's own residual (+0.031, which is block
B's +0.029 reproduced) for a 23% rise in name churn and no change in breadth.

PRE-REGISTERED, AND THE DIRECTION IS *DOWN*. This is a measurement correction,
not an improvement, and it is written here as one. 2026-12-01's F3 fit
`null_median - pool = -0.01117*turn + 0.457*d(US-stock) + 0.414*d(ETF)`. On the
composition change above that forecasts

    d(gap) = 0.457*(-0.1918) + 0.414*(-0.0014) = **-0.0882**

so with the parent's skill at -0.052 and its selection at -0.139, THIS BOOK IS
PREDICTED TO SCORE ABOUT **-0.14** of validation skill, i.e. materially worse
than its parent, because the parent's whole advantage over its own null is a
US-stock overweight that the region-matched null inherits and the equal-weight
pool does not. The engine-counted turnover term is not knowable holdings-only and
is read at the same time as the result, disclosed as such. The claim being tested
is the INVARIANCE of selection: |d(selection)| <= 0.03 if the decomposition is
additive in practice, and the operator is then a correction rather than a new
bet. If selection moves more than that, the F3 decomposition is not a design tool
and that is the finding.

WHAT WOULD FALSIFY THE NIGHT'S CLAIM. Skill NOT falling, or falling by much more
than the forecast's residual sd (0.0213 on the fit's own sample, 0.043 on the
one-term fit over all 54), would say the composition channel is not what the fit
says it is. A skill rise would be the strongest refutation available and is
reported as such if it happens.

SCOPE, STATED BECAUSE IT IS EASY TO OVER-READ. Nothing here rescues the
illiquidity premium: the parent is a GATE_FAIL at the 1st percentile of its own
null and this arm is predicted to be worse. The object of the trial is the
construction law, which bears on every banded book in this lab, not on Amihud.
Scout track: no champion comparison, so no holdout look and no forced stop.
"""

import numpy as np
import pandas as pd

from strategies.lib import features
from strategies.lib.calendar_peers import calendar_peers, peer_quota_select
from strategies.lib.quota_maintain import maintain

STRATEGY = {
    "name": "lv_illiq_quota_maintained",
    "family": "liquidity-volume",
    "hypothesis": (
        "Replacing ONLY the addition step of lv_illiq_peer_neutral_band's retention band -- "
        "so that each month the excess is released from the peer groups holding it and the "
        "vacancies are filled from inside the band in the groups below quota, every other "
        "node byte-identical -- LOWERS validation skill by about 0.088, from the parent's "
        "-0.052 to about -0.14, while leaving its selection term (skill minus the gap "
        "between its own null's median and the pool) unchanged to within 0.03; because a "
        "band that keeps 97.1 of 100 names a month makes the book a multi-year moving "
        "average of the compositions its quota used to target, the eligible pool's US-stock "
        "share falls 67% to 47% as the eight non-US indices join in 2009, and the resulting "
        "+22.3pp US-stock overweight is a geography bet the region-matched null inherits "
        "and the equal-weight pool does not -- measured holdings-only before the run at "
        "+0.2229 US-stock for the parent against +0.0311 for this book, at 100.0 positions "
        "each and a name-churn rise of only 0.35x to 0.43x a year."
    ),
    "track": "scout",
}

AMIHUD_WINDOW = 126        # days of |return| / dollar volume
CALENDAR_LOOKBACK = 252    # days of trading-calendar fingerprint
K = 100                    # names held
BAND = 200                 # a holding is kept while inside the peer-neutral top BAND
MIN_SCORED = 200           # too few scored names to form peer quotas -> emit nothing


def generate_weights(prices, aux, eligible=None):
    volume = aux["volume"]
    dollar_volume = aux["dollar_volume"]
    illiq = features.amihud_illiquidity(prices, dollar_volume, window=AMIHUD_WINDOW)

    elig = (
        pd.DataFrame(True, index=prices.index, columns=prices.columns)
        if eligible is None
        else eligible.reindex(index=prices.index, columns=prices.columns).fillna(False).astype(bool)
    )

    month_ends = prices.groupby(pd.Grouper(freq="ME")).tail(1).index
    rows: dict = {}
    peers_by_year: dict = {}
    held = pd.Index([])

    for date in month_ends:
        live = elig.loc[date]
        eligible_names = live[live.to_numpy()].index
        if len(eligible_names) < MIN_SCORED:
            continue

        # Peer groups are re-estimated once a calendar year, over the names
        # eligible on that date only (see the module docstring in calendar_peers).
        year = date.year
        if year not in peers_by_year:
            peers_by_year[year] = calendar_peers(
                volume, date, eligible_names, lookback=CALENDAR_LOOKBACK
            )
        groups = peers_by_year[year].reindex(eligible_names).dropna()

        score = illiq.loc[date].reindex(groups.index).dropna()
        if len(score) < MIN_SCORED:
            continue
        groups = groups.reindex(score.index)

        target = peer_quota_select(score, groups, K)
        if len(held):
            inside = peer_quota_select(score, groups, BAND)
            selected = maintain(score, groups, held, inside, K)
        else:
            selected = target
        if not len(selected):
            continue

        rows[date] = pd.Series(1.0 / len(selected), index=selected)
        held = selected

    if not rows:
        return pd.DataFrame(index=prices.index[:0], columns=prices.columns)
    return pd.DataFrame(rows).T.reindex(columns=prices.columns).fillna(0.0)
