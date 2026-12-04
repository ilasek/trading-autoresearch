"""WITHIN-MARKET LOWER TAIL DEPENDENCE as a book — the operator this session validated for
free, now priced as the thing it would have to be used for.

=====================================================================
WHY THIS TRIAL EXISTS
=====================================================================

Block A of tonight's free work discharged research `#557`, the folder's own cheapest kill
switch on the whole tail-dependence vein, and it came back FAVOURABLE: measured on 72
validation month-ends, the within-market Clayton LTD score reads rank rho **+0.044** to an
Asia (JP+HK) indicator -- above |0.20| on 3% of dates -- while the IDENTICAL score computed
against the GLOBAL equal-weight pool reads **-0.440**, above |0.20| on 92% of dates (train:
-0.042 within, -0.460 global). `learnings.md` (2026-12-01) says any score built from the
sign agreement of same-dated returns on this panel is an Asia score, because a US close is
~15 hours after a Tokyo close of the same date. Conditioning each name on its OWN domestic
market puts both legs in the same session, and that is the first construction in this
folder that removes the confound BY DESIGN rather than by correcting the data, the estimator
or the book.

A validated operator is not a result. This prices it.

**Why a second trial tonight at all, and it is this lab's own rule rather than an appetite.**
The 2026-11-22 method entry establishes that declining an object on a FORECAST -- a predicted
null, a statistic short of a bar -- is the forbidden train-screen inference with the sign
flipped, and that "a lab whose only instrument is one it has measured to be uninformative
should spend trials, not screens." Tonight supplies a fresh instance pointing the same way:
trial 1 (`#62 rv_tailstate_loading_quota`) was pre-registered to lose on a free screen that
turned out to be an arithmetic error of mine, and it finished at the 56th percentile of its
null. The grounds I was inclined to decline this object on are the grounds that record
refuses.

=====================================================================
WHAT ARGUES AGAINST THE BOOK, STATED BEFORE THE NUMBER
=====================================================================

(i) **The source's own tradeable result is insignificant.** Weigert's sort on PAST lower
tail dependence is insignificant worldwide, worldwide-ex-US, in Europe and in Asia across
four panels, and becomes significant everywhere EXCEPT Asia only after dropping the top
within-country volatility decile. Asia is one of this panel's three blocs. That exclusion
is **not** applied here: `#563`(c) requires a candidate using it to carry both the
measurement-error argument and the confound argument, and the US source's GARCH-filter
robustness says volatility does not drive the contemporaneous dependence, so only one of the
two is available.

(ii) **Research `#558`, the owed redundancy measurement, is a soft fail and is reported as
one.** Its stated closure condition is landing where `bN - bM-` landed (rank rho +0.842,
Jaccard 0.68). Measured on validation: rank rho **+0.598 / Jaccard 0.192** to `#54
rv_semibeta_wedge_volquota`'s wedge `z(bN) - z(bM-)`, **+0.417 / 0.088** to `bN`, **-0.565 /
0.008** to `bM-`, **+0.114 / 0.036** to 126-day volatility, **+0.125 / 0.064** to tonight's
own tail-state loading. `#558` does not fire and D2 does not fire (bar +0.90) -- but about
36% of this score's rank variance is shared with an object the region-matched null already
refused at the 18th percentile. **That is the main argument against this book and it is
written here rather than discovered afterwards.**

(iii) Neither copula source models transaction costs and both say so.

(iv) The seat is unreachable by arithmetic (+0.64 of skill needed against a board best of
+0.124, 2026-11-18). This is a `scout`, run for the measurement.

=====================================================================
PRE-REGISTERED, BEFORE THE RUN (`experiments/prereg-2026-12-04.md`, amendment 2)
=====================================================================

**P9 — direction pre-signed from the source:** long the HIGH-LTD end (the risk-premium
direction). Forecast validation skill in **[-0.10, +0.06], point +0.00**, and a null
percentile **between the 20th and the 70th**. Refutation: outside either band.

**P10 — it is not a volatility sort in costume:** the entry set's mean 126-day volatility
within **1.15x** of the live set's, because the score's measured rank rho to 126-day
volatility is only +0.114.

**P11 — turnover** 1.0x-3.0x. Tenth consecutive turnover pre-registration.

**P12 — mechanism, and it is LABELLED AS DISCRIMINATING NOTHING in the same breath** (the
2026-12-02 rule (b)): the 2026-11-06/07 law `act_rho = +0.113 + 0.654*rank_rho` at the
measured rank rho +0.598 forecasts active-return rho **+0.504** against `#54`, with a
residual sd of 0.284 — i.e. the +0.50 clustering boundary with a 90% interval straddling it.
P(either side) is about one half, so this is recorded only so that whichever way it lands is
not presented as a test.

=====================================================================
ESTIMATOR, DEVIATIONS AND WHAT IS HELD FIXED
=====================================================================

The score is the CHEAP estimator and is labelled as one (`#560`(b)): a one-parameter Clayton
from Kendall's tau, `LTD = 2^(-1/theta)` with `theta = 2*tau/(1-tau)`, pinned at 0 for
tau <= 0. The faithful five-parameter convex-copula MLE is ~70,000 fits per call and is
outside the protocol's budget; the sources' own licence for the simplification is that their
copula-selection stage is weakly identified (modal combination chosen for ~6% of fits,
result stable across six fixed and four random combinations). It is a different estimator
from theirs and is never presented as theirs.

**Stated deviation:** the "domestic market" is the trailing-trading-calendar peer group
(purity 0.937-0.960 against the true listing region), because a candidate may not read
`engine.data.instrument_regions`. The leg is leave-one-out and a group must carry 10
printing names, without which the six single-name listing markets on this panel would read
tau = 1 by construction.

**Cost:** the tau is refreshed every third month-end and carried forward in between -- at
most a one-quarter staleness on a one-year estimator. CLAUDE.md's alternative ("give it
fewer rebalance dates rather than a cached fit nobody can audit") would put the book on a
quarterly grid, and a coarser rebalance grid is a measured phase lottery (2026-10-27/28), so
the staleness is paid instead of the grid. Measured runtime: 35.7s per call.

The book is the construction already measured here, node for node, and is the SAME one
trial 1 carries so the two objects are comparable: `peer_quota_select` at K=100 over
(calendar peer x depth tercile) cells, six overlapping monthly sleeves, ineligible names
pruned every month-end, pool held until the score exists. K, breadth and the sleeve count
are standing anti-candidates as routes to the null gate (2026-11-08/09) and none is varied.
`strategies/lib/market_ltd.py` is a NEW file; `tail_state.py` was not edited, because it is
already the source of a recorded trial.
"""

