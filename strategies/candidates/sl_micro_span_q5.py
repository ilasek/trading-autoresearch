"""ARM 1 OF THE HORIZON PROFILE — `#28`'s own-return autocorrelation span resampled to
WEEKLY spacing (`q = 5`), everything else held byte-identical.

=====================================================================
THE QUESTION, AND WHY IT IS A SCORE QUESTION AND NOT A KNOB
=====================================================================

`#28 sl_micro_span_masked` is the best non-`price-trend` result in the v3 record
(validation skill +0.055, the board's narrowest positive-skill interval, its own
mechanism M7, and validation Sharpe 0.392 against a 0.399 null bar). Tonight's free
census adds the one new fact about it: of the 57 scored v3 objects it is the **only** one
whose information ratio RISES when 2022 is removed (+0.219 -> +0.389), and the only one
whose leave-one-year-out skill spread per unit of active risk (1.72) is materially below
the board's median (2.72). Every other positive object on the board, the five
`price-trend` leaders included, goes negative ex-2022.

But the span's CONTENT is unidentified, and the record says so twice:

  * `rho_1` IS Roll's implied effective spread and reads **+0.0003 at t +0.05** — a
    measured null (`learnings.md`, 2026-11-07/08);
  * "whatever is there is not in any single lag" — none of the six clears |t| = 1.4;
  * and the same book sits at the **2nd percentile** against its own region-matched null
    on TRAIN with a negative edge (2026-11-08/09), so the validation reading has no
    corroboration anywhere.

So `#28` is either MICROSTRUCTURE at the daily sampling instant — bid-ask bounce, the
non-synchronous close, the discreteness of a one-day return — or SLOW DIFFUSION in the
name's own path. Those two readings are not separable at `q = 1`, which is why the
recorded number has sat uninterpreted for four weeks.

Research `#547` is the instrument that separates them, it is the folder's **#1 owed item
for four consecutive nights**, and it has never been run here on anything. A distortion
originating in the sampling instant is **bounded in the sampling interval `q`** while a
signal term grows with `q`, so the distortion's share falls like `1/q`. `#547`'s own
instruction is to read **the TREND in `q`, not the level**. The recorded `q = 1` point is
free, so two arms buy a three-point profile.

This is a SCORE change, which is what the standing 2026-11-06/07 rule demands ("spend
trials on scores, not on construction nodes"; same-score pairs correlate at active-return
rho +0.909 and construction deltas do not transfer). `q` is not a tuning knob: it is the
axis along which the two competing explanations of a recorded number make OPPOSITE
predictions.

=====================================================================
WHAT IS HELD FIXED — EVERY NODE EXCEPT THE SAMPLING INTERVAL
=====================================================================

Imported from `strategies/lib/learned_span.py` rather than restated, so no drift is
possible: the six lags `k = 1..6`, the 504-day estimation window, the 21-day feature lag,
the printed-day mask, mask-before-ranking, the closed-form ridge at alpha 10, the
12000-row release floor, the 21-day horizon, `FILL_LAG = 1`, and the tradeable rank
target measured FROM THE FILL. The book is `moment_book`'s K=100
(trailing-trading-calendar peer group x 12-1-momentum tercile) quota in six overlapping
monthly sleeves with `#388`'s zero floor — byte-identical to `#28`.

`strategies/lib/micro_span_q.py` is a NEW file; `learned_span.py` was not edited, because
`#28` is a recorded trial that imports it. **Verified before this file was written: at
`q = 1` the new feature family reproduces `learned_span.micro_features` to 0.000e+00 on a
panel carrying holiday gaps and forward-filled prices**, which is the identity the
profile's first point requires.

ESTIMATOR NOTE. `q`-returns are formed on the DAILY grid (overlapping), so a 504-day
window still contributes ~504 - 7q observations instead of the ~504/q a non-overlapping
grid would give. The overlap inflates the estimator's variance relative to its nominal
degrees of freedom and does not bias the autocorrelation being estimated;
non-overlapping sampling would leave 24 observations at `q = 21`, where `rho_6` is not
estimable at all, and would confound the horizon test with a collapse in sample size.

RELATION TO A REFUSED OBJECT, stated rather than discovered later. The Lo-MacKinlay
**variance ratio** at any horizon is a standing anti-candidate (2026-11-09/10). A variance
ratio is a function of the VARIANCE of overlapping `q`-returns and imposes its own sign;
this is the six-coefficient AUTOCORRELATION term structure at spacing `q` with the signs
learned walk-forward. Related, not the same. `#28`'s **sleeve count / breadth / K** are
separately refused as routes to the null gate (2026-11-08/09, measured on this very span
at H = 6/2/1, z -1.96/-0.34/-1.25, non-monotone); none of them is varied here.

=====================================================================
PRE-REGISTERED, BEFORE THE RUN (see `experiments/prereg-2026-12-03.md`)
=====================================================================

P1 is called for the MICROSTRUCTURE branch: `S(5) < S(1) = +0.055` and `S(21) < S(5)`,
because the one lag with a named mechanism lives at `q = 1` and the span has no train
support, which is what a sampling-instant artifact looks like. **A flat or rising profile
refutes this and will be reported as refuted.** P2: engine validation turnover 2.0-4.0x
(`#28` recorded 2.48x). P3 (D2): score-level rank rho to `#28`'s own forecast below +0.90
on train month-ends — measured before the run; at >= +0.90 the arm is withdrawn as a
relabelling rather than run. P4: no new mechanism — both arms are predicted to cluster
with `#28` (M7) at active-return rho >= +0.50.

WHAT ARGUES AGAINST THE BOOK, stated here rather than after the number.
 (i) The seat is unreachable by arithmetic: the gate needs +0.64 of skill against a board
     best of +0.124 (2026-11-18). This is a `scout` and is run for the profile, not for
     the board.
 (ii) `#28`'s own validation reading is one of 57 that `rank_trials.py` cannot separate
     from each other, and the 2026-11-04/05 anti-candidate forbids treating it as a
     property of its mechanism. It is used here ONLY as the `q = 1` point of a profile.
 (iii) Lengthening `q` costs own-history coverage: `rho_6` at `q = 21` needs 126 extra
     days, which under protocol v2 silently selects longer-standing index members
     (research `#559`'s general screen). The `q = 5` arm carries 30 extra days and is the
     cheaper of the two on that axis.
"""

