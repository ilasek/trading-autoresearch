"""THE SEMIBETA WEDGE: THE FIRST JOINT-SIGN OBJECT THIS LAB HAS TRADED.

WHAT THE OBJECT IS. Market beta is one number because it is one sum. Split each return
into its positive and negative parts and the sum splits four ways, exactly and at every
sampling frequency -- an identity, not a regression and not an approximation:

    beta = bN + bP - bM+ - bM-
    bN  = sum(r- f-)/sum(f^2)     the name falling with a falling market
    bP  = sum(r+ f+)/sum(f^2)     the name rising with a rising market
    bM- = -sum(r+ f-)/sum(f^2)    the name RISING while the market FALLS -- a hedge
    bM+ = -sum(r- f+)/sum(f^2)

The external-research folder's `#545` reports, in signs only, that `bN` carries a positive
cross-sectional premium and `bM-` a negative one, that the two positive-market components are
unpriced, and that the four jointly subsume "downside beta", which the downside-CAPM
literature forms as `bN + bM-` -- an average of a thing and its opposite, if the two premiums
really have opposite signs. No magnitude is imported from the folder, and the folder's own
notes are literature-derived and unverified here.

WHY THIS IS NOT THE `range-variance` FAMILY THE LAB ALREADY CLOSED. Every one of the nine
mechanisms screened in this family is a functional of the WIDTH of one name's return
distribution, and the 2026-08-31 verdict is that the level IS the survivorship artifact. The
semibetas are the first object here built from the JOINT SIGN PATTERN of two series. The lab's
own closure is an argument about widths and does not reach a co-moment.

WHAT THE FREE SCREEN REFUSED, WHICH IS HALF THE RESULT.

 (a) **The raw-difference form of `#545` is refused outright, by D2.** `bM-` is about six times
     smaller than `bN` on this panel (cross-sectional means 0.089 against 0.557), so adding or
     subtracting it barely moves the ordering:

         raw bN - bM-  vs  bN           rank rho +0.951   top-100 Jaccard 0.82
         raw bN + bM-  vs  bN           rank rho +0.960   top-100 Jaccard 0.82
         raw wedge     vs  raw parent   rank rho +0.842   top-100 Jaccard 0.68

     The semibeta story and the downside-CAPM story would have held the SAME BOOK, so the
     three-way test is not implementable in raw form. **The standardised form is, and it is
     also the faithful one**: the source's cross-sectional regression enters the semibetas as
     separate regressors with their own coefficients, which is a book on z(bN) -+ z(bM-), not
     on their raw sum. `z(bN) - z(bM-)` against `z(bN) + z(bM-)`: rank rho **+0.104**,
     top-100 Jaccard **0.142**. Two genuinely different books.

 (b) **The P-versus-N half is refused on the source's own theorem.** The companion result
     proves that with no jumps `plim P-hat = plim N-hat`, so the split a `bN`-versus-`bP` sort
     trades is first-order empty. Measured here at a 250-day window: rank rho(`bN`,`bP`)
     **+0.874**. No trial is spent on it, and no shorter window is tried either -- 21 daily
     bars is the noise-dominated case the source itself concedes when it rescues its own book
     with a lambda = 0.95 weight smoother set by fiat.

 (c) **Volatility is the live confound, and it is neutralised by construction rather than
     argued away.** Raw loadings on 126-day volatility are +0.774 for `bN` and +0.851 for the
     parent grouping; this lab has measured the whole risk axis as a null six separate ways, so
     an uncontrolled semibeta sort would be a high-volatility sort in costume. The quota across
     (vol quintile x instrument type) below, binding every month, takes the HELD book's vol126
     loading to **+0.077**. A retention band was tried first and **rejected**: at 3.7%/month
     exit it defeats the quota and the loading drifts back to +0.27.

FREE PRE-TRIAL SCREEN (train 1997-2017). No Sharpe, skill, IC or forward return was computed
for this object: the screen produced score-level statistics and contemporaneous characteristic
loadings only.

    quantity                                  value     reference
    coverage of eligible names                92.5%
    month-ends with a book                    236/264
    score rank phi, month to month           +0.956     a slow score, by design
    monthly book exit rate                    18.9%     -> 24 x exit = 4.54x train churn
    ETF share of the book                      7.4%     eligible pool 7.1%
    US share of the book                      79.2%     eligible pool 76.7%
    vol126 loading of held names             +0.077     the raw score loads +0.774
    mom12-1 loading                          -0.227     <- the rider; see below
    trailing 250-day Sharpe loading          -0.260     <- the rider; see below
    ret21 (REV) loading                      -0.075     the source DOES control this
    amihud126 loading                        -0.093
    seasoning (price-history depth)          +0.076     the panel's largest confound: absent
    logprice LEVEL loading                   +0.140     returns only; no level is read
    rank rho to board lead #16's score       -0.026
    rank rho to #50's quietness score        +0.050

The last two lines are the unusual ones: this score is near-orthogonal to both objects the
lab holds as references, so whatever it measures is a new bet on the board rather than a
relabelling of an old one.

PRE-REGISTERED PREDICTIONS, written before the run (full text in the session's PREREG).
 - GROSS validation skill, three disjoint branches: **above +0.06** -> the asymmetry is a real
   vol-neutral slow sort on this panel (and +0.062 is where this takes the family lead, given a
   forecast bill of 0.050); **[-0.05, +0.05]** -> null, consistent with the parent's premium
   being a US artefact on a panel ~50% US over validation; **below -0.05** -> the sort is
   signed against the source here.
 - CHURN: train **3.5-6.0x**, validation **5.0-11.0x**.
 - NULL PERCENTILE: above 90% only if gross exceeds +0.08, else 40-90%.
 - TRAIN SKILL is not predicted and was not screened.
 - **The statistic under test is the GROSS skill and the null percentile. The verdict is not
   the result.**

WHAT ARGUES AGAINST THE BOOK.
 (i) **The momentum rider, and it was predicted before it was measured.** The source's
     companion theorem gives the second-order bias of the estimator as proportional to the
     average spot Sharpe of the pair over the accumulation window, entering `N-hat` with a
     MINUS. So a high measured `bN` is mechanically tilted toward names whose own trailing
     Sharpe over the formation window was low. Measured: -0.260 against trailing 250-day
     Sharpe and -0.227 against 12-1 momentum. The source controls the past month's RAW return
     and `bN` survives; it does not control that return divided by its volatility, which is
     exactly what the theorem points at. **If this book pays, the reading is ambiguous between
     the semibeta wedge and a mild anti-momentum tilt, and the lesson line must say so.** It is
     reported rather than orthogonalised: 2026-10-24/25 measured that orthogonality in IC space
     buys IC and costs Sharpe, and a trailing-Sharpe quota cell would make 50 cells for K=100.
 (ii) The parent object fails internationally. The 51-country, 170-million-observation test of
     downside beta finds its premium absent in the global pool, absent with the US removed,
     absent in developed markets, in G10 and in G7, with the US called "an exception". This
     panel is ~77% US on train and ~50% on validation, so the honest prior for anything in
     this lineage on THIS panel is a null, which is why the null branch above is a real branch
     and not a formality.
 (iii) Daily bars are the wrong frequency for the theory. The source's own conclusion says
     building monthly semicovariances from daily returns "introduces a wedge between the infill
     asymptotic theory and the empirical measures". The 250-day window is chosen to put ~250
     observations behind each of the four sums rather than the ~21 a monthly construction would,
     and tonight's free sub-period measurement independently rules out the fast corner; but no
     daily construction is the object the theorem describes.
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
SIGN = -1.0       # the wedge: z(bN) - z(bM-).  +1.0 is the parent grouping.

STRATEGY = {
    "name": "rv_semibeta_wedge_volquota",
    "family": "range-variance",
    "hypothesis": (
        "Holding the 100 eligible names with the highest standardised realized-semibeta wedge "
        "z(bN) - z(bM-) over a trailing 250-day window -- bN the name's covariation with the "
        "pool on jointly negative days and bM- its covariation on days it rose while the pool "
        "fell, both from the exact four-way split of market beta -- quota-allocated across "
        "(126-day volatility quintile x instrument type) so the book's volatility and type mix "
        "match the eligible pool's, equal-weighted and rebalanced monthly, earns GROSS "
        "validation skill above +0.06, because the two components are claimed to carry premiums "
        "of OPPOSITE sign and the wedge is the long leg of both; a gross reading inside "
        "[-0.05, +0.05] instead says the premium does not survive on a panel that is only about "
        "half US, which is what the 51-country refutation of the parent downside-beta grouping "
        "predicts, and closes the asymmetry as a tradeable object on this panel."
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
