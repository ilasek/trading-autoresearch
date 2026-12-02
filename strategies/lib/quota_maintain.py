"""Keeping a RETENTION BAND's book on the quota the band's own selector enforces.

Why this exists, measured before it was written (journal blocks B/C/D, 2026-12-02;
holdings and group labels only, nothing scored).

`calendar_peers.peer_quota_select` enforces a per-date, pool-proportional quota
across trading-calendar peer groups, which is what makes a book's geography match
the benchmark's instead of being chosen by the score. A retention band layered on
top of it discards that guarantee without saying so. The band's book is
`keep | additions`, not the quota'd `target`: the quota is computed, used to define
the band, and then thrown away. Measured on the shipped
`lv_illiq_peer_neutral_band`, at a 97.1-of-100 monthly keep rate:

    split                per-date quota `target`   realised book   additions
    train 1997-2017           -0.024 US-stock         +0.068        2.4 names
    validation 2018-2023      **+0.029**              **+0.220**    2.9 names

The quota is neutral on both splits to within 0.03 and the additions are nearly
neutral too (0.634 US-stock against a 0.474 pool, on 2.9 names a month). The
realised +0.220 is therefore neither: it is **inventory drift**. A book that
replaces 3% of its names a month is a multi-year moving average of the
compositions its quota used to target, and this panel's benchmark moves under it —
the eligible pool's US-stock share falls 67% -> 47% as the eight non-US indices
join in 2009, and a banded book cannot follow.

The law, and the control that identifies it: the same measurement on
`pt_oldhalf_overlap6`, whose six overlapping six-month sleeves are an inventory of
a much shorter effective life, puts its realised book within **+0.009** of its own
per-date quota on both axes. So the drift scales with the holding period and is
not a property of quotas or of this panel's composition shift alone. A band's
effective holding period is not its width; at a 97% monthly keep rate it is of
order a hundred months, because the names that survive a band are selected to
keep surviving it.

What this module does NOT do. It does not widen or narrow the band, change the
score, change `K`, or re-pick the book: a full monthly re-match would pay the
band's whole saving back in turnover, which is the thing the band was adopted for
(`learnings.md` 2026-10-10). It releases exactly the excess, from the groups that
hold it, cheapest-scoring first, and fills the vacancies from inside the band.
Two or three names a month in a balanced book; more only in the months after the
benchmark itself moves.
"""

from __future__ import annotations

import numpy as np
import pandas as pd


def quota_counts(groups: pd.Series, k: int) -> pd.Series:
    """Target name count per group: each group's share of the scored names, times
    `k`, by largest remainder so the counts sum to `k` exactly.

    `peer_quota_select` rounds each group independently and drops any group whose
    rounded quota is below one name. That is harmless for the axis it controls
    (block D measured the identical tilt under both allotments) but it does not
    sum to `k`, and a maintenance rule has to know how many slots a group is owed.
    """
    share = groups.value_counts() / len(groups) * k
    base = np.floor(share).astype(int)
    short = int(round(k - base.sum()))
    if short > 0:
        for g in (share - base).sort_values(ascending=False).index[:short]:
            base[g] += 1
    return base


def maintain(
    score: pd.Series,
    groups: pd.Series,
    held: pd.Index,
    inside: pd.Index,
    k: int,
) -> pd.Index:
    """One month of quota-directed band maintenance.

    `score`     — the scored names on this date (higher is better), already masked
                  to the eligible set by the caller.
    `groups`    — peer label per scored name, same masking.
    `held`      — last month's book.
    `inside`    — the names inside the retention band this month (the caller's own
                  band rule; this function never widens it).
    `k`         — the book's size.

    Returns the maintained book: every name of `held` that is still inside the
    band, minus the lowest-scoring surplus in each over-quota group, plus the
    highest-scoring band members of the under-quota groups, filled group by group
    in proportion to each group's deficit. Falls back to the plain quota pick when
    there is nothing to maintain.
    """
    score = score.dropna()
    groups = groups.reindex(score.index).dropna()
    score = score.reindex(groups.index)
    if score.empty:
        return pd.Index([])

    want = quota_counts(groups, k)
    keep = pd.Index([n for n in held if n in inside and n in score.index])

    # Release the surplus: in any group holding more than its quota, the
    # lowest-scoring held names go first. Nothing else is sold.
    kept: list = []
    for g, members in pd.Series(groups.reindex(keep)).groupby(groups.reindex(keep)):
        allow = int(want.get(g, 0))
        in_g = score.reindex(members.index)
        kept.extend(in_g.nlargest(allow).index if allow < len(in_g) else in_g.index)
    kept_ix = pd.Index(kept)

    # Fill the vacancies from inside the band, group by group, by deficit.
    have = groups.reindex(kept_ix).value_counts() if len(kept_ix) else pd.Series(dtype=int)
    adds: list = []
    for g in want.index:
        deficit = int(want[g]) - int(have.get(g, 0))
        if deficit < 1:
            continue
        pool_g = score[(groups == g).to_numpy()]
        pool_g = pool_g[[n in inside and n not in kept_ix for n in pool_g.index]]
        if len(pool_g):
            adds.extend(pool_g.nlargest(deficit).index)

    out = pd.Index(list(kept_ix) + list(adds))
    return out if len(out) else pd.Index([])