from strategies.lib.micro_span_q import learned_score_q
from strategies.lib.third_moment import moment_book

STRATEGY = {
    "name": "sl_micro_span_q5",
    "family": "statistical-learning",
    "hypothesis": (
        "Resampling #28 sl_micro_span_masked's six own-return autocorrelations from daily "
        "to WEEKLY spacing -- rho_k = corr(r^(5)_t, r^(5)_{t-5k}) for k = 1..6 over the "
        "same 504 printed days lagged 21, with every other node of the book "
        "byte-identical -- LOWERS validation skill below #28's recorded +0.055, because "
        "research #547's horizon-invariance argument says a distortion originating in the "
        "sampling instant is bounded in the sampling interval while a signal term grows "
        "with it, so a span whose only named mechanism is Roll's bid-ask bounce at k = 1 "
        "and which has no train support should decay as the interval lengthens; a flat or "
        "rising reading instead would identify the span as slow diffusion and is the "
        "outcome that refutes this hypothesis."
    ),
    "track": "scout",
}


def generate_weights(prices, aux, eligible=None):
    """Six overlapping sleeves of the top-100 walk-forward weekly-spaced
    autocorrelation-span forecast, quota-allocated across calendar-peer x
    momentum-tercile cells."""
    return moment_book(prices, aux, eligible=eligible,
                       score_fn=learned_score_q(5), cells="mom")
