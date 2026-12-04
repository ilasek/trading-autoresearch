"""The AGGREGATE TAIL STATE of the cross-section, and the predictive loading on it.

WHAT THE OBJECT IS. Research `#564`/`#566` (notes
`2026-12-03-aggregate-tail-risk-from-the-cross-section-of-returns.md`, Kelly-Jiang's
measure) define one number per month from the pooled cross-section of daily returns:
threshold at the `Q`-th percentile of all eligible names' daily returns inside the month,
then

    lambda_hat_m = mean( ln(R_k / u_m) )   over the returns R_k below u_m,

the Hill estimator of the left-tail shape. Higher means a fatter left tail. The threshold
is a fixed QUANTILE of the month's own pooled cross-section, which is what is supposed to
make the measure track tail SHAPE rather than tail SCALE.

The cross-sectional half is a PREDICTIVE LOADING, not a contemporaneous beta: each month,
each name's NEXT-month return is regressed on the CURRENT state over a rolling window of
`WIN_M` months with a minimum of `MIN_M` usable pairs, and the slope is the name's
characteristic. The source's window is 120 months with a 36-of-120 minimum; both are kept
here, because `#566` records that a shorter window is "a DEVIATION, not a fix" (it is
unvalidated by the source and widens the loading's own standard error).

WHAT THIS LAB MEASURED BEFORE WRITING ANY OF IT (free blocks, 2026-12-04, all on the
validation window and reported again on train):

  * The pooled state is NOT a regional-volatility index. The three bloc series (US /
    Europe / JP+HK) correlate at a mean pairwise +0.503 on validation, inside the source's
    own 0.38-0.87 benchmark band, and each bloc series' correlation with that bloc's
    realised cross-sectional dispersion is at most +0.230. `#566`'s expected failure (iii)
    does not fire.
  * The state is WELL MEASURED AND GENUINELY NON-PERSISTENT HERE. Split-half correlation
    between two disjoint random halves of the same month is +0.877 on validation
    (Spearman-Brown reliability 0.935), yet the monthly series' AR(1) is +0.073 against
    the source's reported 0.927. Correcting for measurement error moves it to +0.078.
    So the gap is not noise in the estimate; the state simply does not persist on this
    panel.
  * The state's sign is BACKWARDS for a crash-risk variable on this panel:
    corr(lambda, the pool's own monthly return) = +0.532 and corr(lambda, the pool's
    realised monthly vol) = -0.402 on validation. It reads HIGH in calm, rising months.
    Mechanically it is measuring how CONCENTRATED the extreme moves are, which is high
    when a few names blow up in a quiet market and low when everything falls together.
  * The LOADING is nonetheless orthogonal to this panel's three standing confounds:
    mean validation rank rho +0.045 to 252-day pool beta, -0.059 to Garman-Klass
    volatility, -0.059 to price-history depth, with top-100 Jaccards 0.087 / 0.086 / 0.034
    against a ~0.057 random-overlap floor. `#565`'s closure condition does not fire.
  * It is NOT a relabelling (D2 screen, run before this file existed): replacing lambda
    with the pool's own monthly return gives loadings at rank rho +0.444 / Jaccard 0.219,
    and with minus the pool's realised vol +0.205 / 0.143. Both far below the +0.90 bar.

WHY THE QUOTA IS NOT OPTIONAL, and the reason is measured rather than argued. `#566`
attaches a (calendar peer group x depth tercile) entry quota as a requirement, because
`experiments/learnings.md` (2026-10-26/27) has price-history depth as the largest single
confound on this panel -- a pure depth sort earns up to +0.075 net train skill using no
return information -- and a 120-month regression silently prefers long-standing index
members. The peer axis is the region axis the random-selection null is matched on
(`calendar_peers`' own docstring). Both axes are therefore neutralised at ENTRY.

THE BOOK is the construction this lab has already measured, node for node: `calendar_peers`
cells crossed with terciles of the second axis, `peer_quota_select` at K = 100, six
overlapping monthly sleeves with one reformed each month-end, ineligible names pruned at
every month-end, and the equal-weight eligible pool held until the score exists. It is
reproduced here rather than imported from `strategies/lib/third_moment.py` because that
file is the source of recorded trials and must not change, and because its cell axis is
momentum or volatility -- neither of which is the axis `#566` makes mandatory.

CAUSALITY. Only COMPLETE calendar months enter the state and the monthly return panel: a
month whose last row is also the panel's last row is dropped, so a partial month can never
move an earlier date's holdings. The last regression pair available at a month-end `t` is
(lambda_{t-1}, r_t), both fully realised at `t`.

ESTIMATOR NOTE, from `#567` (Gabaix-Ibragimov). A tail index's relative standard error is
`1/sqrt(K)` in the EXCEEDANCE count alone; more non-tail data buys nothing. On this panel
the pooled monthly estimate carries a median 964 exceedances on validation (rel. s.e.
0.032) and 308 on train (0.057). The per-bloc series are thinner and their series-to-series
correlations must be read against that floor, not against zero.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from strategies.lib.calendar_peers import calendar_peers, peer_quota_select

Q = 5.0            # tail threshold percentile; the source sweeps 3/4/6/7 with no change
WIN_M = 120        # the source's estimation window, in months
MIN_M = 36         # the source's 36-of-120 minimum
K = 100            # the lab's standard breadth; refused as a route to the null gate
HOLD = 6           # six overlapping monthly sleeves
CELL_BINS = 3      # depth terciles
MIN_NAMES = 50


def _complete_months(index: pd.DatetimeIndex) -> list[pd.Timestamp]:
    """Last trading row of every calendar month EXCEPT the panel's final one."""
    ends = list(pd.Series(index, index=index).groupby(pd.Grouper(freq="ME")).last().dropna())
    return [d for d in ends if d != index[-1]]


