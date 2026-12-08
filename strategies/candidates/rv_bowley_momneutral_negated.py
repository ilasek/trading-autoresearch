"""`rv_bowley_momneutral_overlap6` with the score's SIGN flipped and nothing else.

ONE NODE CHANGED, AND IT IS THE ONLY NODE THERE IS. This file is its parent with
`sign=1.0` -> `sign=-1.0` in the single leg. The window, the 200-print minimum,
the momentum-tercile neutralisation, K, HOLD, the quota cells, the pruning rule,
the warm-up rule and the monthly grid are byte-identical, and both arms go
through the same `strategies/lib/robust_shape.py` and `strategies/lib/slow_mix.py`.

WHY THE PAIR IS THE TRIAL RATHER THAN EITHER ARM. Research `#582` records that
nothing in the folder sorts stocks on a Bowley coefficient and reports a
portfolio, so **no source supplies a sign** and a direction invented after
looking at a result is not a hypothesis. The parent's sign is this agent's
reading of one Tier-B source (`#580`'s: only the centre of a return distribution
is priced, asymmetry is priced as a shift in the centre, a forecast-mean sort
beats a forecast-median sort in every region, and Bowley is the median's position
inside the interquartile range). That source carries `validation_overlap: true`
at the boundary, 0 citations in two indexes and no journal DOI. A reading that
thin deserves its mirror run, and the two arms together are the complete test of
a characteristic with no supplied sign.

WHAT THIS ARM CAN AND CANNOT ESTABLISH, STATED IN THE LAB'S OWN TERMS.
[2026-12-05] (trials #65-#68) is explicit that **negation invariance does not
establish that a leg earns its place** and that a leg is admitted on a
DROP-THE-LEG control, which for a single-score book is the equal-weight pool the
skill statistic already subtracts. So this pair is NOT a leg-admission test. What
it does establish, and what it is run for:

  * If the two arms land materially apart, the characteristic carries a DIRECTION
    on this panel and the sign is identified -- for the first time for any
    functional of a name's own return distribution here.
  * If they land together and both near zero, the characteristic is a null in
    either direction and the estimator branch of `#581` closes at book level. That
    closes the whole non-moment-functional vein the 2026-12-07 research session
    opened, because `t3` is already closed on tonight's +0.826 relabelling and
    `l2` on its +0.989 one.

Either outcome is a result, and the second is the one that costs the lab the
least to know.

PRE-REGISTERED, BEFORE THE RUN, AND THE PARENT'S CELLS CARRY OVER BY
CONSTRUCTION. (i) Breadth **208 positions** (the high-leg union measured on train
was 208.3 against the low leg's 206.0, so the two arms are breadth-matched to
within two names and the comparison is not a breadth comparison).
(ii) **Turnover within 0.2x of the parent's**: the two legs' six-month top-100
survivals were measured at 0.404 (low) and 0.401 (high), i.e. the sign does not
change the churn, which is what makes this pair clean in the one dimension
[2026-11-27] prices at +111 bps per 1x. (iii) **|d(skill)| small.** I forecast the
two arms within 0.06 of each other, because tonight's screens found the
characteristic orthogonal to everything the lab has priced and its disjoint-window
persistence is +0.021 at h=12 -- a window-specific draw rather than a persistent
name attribute. A material separation refutes that forecast and is the more
interesting outcome. (iv) Scout track: no champion comparison, no holdout look,
no forced stop.
"""

from __future__ import annotations

from strategies.lib.robust_shape import bowley_leg
from strategies.lib.slow_mix import slow_mix_book

STRATEGY = {
    "name": "rv_bowley_momneutral_negated",
    "family": "range-variance",
    "hypothesis": (
        "Flipping the sign of rv_bowley_momneutral_overlap6's single score -- so "
        "the book holds the LOW end of the within-momentum-tercile rank of "
        "Bowley's quartile asymmetry of a name's own trailing 252 daily returns, "
        "every other node byte-identical through the same two library files -- "
        "leaves validation skill within 0.06 of the parent arm's; because the "
        "free train screens found the characteristic rank-correlated -0.023 to "
        "the sample third moment, -0.081 to the volatility level, +0.051 to "
        "momentum after neutralisation and at the random-overlap floor against the "
        "five-year reversal long leg, with a disjoint-window persistence of +0.021 "
        "at twelve months against the volatility level's +0.786, so it is a "
        "window-specific draw rather than a persistent priced attribute and should "
        "carry no direction. The arms are breadth-matched (measured 206.0 against "
        "208.3 positions) and churn-matched (six-month top-100 survival 0.404 "
        "against 0.401), so a material separation would identify a sign for the "
        "first time for any functional of a name's own return distribution on this "
        "panel, and no separation closes the estimator branch of research #581 at "
        "book level -- which, with t3 already closed on a +0.826 relabelling of "
        "skew252 and l2 on a +0.989 relabelling of the 252-day volatility, closes "
        "the whole non-moment-functional vein."
    ),
    "track": "scout",
}


def generate_weights(prices, aux, eligible=None):
    """The parent's book with the score negated: six overlapping sleeves of the
    top-100 momentum-neutralised LOW-Bowley pick, quota-allocated.
    """
    return slow_mix_book(prices, aux, eligible=eligible,
                         legs=[bowley_leg(prices, sign=-1.0)])
