"""A rank MIX of disjoint 60-month reversal windows, in six overlapping sleeves.

WHY THIS FILE EXISTS. `pt_oldhalf_overlap6_typequota` (trial #58) is the board's
best-measured object: the 100 eligible names with the lowest mean monthly return
over months -120..-61, quota-allocated across (trailing-trading-calendar peer
group x price-history-depth tercile x instrument type), held in six overlapping
monthly sleeves. Its construction is reproduced here verbatim and the ONLY node
this module changes is the score: instead of one window's level it averages the
within-eligible cross-sectional RANKS of one or more disjoint 60-month windows,
each with its own sign. One window with sign +1 reduces to #58 exactly.

WHAT LICENSED IT (free train-only slice screens, journal blocks B/C/D of
2026-12-05; no validation, holdout, forward or incubation number was read):

    window            n mths  bps/mo    sd    ann IR     t    dbeta   1m exit
    recent  -60..-1      163   +24.8  254.8   +0.337  +1.24   -0.004    12.6%
    old     -120..-61    120   +12.2  119.1   +0.354  +1.12   -0.008    13.3%
    older   -180..-121    76   -15.5   78.2   -0.689  -1.73   -0.029    12.7%
    oldest  -240..-181    34    -5.1   53.5   -0.329  -0.55   -0.035     9.3%

Three things in that table are the whole case. (i) Quoted as an INFORMATION RATIO
rather than as bps, the recent and old halves are the SAME signal strength
(+0.337 vs +0.354) -- the bps column overstates the recent half by 2x purely
through its 2.1x tracking volatility, and the gate is a Sharpe. (ii) On the 120
months where both are scorable the two slices' ACTIVE returns correlate
**-0.270**, and the score ranks correlate **-0.060**. (iii) The equal mix of the
two therefore reads bps +18.0, sd 132.9, **ann IR +0.470 at t +1.49** -- the mean
falls from the recent half's and the tracking volatility barely rises above the
old half's. Both legs are equally cheap to hold (12.6% / 13.3% one-month exit of
the top 100) and neither is a beta bet (dbeta -0.004 / -0.008 against a scorable
set at ~0.99), so the mix is not buying its decorrelation with cost or with risk.

WHAT ARGUES AGAINST IT, STATED. The recent half's own BOOK is trial #13, which
scored train skill -0.055 at the **32nd** percentile of its own region-matched
null with a -46.6% validation drawdown, while the old half's book clears the null
gate. So the slice-level parity above did not survive #13's construction once,
and the honest alternative reading is that the peer x depth x type quota removes
whatever the recent half's slice was earning. Block B measures the direction of
that: peer-demeaning the score moves the old half +12.2 -> +6.7 bps and the recent
half +24.8 -> +26.9, i.e. the quota should cost the old leg and not the recent one,
which is the opposite of what #13 vs #16 says. That contradiction is what the
trials using this module are for.
"""

from __future__ import annotations

import pandas as pd

from engine import data
from strategies.lib.calendar_peers import calendar_peers, peer_quota_select

K = 100
SPAN = 60         # length of each score window, in months
MIN_MONTHS = 48   # of SPAN
DEPTH_BINS = 3
HOLD = 6          # sleeves; one is reformed each month and held HOLD months


def window_means(prices: pd.DataFrame, lags) -> list[pd.DataFrame]:
    """One frame per window: the mean monthly return over months -(lag+SPAN)..-(lag+1).

    A value published on a month label uses only returns realized at or before
    that label, so the frames are causal as read on any later decision date.
    """
    monthly = prices.resample("ME").last()
    mret = monthly.pct_change(fill_method=None)
    return [mret.shift(lag).rolling(SPAN, min_periods=MIN_MONTHS).mean() for lag in lags]


def history_depth(prices: pd.DataFrame) -> pd.DataFrame:
    """Months of realized monthly return so far -- a function of the window's
    start, not its end, so truncating the frame cannot move it."""
    monthly = prices.resample("ME").last()
    return monthly.pct_change(fill_method=None).notna().cumsum()


def mix_score(frames: list[pd.DataFrame], signs, date, names) -> pd.Series:
    """Mean of the within-`names` cross-sectional percentile ranks of each window,
    each multiplied by its sign. A high score is a BUY.

    The ranks are taken over the names passed in -- the eligible, scorable set on
    this date -- and never over the whole visible frame, whose column count differs
    between the truncated and untruncated causality runs (the 2026-10-07 leak).
    A name must be scorable on EVERY window or it is dropped, so every name in the
    output is ranked on the same information.
    """
    cols = []
    for frame, sign in zip(frames, signs):
        row = frame.loc[:date]
        if row.empty:
            return pd.Series(dtype=float)
        cols.append(float(sign) * -row.iloc[-1].reindex(names))
    block = pd.concat(cols, axis=1).dropna()
    if block.empty:
        return pd.Series(dtype=float)
    return block.rank(pct=True).mean(axis=1)


def window_mix_book(prices, aux, eligible=None, lags=(60,), signs=None,
                    k: int = K, hold: int = HOLD) -> pd.DataFrame:
    """Six overlapping sleeves of the top-`k` rank-mix pick, quota-allocated across
    (calendar peer group x price-history-depth tercile x instrument type).

    One sleeve is reformed each month-end and held `hold` months as shares; the
    emitted row is the whole book's drifted weights, so only the reformed sleeve
    trades. Names that stop being eligible are pruned at every month-end.
    Reproduces `pt_oldhalf_overlap6_typequota` exactly at lags=(60,), signs=(1,).
    """
    signs = tuple(signs) if signs is not None else (1,) * len(lags)
    if len(signs) != len(lags):
        raise ValueError("signs and lags must be the same length")

    volume = aux["volume"]
    kinds = data.instrument_types("pit")
    elig = (eligible if eligible is not None
            else pd.DataFrame(True, index=prices.index, columns=prices.columns))
    elig = elig.reindex(index=prices.index, columns=prices.columns).fillna(False).astype(bool)
    px = prices.ffill()

    frames = window_means(prices, lags)
    depth = history_depth(prices)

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
        sc = mix_score(frames, signs, date, names)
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
            # Ramp-up: the sixth of the book this sleeve will hold comes pro rata out
            # of the sleeves that already exist. Happens once per sleeve.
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
