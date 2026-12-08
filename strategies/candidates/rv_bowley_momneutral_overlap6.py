"""The board lead's machinery with ONE node changed: the score is the QUARTILE
asymmetry of a name's own trailing daily-return distribution, momentum-neutralised.

WHAT IS NEW HERE, AND IT IS AN ESTIMATOR AND NOT A PREFERENCE STORY. Research
`#581` observed that this lab's shape nulls are nulls about one ESTIMATOR:
`skew252` is a standardised third sample MOMENT, and a third power of a 252-point
sample is dominated by its extremes. Bowley's coefficient
`SK2 = (Q3+Q1-2*Q2)/(Q3-Q1)` is the quartile version of the same quantity --
bounded in [-1,1], zero under symmetry, and a function of three order statistics
only, so no single observation can move it. That is also why it is not `MAX` and
cannot become `MAX`: it cannot see the sample maximum. The lottery /
skewness-preference neighbourhood is closed by [2026-12-07] and this candidate
does not re-open it; the claim is about the estimator, and the free screens below
are what distinguish the two.

THE FREE SCREENS, RUN BEFORE THIS FILE WAS WRITTEN (train only, 264 month-ends
hard-truncated at 2017-12-31 through `protocol.visible_frame`, characteristics and
rank correlations only -- no return scored anywhere). Full tables in
`strategies/lib/robust_shape.py` and tonight's journal entry; the four that decide
the candidate:

  (1) `#581`'s PRE-REGISTERED RULE SPLITS. `spearman(skew252, t3) = +0.826` is
      above its 0.8 threshold, so the existing `skew252` null TRANSFERS to
      L-skewness and that branch closes for free; `spearman(skew252, Bowley) =
      -0.023` is far below its 0.5 threshold, so Bowley is a characteristic this
      lab has never computed. The two "robust replacements" the folder offered are
      not one object -- they rank-correlate at +0.041 to each other.
  (2) IT CLEARS BOTH HALVES OF THE [2026-12-07] STANDING BOUND, which no prior
      functional of a name's own returns has done here: `rho` to the 252-day
      volatility LEVEL is **-0.081** (against `TK`'s -0.508), and its top-100 long
      leg sits at the random-overlap floor against the five-year reversal long leg
      (high 0.132 / low 0.154 against a 0.140 floor; `TK`'s was 0.435 on a 0.164
      floor, i.e. 2.65x).
  (3) `#583`(f)'s UNEQUAL-PRINT-COUNT CONFOUND IS MEASURED AND INERT. `rho` to the
      window's real-print count is +0.005; print-count tercile means span 0.205 of
      the cross-sectional sd; demeaning by count group leaves the ranking at
      +0.994. The leg additionally drops any name with fewer than 200 real prints
      in the 252-day window, so every scored name is ranked on a comparable count.
  (4) THE ONE AXIS IT CARRIES IS MOMENTUM AND IT IS NEUTRALISED. `rho` +0.362 to
      the trailing 252-day return, raw high-Bowley top-100 overlapping the
      momentum top-100 at 0.297 against a 0.175 floor. Ranking Bowley within
      terciles of that same 252-day return -- the lab's own mandated
      neutralisation operator, not a knob -- takes `rho` +0.362 -> +0.051 and both
      legs to the floor (0.191 / 0.164), at `rho` +0.908 to raw Bowley. Unlike
      [2026-12-07]'s `TKn`, the axis removed is the axis that was IDENTIFIED.

THE SIGN, AND IT IS MY READING OF ONE TIER-B SOURCE RATHER THAN A PREDICTION THE
FOLDER MAKES. `#582` records that nothing read sorts stocks on a Bowley
coefficient, so the folder supplies no sign and mandates a scout. The one
directional argument available: research `#580`'s source reports that only the
CENTRE of a return distribution is priced and that asymmetry is priced as a SHIFT
IN THE CENTRE -- sorting on a forecast mean pays more than sorting on a forecast
median, in every region, and the mean-median gap *is* the asymmetry. Bowley is
literally the median's position inside the interquartile range, so a HIGH Bowley
is a median sitting below the midhinge, i.e. the mean-above-median end. This arm
takes that end. The source is Tier B, 0 citations in two indexes, no journal DOI
and `validation_overlap: true` at the boundary, so the sign is discounted and NO
magnitude is imported from it; the companion arm
`rv_bowley_momneutral_negated` takes the other end, and the PAIR is the test.

PRE-REGISTERED, ALL FOUR CELLS, FROM THE FREE SCREENS AND NOT FROM HOPE.
 (i) **Breadth ~206 positions**, measured as the union of six consecutive
     formation picks on train (low leg 206.0, high leg 208.3) against the lead's
     143.5. This is the single thing most arguing against the book and it is a
     consequence of the score rather than a chosen knob: Bowley's top-100
     survival at six months is 0.404 against the old half's 0.71, so the six live
     sleeves overlap less and the book is wider. On the train panel's median 328
     scorable names that is 63% of the scorable set, so train selection is
     structurally diluted toward the pool and train skill near zero would be
     explained by breadth alone, not by the score.
 (ii) **Train ann_turnover 2.0-3.4x, validation 2.4-4.0x** (the lead: 1.32 /
     1.64), from (1 - 0.404)/6 = 0.099 of the book replaced per month against the
     lead's 0.048. At [2026-11-27]'s board-wide +111 bps of Sharpe per 1x of
     charged turnover that is a bill of **0.022-0.038** of skill against the
     lead's 0.011-0.018 -- still inside the cheap corner that cleared the gates,
     and an order of magnitude below the 11-13x fast books whose bills were ~0.13.
 (iii) **The null gate is the one I expect to bind, not the train gate.** The
     region-matched null inherits the schedule and so pays the same bill
     ([2026-11-27]), and a 206-name book out of a few hundred scorable has little
     room to beat its own replicas: I forecast a null percentile BELOW the 90th
     the gate wants, and say so before the run.
 (iv) **Mechanism: NEW, or the screens are wrong.** `rho` -0.08 to the volatility
     level, -0.06 to the five-year reversal score, +0.05 to momentum after
     neutralisation and a long leg at the random floor against both. If the engine
     clusters this book M1 anyway, the characteristic-space orthogonality did not
     transfer to return space -- which is itself the finding [2026-10-19/20] and
     [2026-11-06/07] would predict and which this file is the cleanest test of.

WHAT ARGUES AGAINST IT, PLAINLY. (a) Breadth, cell (i), and it is large.
(b) [2026-12-07] closed the functional-of-own-returns class in two axes and said
the class is not proven empty but that its content has gone to those two axes
every time; this is one more draw from it. (c) Bowley's disjoint-window
persistence is +0.021 at h=12 against the volatility level's +0.786, so the
characteristic is a window-specific draw rather than a persistent name attribute
-- that bears on whether it can be a PRICED attribute at all, and it is the
strongest free argument against this trial. It is recorded here rather than used
to refuse the trial, because persistence bounds turnover and attribute-hood, not
forward predictiveness, and a non-persistent score can still be priced (the lab's
own short-horizon objects are). (d) Scout track: no champion comparison, so no
holdout look and no forced stop.
"""

