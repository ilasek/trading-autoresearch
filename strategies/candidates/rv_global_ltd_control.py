"""THE PAIRED CONTROL FOR THE WITHIN-MARKET OPERATOR — the identical lower-tail-dependence
book with the domestic leg replaced by the GLOBAL equal-weight eligible pool.

=====================================================================
WHAT THIS TRIAL IS FOR
=====================================================================

Trial `#63 rv_market_ltd_quota` finished at the **88th percentile** of its own
region-matched null (candidate 0.371, null median 0.311, 90% bar 0.379) with validation
skill **+0.034** and train skill **-0.07** — missing the null bar by 0.008 of Sharpe.
Decomposed with the standing identity `skill = selection + (null_median - pool)` at pool
+0.337: **selection +0.060, composition -0.026**. That is the largest selection term this
session produced and the composition term is NEGATIVE, i.e. the book's own geography is
worse than the benchmark's and the score is doing more work than the recorded skill shows.

**That number cannot be attributed without varying the one node research `#557` is about.**
Block A measured the two legs at SCORE level on 72 validation month-ends: the within-market
score reads rank rho +0.044 to an Asia (JP+HK) indicator and -0.109 to a US one; this
global-leg score reads **-0.440** and **+0.360**. The two agree at rank rho +0.728, so this
is a different book rather than a relabelling. Nothing in this lab has measured a
session-confound operator at BOOK level before.

Everything else is byte-identical: the one-parameter Clayton estimator from Kendall's tau,
the 252-day window, the 150-day overlap floor, zero-pinning at tau <= 0, the leave-one-out
leg, the three-month refresh, the (calendar peer x depth tercile) quota, K = 100, six
overlapping monthly sleeves, and the equal-weight pool held until the score exists.

=====================================================================
PRE-REGISTERED, BEFORE THE RUN (`experiments/prereg-2026-12-04.md`, amendment 3)
=====================================================================

**P13 — the two readings move in OPPOSITE directions, and the sign of each is pre-signed
from Block A plus the null's own definition.** Higher skill than +0.034 (point forecast
**+0.07**) and a LOWER null percentile than the 88th (point forecast **55th**). Mechanism:
the global score's -0.440 Asia / +0.360 US loadings make this book a US tilt; the
region-matched null replicates a book's region composition, so a geography bet cannot beat
its own null, while skill is measured against the WHOLE pool, where a US tilt paid over
2018-2023. Refutation: skill <= +0.034, or null percentile >= 88th.

**P14 — the decomposition names which term moves.** The composition term
`null_median - pool` turns positive (point forecast **+0.03**) and the selection term falls
below +0.060 (point forecast **+0.04**). Refutation: composition still negative, or
selection above +0.060.

**P15 — turnover** 1.0x-3.0x. Eleventh consecutive turnover pre-registration.

=====================================================================
WHAT THIS IS NOT
=====================================================================

It is not an argument that the global leg is a better score. `learnings.md` (2026-12-01)
makes a same-dated global dependence statistic on this panel an Asia score, and Block A
confirms it at -0.440. If this book scores HIGHER on skill while scoring LOWER against its
own null, that is the clean demonstration that **validation skill and the region-matched
null disagree about geography by construction**, and that a session reading skill alone
would have preferred the confounded book. If instead it scores lower on both, the within-
market operator is buying nothing at book level and `#557`'s favourable free reading does
not transport — which would close the vein, and would be the more useful outcome.

`strategies/lib/global_ltd.py` is a NEW file. `market_ltd.py` was not edited, because it is
already the source of recorded trial `#63`.
"""

from strategies.lib.global_ltd import global_ltd_book

STRATEGY = {
    "name": "rv_global_ltd_control",
    "family": "range-variance",
    "hypothesis": (
        "Replacing the conditioning leg of #63 rv_market_ltd_quota's Clayton lower-tail-"
        "dependence score -- the leave-one-out average of the name's own "
        "trailing-trading-calendar peer group -- with the GLOBAL leave-one-out "
        "equal-weight average of all eligible printing names, with every other node of the "
        "book byte-identical, RAISES validation skill above #63's +0.034 while LOWERING "
        "the region-matched null percentile below its 88th, because Block A measured the "
        "global-leg score at rank rho -0.440 to an Asia indicator and +0.360 to a US one "
        "against +0.044 and -0.109 for the domestic leg, so the global version is a US "
        "tilt; a geography tilt cannot beat a null that replicates the book's own region "
        "composition, while skill is measured against the whole pool, where a US tilt paid "
        "over 2018-2023. Skill at or below +0.034, or a null percentile at or above the "
        "88th, refutes this."
    ),
    "track": "scout",
}


def generate_weights(prices, aux, eligible=None):
    """Six overlapping sleeves of the top-100 GLOBAL-pool Clayton lower-tail-dependence
    names, quota-allocated across calendar-peer x depth-tercile cells."""
    return global_ltd_book(prices, aux, eligible=eligible)
