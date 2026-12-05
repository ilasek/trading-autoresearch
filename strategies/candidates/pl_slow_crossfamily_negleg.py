"""The negation control for `pl_slow_crossfamily_mix`: one node, one sign.

=====================================================================
WHAT THIS DECIDES
=====================================================================

`pl_slow_crossfamily_mix` (trial #65, FAMILY_LEAD) rank-mixed two slow legs and
scored train skill **+0.066** against its legs' recorded **+0.057** (#58, old half)
and **+0.042** (#19, falling share-turnover trend), validation skill **+0.081** at
the **97th** percentile of its own region-matched null, train churn 1.2x. It is the
first `portfolio-learning` object in the v3 record to pass every gate and the first
object outside `price-trend` to clear the null gate and the train-skill gate
together.

Two readings of that are observationally identical on one book, and they point in
opposite directions for everything the lab does next:

  (A) THE SECOND LEG'S CONTENT IS LOAD-BEARING. Falling share turnover carries
      cross-sectional information that the old half does not (rank rho -0.164), so
      the mix is a genuine two-signal result and the cross-family slow-mix corner
      is worth deepening.

  (B) THE SECOND LEG'S CONTENT IS IRRELEVANT AND THE GAIN IS VARIANCE REDUCTION.
      Averaging the old half's ranks with ANY cheap, orthogonal second ranking
      shrinks the book's active risk and the sleeve schedule keeps the bill flat, so
      the gain would be an arithmetic property of the mix OPERATOR rather than
      evidence for this leg. `learnings.md` (2026-11-26) already measured LEG COUNT
      to be inert at a fixed fast share and a null leg to be "not even ballast, it
      is free", and v1's trials #73/#74 found a union book's second slot
      "content-insensitive". Under (B) trial #65 is not evidence about turnover at
      all, and the operator -- not the leg -- is what should be carried forward.

This file changes exactly one character of the mix: the trend leg's sign. It buys
names whose share turnover is RISING instead of falling. Everything else -- the old
half leg, the percentile-rank mix, K = 100, the (calendar peer group x
price-history-depth tercile x instrument type) quota, the six overlapping monthly
sleeves, the eligibility pruning, the warm-up rule -- is byte-identical, and the
negated leg has the same coverage, the same cross-sectional support and the same
score persistence as the leg it replaces, because it IS that leg times -1.

`learnings.md` (2026-10-28/29) records the trend leg's standalone negation at train
skill **-0.075** against **+0.050** for the signed version, so the negation is known
to be strongly negative on its own. That is what makes this a test rather than a
coin flip.

=====================================================================
PRE-REGISTERED, WRITTEN BEFORE ANY NUMBER FOR THIS BOOK EXISTED
=====================================================================

  P1  train skill **-0.005**, range **[-0.035, +0.030]**, on the arithmetic that two
      averaged rankings of recorded standalone skill +0.057 and -0.075 land near
      their mean if the mix is linear in its legs' content.
  P2  train turnover **1.1-1.5x** and bill **0.008-0.014**; the negated leg has the
      identical persistence, so the SCHEDULE should not move. A churn reading
      outside that band would mean the sign changes what the book HOLDS enough to
      change how often it trades, which 2026-11-26 warns is where churn forecasts
      fail.
  P3  validation skill **+0.01**, range **[-0.06, +0.06]**.
  P4  THE DISCRIMINATING CELL, and both outcomes are named before the run:
        - train skill **>= +0.050** AND null **>= 90th** -> reading (B). The second
          leg's content is irrelevant, trial #65 is not evidence about share
          turnover, and the mix OPERATOR is the transferable object. This is the
          more valuable outcome and the one I expect LESS.
        - train skill **<= +0.030** AND null **< 90th** -> reading (A). The content
          is load-bearing and the cross-family slow mix is a real two-signal result.
        - anything else leaves the attribution undetermined and must be reported as
          undetermined rather than resolved toward whichever reading is tidier.
  P5  This is a CONTROL, not a challenger. It is expected to score worse than trial
      #65 and its value is entirely in the comparison; a FAMILY_LEAD verdict here
      would itself be evidence for reading (B) and should be read that way rather
      than as a result about rising turnover.

Rank rho between this book's score and trial #65's is NOT 1 or -1: both share the
old-half leg, so the two scores agree on half their input by construction. That is
the point of a one-node pair and is why the comparison is informative where two
unrelated books' difference would not be.
"""

from __future__ import annotations

from strategies.lib.slow_mix import old_half_leg, slow_mix_book, turnover_trend_leg

STRATEGY = {
    "name": "pl_slow_crossfamily_negleg",
    "family": "portfolio-learning",
    "hypothesis": (
        "Flipping the sign of the second leg of pl_slow_crossfamily_mix -- so the book buys "
        "names whose multi-year share turnover is RISING rather than falling, with the "
        "old-half reversal leg, the percentile-rank mix, K = 100, the (calendar peer group x "
        "price-history-depth tercile x instrument type) quota and the six overlapping monthly "
        "sleeves all byte-identical -- drops train skill to at or below +0.030 and the "
        "validation null percentile below the 90th, from +0.066 and the 97th, because the "
        "falling-turnover leg's cross-sectional CONTENT is what the mix is earning: "
        "learnings.md records that leg's standalone train skill at +0.050 signed against "
        "-0.075 negated, and two averaged rankings should land near the mean of their legs' "
        "content. Landing at or above +0.050 of train skill and at or above the 90th "
        "percentile instead would show the second leg's content is irrelevant and the gain is "
        "variance reduction from averaging in any cheap orthogonal ranking -- which would "
        "make trial #65 evidence about the mix OPERATOR rather than about share turnover, and "
        "is the outcome that matters more even though I expect it less."
    ),
    "track": "scout",
}


def generate_weights(prices, aux, eligible=None):
    """`pl_slow_crossfamily_mix` with the turnover-trend leg negated."""
    return slow_mix_book(
        prices, aux, eligible=eligible,
        legs=[old_half_leg(prices), turnover_trend_leg(aux, sign=-1.0)],
    )