from __future__ import annotations

from strategies.lib.robust_shape import bowley_leg
from strategies.lib.slow_mix import slow_mix_book

STRATEGY = {
    "name": "rv_bowley_momneutral_overlap6",
    "family": "range-variance",
    "hypothesis": (
        "A long-only six-sleeve book holding the top 100 names by the within-"
        "trailing-252-day-return-tercile rank of Bowley's quartile asymmetry "
        "SK2 = (Q3+Q1-2*Q2)/(Q3-Q1) of a name's own trailing 252 daily returns, "
        "allocated across (trailing-trading-calendar peer x price-history-depth "
        "tercile x instrument type) cells and otherwise byte-identical to trial "
        "#58's machinery, records POSITIVE validation skill; because the lab's "
        "shape nulls were measured on a standardised third sample MOMENT and "
        "Bowley is a three-order-statistic estimator of the same quantity that "
        "rank-correlates -0.023 to it, -0.081 to the 252-day volatility level and "
        "sits at the random-overlap floor against the five-year reversal long leg "
        "on train, so it is the first functional of a name's own returns to clear "
        "both halves of the 2026-12-07 standing bound, and the one axis it does "
        "carry (+0.362 to the trailing 252-day return) is neutralised to +0.051. "
        "Pre-registered before the run: breadth about 206 positions (measured as "
        "the union of six consecutive formation picks) against the lead's 143.5, "
        "train turnover 2.0-3.4x and validation 2.4-4.0x from a six-month top-100 "
        "survival of 0.404, and a null percentile BELOW the 90th the gate wants, "
        "because a 206-name book out of a few hundred scorable names has little "
        "room to beat its own region-matched replicas. The sign is this agent's "
        "reading of one Tier-B source and is discounted: the companion negated arm "
        "is the test, and refutation of this hypothesis is a result either way."
    ),
    "track": "scout",
}


def generate_weights(prices, aux, eligible=None):
    """Six overlapping sleeves of the top-100 momentum-neutralised high-Bowley
    pick, quota-allocated, one sleeve reformed each month-end and held six months
    as shares. The emitted row is the whole book's drifted weights.
    """
    return slow_mix_book(prices, aux, eligible=eligible,
                         legs=[bowley_leg(prices, sign=1.0)])