from strategies.lib.market_ltd import market_ltd_book

STRATEGY = {
    "name": "rv_market_ltd_quota",
    "family": "range-variance",
    "hypothesis": (
        "A long-only book holding the 100 eligible names with the highest WITHIN-MARKET "
        "lower tail dependence -- a one-parameter Clayton coefficient 2^(-1/theta), theta "
        "= 2*tau/(1-tau), from Kendall's tau between the name's daily return and the "
        "leave-one-out equal-weight average of its own trailing-trading-calendar peer "
        "group over 252 days, entered under a (calendar-peer x depth-tercile) quota and "
        "held in six overlapping monthly sleeves -- earns validation skill "
        "indistinguishable from zero against the equal-weight eligible pool, between "
        "-0.10 and +0.06 with a null percentile between the 20th and the 70th, because the "
        "within-market conditioning operator measurably removes this panel's session "
        "confound (rank rho +0.044 to an Asia indicator against -0.440 for the identical "
        "score on a global pool) so the score is not the geography bet that would have "
        "flattered or sunk it, while the forty-country source's own TRADEABLE sort on past "
        "lower tail dependence is insignificant worldwide, in Europe and in Asia; skill "
        "outside that band, or a null percentile outside the 20th-70th, refutes this."
    ),
    "track": "scout",
}


def generate_weights(prices, aux, eligible=None):
    """Six overlapping sleeves of the top-100 within-market Clayton lower-tail-dependence
    names, quota-allocated across calendar-peer x depth-tercile cells."""
    return market_ltd_book(prices, aux, eligible=eligible)
