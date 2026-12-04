"""WITHIN-MARKET LOWER TAIL DEPENDENCE as a cross-sectional characteristic.

WHAT THE SCORE IS. For each name and each month-end, the lower tail dependence between the
name's daily return and the equal-weight average daily return of its OWN domestic market,
over a trailing 12-month window of days on which both printed:

    tau   = Kendall's tau of the pair over the window
    theta = 2*tau / (1 - tau)          (the Clayton copula's parameter from tau)
    LTD   = 2 ** (-1/theta)            (Clayton's lower tail-dependence coefficient)

pinned at 0 when tau <= 0, where the Clayton family degenerates to independence. Higher
means the name falls with its own market more reliably in the joint left tail. Research
`#560`(b) and `#562` (notes `2026-12-02-firm-level-lower-tail-dependence-worldwide.md`,
`2026-12-02-lower-tail-dependence-copula-construction-and-the-horse-race.md`): the source's
risk-premium direction is that HIGH lower-tail-dependence names earn MORE, so the book is
long the high end.

**THIS IS THE CHEAP ESTIMATOR AND IT IS LABELLED AS ONE.** The faithful construction is a
five-parameter convex-copula MLE per name per date -- roughly 70,000 fits per
`generate_weights` call at this panel's width, far outside the protocol's time budget. The
sources' own licence for the simplification is that their copula-selection stage is weakly
identified (the modal combination is chosen for only ~6% of fits and the result is reported
stable across six fixed combinations and four random ones). A one-parameter Clayton from
Kendall's tau is nonetheless a DIFFERENT estimator from the papers' and must never be
presented as theirs.

WHY THE DOMESTIC LEG IS THE WHOLE POINT. `experiments/learnings.md` (2026-12-01) records
that any score built from the sign agreement of same-dated returns on this panel is an Asia
(JP+HK) score, because a US close is ~15 hours after a Tokyo close of the same date. Both
copula sources pair each name with its own domestic market, so the two legs trade in the
SAME session and the offset cannot enter the statistic. Measured here on 2026-12-04 before
this file was written (research `#557`, free, 72 validation month-ends, true listing
regions): the within-market version of this score reads rank rho **+0.044** to an Asia
indicator -- above |0.20| on 3% of dates -- while the IDENTICAL score computed against the
GLOBAL equal-weight pool reads **-0.440**, above |0.20| on 92% of dates. The operator is
real, and it is the first construction in the folder that removes this panel's session
confound by design rather than by correcting the data, the estimator or the book.

WHAT THE "DOMESTIC MARKET" IS HERE, AND IT IS A STATED DEVIATION. A candidate may not read
`engine.data.instrument_regions`, so the market is the trailing-trading-calendar peer group
from `strategies/lib/calendar_peers.py`, whose name-weighted purity against the true listing
region is 0.937-0.960. The leg is LEAVE-ONE-OUT: a name is excluded from its own market
average, without which the six single-name listing markets on this panel would read tau = 1
by construction. A peer group must carry at least `MIN_MKT` printing names on the date or its
names are dropped, which is also the honest treatment of the two groups the source's own
30-stocks-per-country minimum excludes.

WHAT ARGUES AGAINST THE BOOK, recorded before it was run. The source's own TRADEABLE sort on
past LTD is insignificant worldwide, worldwide-ex-US, in Europe and in Asia, and becomes
significant everywhere except Asia only after dropping the top within-country volatility
decile -- an exclusion that is argued rather than pre-registered, and which is NOT applied
here (`#563`(c)). And research `#558`'s redundancy measurement reads rank rho **+0.598** /
top-100 Jaccard 0.192 to `#54 rv_semibeta_wedge_volquota`'s wedge `z(bN) - z(bM-)`, a
recorded object the region-matched null refused at the 18th percentile; `#558`'s own closure
condition is +0.842 / 0.68, so it does not fire, but about 36% of this score's rank variance
is shared with an already-graded one.

THE BOOK is the construction this lab has already measured, node for node, and is the same
one `strategies/lib/tail_state.py` carries so that the two of tonight's objects are
comparable: `calendar_peers` cells crossed with depth terciles, `peer_quota_select` at
K = 100, six overlapping monthly sleeves with one reformed each month-end, ineligible names
pruned at every month-end, and the equal-weight eligible pool held until the score exists.
It is duplicated here rather than imported because `tail_state.py` is already the source of
a recorded trial and must not change.

COST NOTE. The tau is refreshed every `REFRESH` month-ends and carried forward in between.
It is a 252-day-window statistic, so a one-quarter refresh is at most a one-quarter staleness
on a one-year estimator; the alternative CLAUDE.md names -- "give it fewer rebalance dates
rather than a cached fit nobody can audit" -- would put the book on a quarterly grid, and a
coarser rebalance grid is a measured phase lottery (`learnings.md`, 2026-10-27/28). Refreshing
the score quarterly while rebalancing monthly keeps the grid and pays the staleness instead.
"""

from __future__ import annotations

import numpy as np
import pandas as pd
from scipy.stats import kendalltau

from strategies.lib.calendar_peers import calendar_peers, peer_quota_select

WINDOW = 252       # the sources' 12-month daily window
MIN_OBS = 150      # printed-day overlap floor inside the window
MIN_MKT = 10       # a peer group must carry this many printing names on the date
REFRESH = 3        # recompute the tau every REFRESH month-ends, carry it forward
K = 100
HOLD = 6
CELL_BINS = 3
MIN_NAMES = 50


def _ltd_from_tau(tau: float) -> float:
    if not np.isfinite(tau) or tau <= 0.0:
        return 0.0                       # Clayton degenerates to independence
    if tau >= 1.0:
        return 1.0
    return 2.0 ** (-1.0 / (2.0 * tau / (1.0 - tau)))


def market_ltd_scores(rets: pd.DataFrame, groups: pd.Series, date: pd.Timestamp) -> pd.Series:
    """Within-market Clayton LTD for each name in `groups`, on the window ending `date`."""
    names = list(groups.index)
    win = rets.loc[:date, names].iloc[-WINDOW:]
    if len(win) < MIN_OBS:
        return pd.Series(dtype=float)
    R = win.to_numpy(dtype=float)
    present = np.isfinite(R)
    filled = np.where(present, R, 0.0)
    lab = groups.to_numpy()
    out: dict[str, float] = {}
    for g in pd.unique(lab):
        idx = np.flatnonzero(lab == g)
        if idx.size < MIN_MKT:
            continue
        s = filled[:, idx].sum(axis=1)
        n = present[:, idx].sum(axis=1)
        for j in idx:
            cnt = n - present[:, j]
            with np.errstate(invalid="ignore", divide="ignore"):
                leg = np.where(cnt > 0, (s - filled[:, j]) / np.maximum(cnt, 1), np.nan)
            ok = present[:, j] & np.isfinite(leg) & (cnt > 0)
            if ok.sum() < MIN_OBS:
                continue
            out[names[j]] = _ltd_from_tau(kendalltau(R[ok, j], leg[ok]).statistic)
    return pd.Series(out, dtype=float)


def market_ltd_book(prices: pd.DataFrame, aux: dict, eligible=None, sign: float = 1.0,
                    k: int = K, hold: int = HOLD) -> pd.DataFrame:
    """Top-`k` within-market lower-tail-dependence names under a (calendar peer x
    depth tercile) entry quota, equal-weighted in `hold` overlapping monthly sleeves."""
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
                cached = market_ltd_scores(rets, groups, date)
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
