"""The single-leg arm that completes tonight's 2x2: is the OLD HALF load-bearing?

=====================================================================
THE CELL THIS FILLS
=====================================================================

Tonight's three recorded arms, one node apart in each direction:

    arm                                   train skill  val skill  null  churn tr/val
    #58 old half alone (own construction)    +0.057      +0.123   100%   1.32 / 1.64
    #65 old + trend                          +0.066      +0.081    97%   1.2  / 1.6
    #66 old + trend NEGATED                  +0.008      +0.028    77%   1.3  / 1.5
    #67 old + trend + Amihud                 +0.085      +0.002    66%   1.3  / 1.6
    THIS FILE: trend alone                       ?           ?       ?       ?

#66 established that the trend leg's CONTENT is load-bearing inside the mix: its
sign alone is worth +0.058 of train skill and +0.053 of validation skill. What no
recorded arm establishes is the other half of the same question -- whether the
OLD-HALF leg is load-bearing, or whether trial #65 is the turnover-trend leg with a
cheap passenger riding along. Only a byte-matched single-leg arm answers it.

WHY TRIAL #19 IS NOT THAT ARM. #19 (`lv_vol_trend_overlap6`, train skill +0.042,
validation skill +0.019 at the 66th null percentile, churn 1.07x / 1.3x) scores the
same leg but through `vol_trend_book`, whose quota cells are (peer group x
price-history-depth tercile) with **no instrument-type axis**. `learnings.md`
(2026-12-02) measures that axis to be the minimum quota for a mixed stock/ETF panel
and measures its effect on the board lead at -0.001 of skill -- small, but the whole
point of a one-node pair is that nothing else moves. This file runs the leg through
`slow_mix_book` itself, so every node except the leg list is shared with #65, #66
and #67.

=====================================================================
PRE-REGISTERED, WRITTEN BEFORE ANY NUMBER FOR THIS BOOK EXISTED
=====================================================================

  P1  train skill **+0.045**, range **[+0.020, +0.070]** -- #19's recorded +0.042
      plus the type axis, which #58-vs-#16 prices at about 0.001.
  P2  validation skill **+0.020**, range **[-0.030, +0.070]** -- #19's +0.019.
  P3  null percentile **below the 90th**, range **55th-85th** (#19 read the 55th and
      66th on its pair).
  P4  train turnover **1.0-1.4x**, bill **0.005-0.012**. A SCHEDULE forecast; the
      leg's persistence is recorded at phi 0.9953, the highest in the v3 record.
  P5  THE DISCRIMINATING CELL, both outcomes named before the run:
        - validation skill **>= +0.081** (trial #65's) -> the old-half leg is NOT
          load-bearing, trial #65 is the turnover leg with a passenger, and
          tonight's FAMILY_LEAD should be re-attributed to `liquidity-volume`
          rather than read as a cross-family two-signal result.
        - validation skill **<= +0.050** AND null **< 90th** -> BOTH legs are
          load-bearing. With #66 that would make trial #65 the first object in this
          lab's v3 record whose result is demonstrated to require two signals from
          two families, and the 2x2 would be complete: neither leg clears the null
          gate alone at the 90th, the mix does at the 97th, and flipping either leg
          breaks it.
        - in between, or null >= 90th with validation skill under +0.081, leaves the
          attribution undetermined and must be reported as undetermined.
  P6  RIDERS, STATED. (a) This arm is expected to GATE_FAIL on the null and that is
      not a failure of the design -- a control earns its place by being matched, not
      by scoring. (b) The engine will cluster it by active-return correlation; #19's
      stream is M3/M5 in earlier boards and #65 clusters as M1, so if this arm and
      #65 land in different mechanisms that is itself evidence that the old-half leg
      dominates #65's returns, independently of the skill comparison above.
      (c) This is the fourth `portfolio-learning` trial of the session. The per-family
      cap of 2 in `program.md` lifts at four distinct mechanisms and the leaderboard
      records **7**, so the cap is lifted by its own wording; the `price-trend` cap of
      2 is untouched and this session has spent **0** there.
"""

from __future__ import annotations

from strategies.lib.slow_mix import slow_mix_book, turnover_trend_leg

STRATEGY = {
    "name": "pl_slow_trendleg_alone",
    "family": "portfolio-learning",
    "hypothesis": (
        "Dropping the old-half reversal leg from pl_slow_crossfamily_mix -- leaving the "
        "falling-share-turnover leg alone, with K = 100, the (calendar peer group x "
        "price-history-depth tercile x instrument type) quota, the six overlapping monthly "
        "sleeves, the eligibility pruning and the warm-up rule all byte-identical to trials "
        "#65, #66 and #67 -- scores validation skill at or below +0.050 and below the 90th "
        "percentile of its own region-matched null, against the two-leg mix's +0.081 and "
        "97th, because BOTH legs are load-bearing: trial #66 already showed the turnover "
        "leg's sign is worth +0.058 of train skill, and this arm tests the other half of the "
        "same claim. Scoring at or above the mix's +0.081 instead would show the old-half leg "
        "is a passenger and that trial #65 belongs to liquidity-volume rather than being a "
        "cross-family two-signal result."
    ),
    "track": "scout",
}


def generate_weights(prices, aux, eligible=None):
    """`pl_slow_crossfamily_mix` with the old-half leg removed."""
    return slow_mix_book(
        prices, aux, eligible=eligible,
        legs=[turnover_trend_leg(aux, sign=1.0)],
    )
