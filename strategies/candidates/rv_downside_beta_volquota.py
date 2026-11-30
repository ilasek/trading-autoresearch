"""THE DOWNSIDE-BETA PARENT: THE OTHER HALF OF RESEARCH `#545`'s THREE-WAY TEST.

ONE NODE CHANGES FROM `rv_semibeta_wedge_volquota`: the sign on `z(bM-)`. The window, K, the
(126-day volatility quintile x instrument type) quota, the market factor, the equal weighting,
the monthly grid and the warm-up branch are byte-identical, and the file is generated from that
one substitution.

WHY THE PAIR IS THE EXPERIMENT AND NEITHER ARM IS. `beta = bN + bP - bM+ - bM-` is an exact
identity. The downside-CAPM literature groups `bN` with `bM-` into a single "downside beta";
research `#545` reports that the two carry premiums of OPPOSITE sign, which would make that
grouping an average of a thing and its opposite. The two readings therefore make DIFFERENT
predictions about the same panel from the same daily bars, and the only way to separate them
is to run both groupings as books and compare:

    A pays, B null  -> the semibeta story survives on this panel
    neither pays    -> a US artefact; the decomposition carries nothing here
    both pay        -> a common level, i.e. the panel rather than the papers
    A null, B pays  -> refutes the asymmetry and supports the parent; no source predicts it

**The raw form of this test does not exist.** `bM-` is about six times smaller than `bN` on
this panel (cross-sectional means 0.089 against 0.557), so `bN - bM-` and `bN + bM-` are rank
correlated at **+0.842** with top-100 Jaccard **0.68**, and each is +0.95 to `bN` alone -- the
two "competing" hypotheses would have held one book. Standardising each component first is
what makes the contrast implementable, and it is also the faithful reading of a source whose
evidence is a cross-sectional regression with one coefficient per semibeta. In standardised
form the two arms are rank rho **+0.104** apart with top-100 Jaccard **0.142**.

ARM A's RESULT, WHICH THIS ARM IS NOW READ AGAINST. The wedge scored gross **+0.0600** --
exactly on its own pre-registered branch boundary, so uninformative on magnitude -- and sat at
the **18th percentile** of its own region- and type-matched null, against a pre-registered
40-90%. Its median random replica (+0.41) beat it (+0.361). So arm A's gross over the POOL is
schedule and composition rather than selection. **This arm is what says whether that verdict is
a property of the wedge or of the whole semibeta lineage on this panel**, and it is worth its
trial in either direction: a null here with a null there closes the lineage, while a PASS here
would mean the lab had been measuring a common level all along.

FREE PRE-TRIAL SCREEN (train 1997-2017; no Sharpe, skill, IC or forward return computed).

    quantity                                  value     arm A     reference
    coverage of eligible names                92.5%     92.5%
    score rank phi, month to month           +0.977    +0.956
    monthly book exit rate                    24.7%     18.9%     -> 5.92x train churn
    ETF share of the book                      7.4%      7.4%     eligible pool 7.1%
    US share of the book                      72.5%     79.2%     eligible pool 76.7%
    vol126 loading of held names             +0.190    +0.077     the raw score loads +0.851
    mom12-1 loading                          +0.059    -0.227
    trailing 250-day Sharpe loading          +0.002    -0.260
    ret21 (REV) loading                      +0.027    -0.075
    amihud126 loading                        +0.019    -0.093
    seasoning (price-history depth)          -0.008    +0.076
    logprice LEVEL loading                   -0.098    +0.140     returns only; no level read
    rank rho to board lead #16's score       -0.137    -0.026
    rank rho to #50's quietness score        -0.008    +0.050

**This arm is the cleaner of the two on every confound except volatility.** Arm A carries the
Econometrica co-drift bias as a -0.26 trailing-Sharpe and -0.23 momentum tilt; this arm carries
+0.002 and +0.059, because the bias enters `N-hat` and `M-hat` with OPPOSITE signs and adding
the standardised components cancels what subtracting them doubles. That is a prediction of the
theorem confirmed on the panel before either arm was run, and it means **a null here cannot be
blamed on the momentum rider that qualifies arm A.** The price is the volatility loading, +0.190
against arm A's +0.077, still far below the +0.851 the raw score carries.

PRE-REGISTERED PREDICTIONS, written before either arm ran (full text in the session's PREREG).
 - GROSS validation skill, three disjoint branches: **[-0.05, +0.05]** -> what the 51-country
   evidence predicts for the parent grouping; **above +0.06** -> the common level, not the
   asymmetry, is doing the work; **below -0.05** -> downside beta is negatively priced here,
   the sign 23 of 24 developed markets showed in that paper's alpha spreads.
 - CHURN: train **4.5-7.5x**, validation **6.0-13.0x**.
 - NULL PERCENTILE: above 90% only if gross exceeds +0.08, else 40-90%.
 - TRAIN SKILL is not predicted and was not screened.
 - **The statistic under test is the GROSS skill and the null percentile. The verdict is not
   the result.**

WHAT ARGUES AGAINST THE BOOK. The same three riders as arm A, minus the momentum one: the
parent object is the one with an explicit 51-country refutation behind it, so the null branch is
the favoured branch here and this arm is run to make the pair readable rather than in hope.
Daily bars remain the wrong frequency for the theory, by the source's own conclusion. And the
+0.190 volatility loading is the one axis on which this arm is dirtier than arm A, on a panel
where the risk axis has been measured as a null six separate ways.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from engine import data
from strategies.lib.calendar_peers import peer_quota_select

K = 100
WINDOW = 250      # trading days behind each of the four signed sums
MIN_OBS = 200     # of WINDOW
NQ = 5            # volatility quintiles the quota runs across
SIGN = +1.0       # the parent grouping: z(bN) + z(bM-).  -1.0 is the wedge.

STRATEGY = {
    "name": "rv_downside_beta_volquota",
    "family": "range-variance",
    "hypothesis": (
        "Holding the 100 eligible names with the highest standardised DOWNSIDE-BETA grouping "
        "z(bN) + z(bM-) over a trailing 250-day window -- the sum the downside-CAPM literature "
        "forms, every other node byte-identical to rv_semibeta_wedge_volquota and only the sign "
        "on z(bM-) changed -- earns GROSS validation skill inside [-0.05, +0.05], because the "
        "51-country test of downside beta finds its premium absent in the global pool, absent "
        "with the US removed and absent in developed markets, calling the US an exception, and "
        "this panel is about half US over validation; a gross reading above +0.06 instead says "
        "the COMMON LEVEL of the two semibeta components carries what the wedge arm measured "
        "rather than their asymmetry, which would make the result a property of this panel "
        "rather than of the decomposition."
    ),
    "track": "scout",
}


def _semibetas(prices, elig):
    """bN and bM- from the exact signed split of market beta.

    Returns only -- never a price level. Yahoo's as-of-fetch adjustment factor cancels in
    every ratio of two prices (the 2026-10-21/22 engine issue), so a book built from
    `pct_change` reads nothing non-causal, while the same book built from the level would.

    The market factor is the equal-weight return of the names ELIGIBLE that day: the exact
    benchmark skill is measured against, it names no instrument, and masking to the eligible
    set before the cross-sectional mean keeps the factor identical between a truncated and an
    untruncated run (the 2026-10-07 column-axis leak -- a column is in `prices` only once its
    name has been eligible, so any name eligible at date d is present in both runs).
    """
    r = prices.pct_change().where(elig)
    f = r.mean(axis=1, skipna=True)
    r_up, r_dn = r.clip(lower=0), r.clip(upper=0)
    f_dn = f.clip(upper=0)
    den = (f ** 2).rolling(WINDOW, min_periods=MIN_OBS).sum()

    def roll(frame):
        return frame.rolling(WINDOW, min_periods=MIN_OBS).sum()

    b_n = roll(r_dn.mul(f_dn, axis=0)).div(den, axis=0)
    b_m_minus = -roll(r_up.mul(f_dn, axis=0)).div(den, axis=0)
    return b_n, b_m_minus


def generate_weights(prices, aux, eligible=None):
    """The 100 eligible names with the highest z(bN) + SIGN * z(bM-), quota'd across
    (126-day volatility quintile x instrument type), equal-weighted, monthly."""
    elig = (eligible if eligible is not None
            else pd.DataFrame(True, index=prices.index, columns=prices.columns))
    elig = elig.reindex(index=prices.index, columns=prices.columns).fillna(False).astype(bool)
    kinds = data.instrument_types("pit")

    b_n, b_m_minus = _semibetas(prices, elig)
    # The quota axis: trailing realized volatility of log returns. A ratio, not a level.
    vol126 = np.log(prices).diff().rolling(126, min_periods=100).std()

    rows = {}
    for date in prices.groupby(pd.Grouper(freq="ME")).tail(1).index:
        live = elig.loc[date].to_numpy() & prices.loc[date].notna().to_numpy()
        names = prices.columns[live]
        if len(names) < 50:
            continue

        # Mask to the eligible names BEFORE anything cross-sectional is taken.
        n_leg = b_n.loc[date].reindex(names).dropna()
        m_leg = b_m_minus.loc[date].reindex(names).dropna()
        vol = vol126.loc[date].reindex(names).dropna()
        keep = n_leg.index.intersection(m_leg.index).intersection(vol.index)
        if len(keep) < 150:
            # Warm-up: hold the pool rather than cash (2026-10-15/16).
            if not rows:
                rows[date] = pd.Series(1.0 / len(names), index=names)
            continue

        def z(series):
            s = series.reindex(keep)
            return (s - s.mean()) / s.std()

        score = z(n_leg) + SIGN * z(m_leg)
        score = score.replace([np.inf, -np.inf], np.nan).dropna()
        if len(score) < 150:
            continue

        quintile = pd.qcut(vol.reindex(score.index), NQ, labels=False, duplicates="drop")
        cells = (quintile.dropna().astype(int).astype(str) + "|"
                 + pd.Series([str(kinds.get(n, "stock")) for n in quintile.dropna().index],
                             index=quintile.dropna().index))
        picked = peer_quota_select(score, cells, K)
        if len(picked) < 20:
            continue

        rows[date] = pd.Series(1.0 / len(picked), index=picked)

    if not rows:
        return pd.DataFrame(index=prices.index[:0], columns=prices.columns)
    out = pd.DataFrame(rows).T.reindex(columns=prices.columns).fillna(0.0)
    return out.sort_index()
