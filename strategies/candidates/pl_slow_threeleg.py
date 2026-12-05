"""LEG COUNT in the SLOW regime: a third slow leg added to trial #65.

=====================================================================
THE QUESTION, AND WHY IT IS NOT ALREADY ANSWERED
=====================================================================

`learnings.md` (2026-11-26) closed the allocation axis and measured LEG COUNT to
be **inert**: going from three legs to two at a fixed fast share moved gross skill
by **0.000** and the bill by -0.005, and "a null leg at a fixed fast share is not
even ballast, it is free". Every book in that grid carried a FAST leg and churned
4.6-13.6x.

Tonight's pair says the slow regime does not behave that way. Trial #65 rank-mixed
two slow legs and landed **above** both of them on train, and trial #66 showed the
second leg's SIGN is worth +0.058 of train skill and +0.053 of validation skill:

    book                               train skill  val skill  null  churn tr/val
    #58 old half alone                    +0.057      +0.123   100%   1.32 / 1.64
    #19 turnover trend alone              +0.042      +0.019    66%   1.07 / 1.3
    #65 old + trend (signed)              +0.066      +0.081    97%   1.2  / 1.6
    #66 old + trend (NEGATED)             +0.008      +0.028    77%   1.3  / 1.5

So in the slow regime a leg's content is load-bearing, which is the premise leg
count was measured inert under and is not. This file adds a third slow leg.

THE THIRD LEG, and it is admitted on a repair rather than on its number. 126-day
Amihud illiquidity (trial #3) holds the board's highest recorded TRAIN skill,
**+0.084**, and scored the **0th** percentile of its own null on validation.
`learnings.md` (2026-10-13/14) attributes that to geography, not to noise: an
unconstrained illiquidity sort is half non-US against a pool three-quarters US on
train, and the whole-pool and region-matched readings of its own slice disagree in
opposite directions (+18.3 vs +46.8 bps/63d). The (peer x depth x type) quota is
built to remove that axis and the mix dilutes the leg to one third of the score.

=====================================================================
PRE-REGISTERED, WRITTEN BEFORE ANY NUMBER FOR THIS BOOK EXISTED
=====================================================================

The two-leg mix came in **+0.016 above** the linear prediction from its legs'
recorded train skill (+0.066 against a leg mean of +0.050) and **+0.010 above** it
on validation (+0.081 against +0.071). Both forecasts below carry that same
superadditive term forward once, not twice.

  P1  train skill **+0.075**, range **[+0.050, +0.100]** (leg mean +0.061 from
      +0.057 / +0.042 / +0.084, plus the measured +0.016).
  P2  validation skill **+0.040**, range **[-0.010, +0.090]** (leg mean +0.030 from
      +0.123 / +0.019 / -0.052, plus the measured +0.010).
  P3  train turnover **1.2-1.7x** and bill **0.008-0.016**. All three legs are
      levels or multi-year ratios; this is a SCHEDULE forecast, which 2026-11-26
      licenses, and the leg being added changes what the book HOLDS, which is where
      that entry warns churn forecasts fail -- hence the wide band.
  P4  null percentile **>= 90th**, range **85th-99th**.
  P5  THE DISCRIMINATING CELL. The two-leg mix scored train +0.066 / validation
      +0.081, and 2026-11-26's measured flatness band is **0.008**.
        - three-leg train skill **>= +0.074** AND validation **>= +0.089** -> leg
          count is NOT inert in the slow regime, which generalises tonight's pair
          and makes the slow-mix corner worth a fourth leg.
        - within **0.008** of #65 on BOTH -> leg count is inert here as well, the
          2026-11-26 result transports out of the fast regime, and this axis closes
          at two legs with no fourth point to be bought.
        - **below** #65 by more than 0.008 on either -> the Amihud leg is
          negatively valued even at one-third weight and after the quota, which
          would say the 2026-10-13/14 geography repair does not work inside a mix.
  P6  A RIDER I AM STATING BECAUSE IT WEAKENS THE DESIGN. `learnings.md` records
      ILLIQ at rank rho **-0.912** to region-relative log ADV and **-0.294 to
      -0.306** to the quiet-volume score, so this leg is NOT independent of the
      share-turnover leg the way the old half is. If the three-leg book lands flat,
      leg-count inertness and leg redundancy are both consistent with it and the
      result must be reported as not separating them.
"""

from __future__ import annotations

from strategies.lib.slow_mix import old_half_leg, slow_mix_book, turnover_trend_leg
from strategies.lib.slow_mix_illiq import illiquidity_leg

STRATEGY = {
    "name": "pl_slow_threeleg",
    "family": "portfolio-learning",
    "hypothesis": (
        "Adding a third slow leg -- the log 126-day Amihud illiquidity level lagged 21 "
        "trading days, trial #3's score, which holds the board's highest recorded train "
        "skill at +0.084 and scored the 0th percentile of its own null on validation on a "
        "geography bet the quota is built to remove -- to pl_slow_crossfamily_mix's "
        "percentile-rank mix, with the old-half reversal leg, the falling-share-turnover "
        "leg, K = 100, the (calendar peer group x price-history-depth tercile x instrument "
        "type) quota and the six overlapping monthly sleeves all byte-identical, raises train "
        "skill to +0.075 (range [+0.050, +0.100]) and validation skill to +0.040 (range "
        "[-0.010, +0.090]) above the 90th null percentile, because learnings.md measured LEG "
        "COUNT to be inert only in the fast-leg regime where every recorded composite "
        "churned 4.6-13.6x, while tonight's #65/#66 pair measured a slow leg's content to be "
        "worth +0.058 of train skill through its sign alone. Landing within 0.008 of #65 on "
        "both splits would instead transport the leg-count inertness result out of the fast "
        "regime and close this axis at two legs."
    ),
    "track": "scout",
}


def generate_weights(prices, aux, eligible=None):
    """`pl_slow_crossfamily_mix` with a third slow leg: 126-day Amihud illiquidity."""
    return slow_mix_book(
        prices, aux, eligible=eligible,
        legs=[old_half_leg(prices),
              turnover_trend_leg(aux, sign=1.0),
              illiquidity_leg(prices, aux, sign=1.0)],
    )