def masked_returns(prices: pd.DataFrame, aux: dict, eligible: pd.DataFrame) -> pd.DataFrame:
    printed = aux["volume"].reindex(index=prices.index, columns=prices.columns).notna()
    return prices.pct_change(fill_method=None).where(printed & eligible)


def _hill(x: np.ndarray) -> float:
    x = x[np.isfinite(x)]
    if x.size < 40:
        return np.nan
    u = float(np.percentile(x, Q))
    if u >= 0:
        return np.nan
    tail = x[x < u]
    if tail.size < 10:
        return np.nan
    return float(np.mean(np.log(tail / u)))


def tail_state(rets: pd.DataFrame) -> pd.Series:
    """One pooled left-tail Hill estimate per complete calendar month, indexed by
    that month's last trading row."""
    ends = _complete_months(rets.index)
    by_month = {d: _hill(rets.loc[str(d.year) + "-" + f"{d.month:02d}"].to_numpy().ravel())
                for d in ends}
    return pd.Series(by_month).sort_index()


def monthly_returns(rets: pd.DataFrame, ends: list[pd.Timestamp], min_prints: int = 5
                    ) -> pd.DataFrame:
    """Simple return per name over each complete month, NaN where the name printed
    fewer than `min_prints` days."""
    rows, cnts = {}, {}
    for d in ends:
        sl = rets.loc[str(d.year) + "-" + f"{d.month:02d}"]
        rows[d] = (1.0 + sl.fillna(0.0)).prod(axis=0) - 1.0
        cnts[d] = sl.notna().sum(axis=0)
    out = pd.DataFrame(rows).T.sort_index()
    cnt = pd.DataFrame(cnts).T.sort_index()
    return out.where(cnt >= min_prints)


def loading_frame(prices: pd.DataFrame, aux: dict, eligible: pd.DataFrame) -> pd.DataFrame:
    """Rolling predictive loading of each name's next-month return on the current
    aggregate tail state, as a daily frame (the month-end value, forward-filled)."""
    rets = masked_returns(prices, aux, eligible)
    lam = tail_state(rets)
    ends = list(lam.index)
    mret = monthly_returns(rets, ends)
    lam = lam.reindex(mret.index)
    x_all, Y_all = lam.to_numpy(), mret.to_numpy()
    rows = {}
    for i in range(len(ends)):
        lo = max(0, i - WIN_M)
        x, Y = x_all[lo:i], Y_all[lo + 1:i + 1]     # (lambda_s, r_{s+1}) pairs
        if len(x) < MIN_M:
            continue
        ok = np.isfinite(x)[:, None] & np.isfinite(Y)
        n = ok.sum(axis=0)
        xm = np.where(ok, np.nan_to_num(np.broadcast_to(x[:, None], Y.shape)), 0.0)
        ym = np.where(ok, np.nan_to_num(Y), 0.0)
        sx, sy = xm.sum(0), ym.sum(0)
        sxx, sxy = (xm * xm).sum(0), (xm * ym).sum(0)
        with np.errstate(invalid="ignore", divide="ignore"):
            den = n * sxx - sx * sx
            b = np.where((n >= MIN_M) & (den > 0), (n * sxy - sx * sy) / den, np.nan)
        rows[ends[i]] = pd.Series(b, index=mret.columns)
    if not rows:
        return pd.DataFrame(index=prices.index, columns=prices.columns, dtype=float)
    frame = pd.DataFrame(rows).T.sort_index()
    return frame.reindex(index=prices.index, columns=prices.columns).ffill()


def depth_frame(prices: pd.DataFrame, aux: dict) -> pd.DataFrame:
    """Price-history depth: the running count of a name's own prints. The largest
    single confound on this panel (`learnings.md`, 2026-10-26/27)."""
    printed = aux["volume"].reindex(index=prices.index, columns=prices.columns).notna()
    return printed.cumsum().astype(float)


def tail_loading_book(prices: pd.DataFrame, aux: dict, eligible=None, sign: float = 1.0,
                      k: int = K, hold: int = HOLD) -> pd.DataFrame:
    """Top-`k` tail-state loadings under a (calendar peer x depth tercile) entry
    quota, equal-weighted inside `hold` overlapping monthly sleeves."""
    elig = (eligible if eligible is not None
            else pd.DataFrame(True, index=prices.index, columns=prices.columns))
    elig = elig.reindex(index=prices.index, columns=prices.columns).fillna(False).astype(bool)
    volume = aux["volume"]
    px = prices.ffill()
    score = loading_frame(prices, aux, elig) * sign
    cell_vals = depth_frame(prices, aux)

    sleeves: dict[int, pd.Series] = {}
    formed: set[int] = set()
    rows: dict = {}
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

        sc = score.loc[date].reindex(names)
        sc = sc[np.isfinite(sc)].dropna()
        picked = None
        if len(sc) >= MIN_NAMES:
            groups = calendar_peers(volume, date, sc.index).dropna()
            if len(groups) >= MIN_NAMES:
                sc = sc.reindex(groups.index)
                cv = cell_vals.loc[date].reindex(groups.index)
                try:
                    bins = pd.qcut(cv.rank(method="first"), CELL_BINS, labels=False)
                except ValueError:
                    bins = pd.Series(0, index=cv.index)
                cell = groups.astype(str) + "|" + bins.fillna(0).astype(int).astype(str)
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
