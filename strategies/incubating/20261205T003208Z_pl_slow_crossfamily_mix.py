"""Two SLOW legs from two families, rank-mixed, in the board object's own book.

=====================================================================
THE CORNER, AND WHY IT IS EMPTY RATHER THAN CLOSED
=====================================================================

`portfolio-learning` has seven recorded v3 trials and every one of them carries a
FAST leg: train churn 4.6-5.3x, validation churn 11.7-13.6x, train skill -0.089 to
-0.144, and all of them GATE_FAIL on the train gate while sitting at the 95th-100th
percentile of their own null. `learnings.md` (2026-11-27) explains the split and
prices it board-wide on 47 trials:

    geography = null_median - pool = -0.0034 - 0.0102 * ann_turnover   R2 0.738
    cost bill                      = -0.0047 + 0.0111 * ann_turnover   R2 0.974

The null inherits the candidate's own SCHEDULE, so a random replica churning 12x
pays the same bill and falls below the fully-invested pool by it. That makes
`selection` a PRE-COST statistic (pearson +0.942 to gross skill) and the objective
a NET one -- so a mix can clear the null gate at the 100th percentile and still
fail the train gate on its bill alone, which is exactly what all seven did.

The corner nobody has occupied is a composite whose legs are ALL slow enough to be
held in six overlapping sleeves, so the book pays ~0.005 of bill instead of ~0.13.

=====================================================================
THE LEGS
=====================================================================

    leg                                      train skill  train turn  val null  trial
    old half, months -120..-61                  +0.057       1.32x      100%     #58
    falling share-turnover trend (r >= 24m)     +0.042       1.07x       66%     #19

Both are recorded, both have POSITIVE train skill, they live in different families,
and `learnings.md` (2026-10-28/29) records their rank rho as **-0.164** -- negative,
not merely small. The trend leg is "price-free by construction", so the 2026-10-22
back-adjustment contaminant in stored price LEVELS cannot enter it, and both legs
are measured negation-invariant in their own entries. No composite of them has been
run under any protocol version.

Construction: `pt_oldhalf_overlap6_typequota` (#58) byte-identical except the
score, which is the mean of the two legs' within-eligible percentile ranks. The
quota is (calendar peer group x price-history-depth tercile x instrument type),
which 2026-12-02 measures to be the minimum quota for a mixed stock/ETF panel.
`strategies/lib/window_mix.py`'s construction reproduced trial #58's recorded train
skill of +0.057 to three decimals in tonight's free block E, which is the
instrument validation for this file's book.

=====================================================================
PRE-REGISTERED, WRITTEN BEFORE ANY NUMBER FOR THIS BOOK EXISTED
=====================================================================

Tonight's free block E is the relevant prior and it is PESSIMISTIC. It rank-mixed
the old half with the recent half (-60..-1) -- a leg whose slice information ratio
is identical to the old half's (+0.337 vs +0.354) and whose slice ACTIVE returns
correlate -0.270 with it, i.e. a textbook second leg on every slice statistic this
lab owns -- and the mix LOST 0.046 of train gross skill, while the same leg
NEGATED lost only 0.014. So the measured price of a mix node on this construction
is negative, and the slice screen carries no reliable book-level sign.

  P1  train skill **+0.030**, range **[+0.010, +0.055]** -- the legs' average is
      +0.050 and block E's mix penalty is subtracted at about half its measured
      size, because the trend leg's standalone train skill is positive where the
      recent half's book was negative.
  P2  train turnover **1.2-1.5x** and bill (skill - skill_2x) **0.004-0.008**; the
      legs run 1.07x and 1.32x in this construction and the mix's score persistence
      is between them. This is a SCHEDULE forecast, which 2026-11-26 licenses.
  P3  validation skill **+0.04**, range **[-0.02, +0.09]** (legs +0.123 and +0.019).
  P4  the discriminating cell is the NULL PERCENTILE, and the three named outcomes
      are: **>= 90th with val skill >= +0.123** -> the slow-mix corner is real and
      leg count is not inert outside the fast-leg regime; **>= 90th with val skill
      in [+0.02, +0.12]** -> the mix is a diluted #58 and the corner is occupied and
      empty; **< 90th** -> a leg with positive standalone train skill is NEGATIVELY
      valued inside a rank mix, which with block E would be the second such
      measurement tonight and closes the rank-mix operator on this panel.
  P5  active-return rho to the M1/M3 stream will be HIGH (the old half is half the
      score), so this is not offered as a new mechanism and should not be read as
      raising `distinct_mechanisms`.

WHAT WOULD MAKE THIS WRONG RATHER THAN MERELY NEGATIVE. `learnings.md`
(2026-11-26) closed the ALLOCATION axis and measured LEG COUNT to be inert at a
fixed fast share; if the mix lands inside 0.008 of #58 the honest reading is that
the same inertness holds in the slow regime and no further point on this curve
should be bought. Neither leg clears the null gate alone except #58, so the mix has
no recorded right to clear it.
"""

from __future__ import annotations

from strategies.lib.slow_mix import old_half_leg, slow_mix_book, turnover_trend_leg

STRATEGY = {
    "name": "pl_slow_crossfamily_mix",
    "family": "portfolio-learning",
    "hypothesis": (
        "A book scored by the mean of the within-eligible cross-sectional percentile ranks "
        "of two SLOW legs from different families -- the negated mean monthly return over "
        "months -120..-61 (trial #58's score, train skill +0.057 at 1.32x churn) and the "
        "averaged normal score of log(mean share volume over the last r months / mean over "
        "the o months before) across the six (r, o) pairs with r >= 24, negated to buy "
        "falling turnover (trial #19's score, train skill +0.042 at 1.07x churn, rank rho "
        "-0.164 to the first leg) -- with the hundred highest scores quota-allocated across "
        "(trailing-trading-calendar peer group x price-history-depth tercile x instrument "
        "type) cells and held in six overlapping monthly sleeves, earns train skill above "
        "zero and sits above the 90th percentile of its own region-matched null on "
        "validation, because every recorded portfolio-learning composite failed the train "
        "gate on its cost bill rather than on its selection -- all seven carry a fast leg at "
        "4.6-13.6x churn against a board-wide price of +111 bps of Sharpe per 1x -- and both "
        "legs here are slow enough to be held in sleeves at a bill of about 0.005. Landing "
        "below the 90th null percentile instead would show that a leg with positive "
        "standalone train skill is negatively valued inside a rank mix, which closes the "
        "rank-mix operator on this panel."
    ),
    "track": "scout",
}


def generate_weights(prices, aux, eligible=None):
    """Six overlapping sleeves of the top-100 two-leg rank mix, quota-allocated
    across (calendar peer group x price-history-depth tercile x instrument type)."""
    return slow_mix_book(
        prices, aux, eligible=eligible,
        legs=[old_half_leg(prices), turnover_trend_leg(aux, sign=1.0)],
    )
