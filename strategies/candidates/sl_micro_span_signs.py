"""A REPLICATION of trial #28 with its one tuned number's influence removed.

THE OBJECT UNDER TEST IS A RECORD, NOT A HOPE. `sl_micro_span_masked` (#28) is
the v3 board's best non-`price-trend` result: validation skill +0.055
[-0.10, +0.20], 4th of the board, a mechanism of its own, the narrowest
positive-skill interval recorded here, and validation Sharpe 0.392 against its
own region-matched null's 0.399 bar -- the closest any v3 trial has come to the
gate that refused 22 of the first 24. `experiments/learnings.md` (2026-11-08/09)
also records that the identical book sits at the **2nd percentile** of its own
null on TRAIN, at every sleeve count tried, so the validation reading has no
train corroboration at all and is the whole of the evidence for the object.

WHY A REPLICATION AND NOT A VARIANT. The 2026-11-26 entry names this lab's only
replication instrument: *when a construction node carries a result, re-run it
with the node's free parameter replaced by a parameter-free rule.* It produced
the v3 record's only replication (`#47` from `#32`: a fixed log(3) cut replaced
by a cross-sectional median, gross +0.205 against +0.211 with 31% of the
holdings different). `#28`'s pipeline carries exactly one tuned constant,
`learned_span.RIDGE_ALPHA = 10.0`, and the parameter-free replacement is not a
different alpha -- sweeping alpha would be the parameter sweep `program.md`
forbids. It is to keep the identical walk-forward fit and aggregate its
coefficients by SIGN alone, discarding the magnitudes that alpha shrinks.

The decomposition is the lab's own. Fitted magnitudes are a weighting derived
from the selecting quantity, and `learnings.md` has measured that twice:
2026-10-15/16 (risk weighting inside a selected slice: +0.016 of train skill for
**-0.033** of validation skill, and `1/sigma^2`, the largest train skill ever
recorded under v3, was the cell that decayed worst) and 2026-11-04/05 (`bit` =
`top` to four decimals on all eight objects -- ordering inside the held slice
carries nothing, and the entry states it holds for *any* weighting derived from
the selecting score). Neither measurement reaches a weighting over FEATURES,
which is what a fitted linear coefficient vector is, so that is untested here.
The signs are still learned walk-forward from data strictly in the past, so
nothing hindsight-shaped is introduced by removing the magnitudes.

MATCHED NODES. Everything but the coefficient magnitudes: the same six features
(own-return autocorrelations at lags 1-6 over 504 PRINTED days lagged 21, ranked
over the eligible names only), the same horizon, the same protocol fill lag, the
same 12000-row release floor, the same fill-lagged cross-sectional rank target,
the same research-`#388` zero floor, and the same `third_moment.moment_book`
(K = 100, calendar-peer x 12-1-momentum-tercile quota, six overlapping monthly
sleeves). `strategies/lib/learned_span.py` is imported and not edited.

THE FLOOR MEANS THE SAME THING IN BOTH ARMS, which is the one matching
requirement that is not automatic. `#28` floors a ridge prediction whose target
is a centred cross-sectional rank, so the floor reads "predicted above-median
forward rank". Each feature here is a centred rank too, so the mean of the
signed features is centred on zero and the floor reads "the signed features say
above median". No intercept is added, because an intercept is a fitted magnitude
and that is the thing under test. See `strategies/lib/sign_span.py`.

PRE-REGISTERED BRANCHES, on validation GROSS skill (net plus the
`skill - skill_cost2x` bill; 2026-11-27 establishes `selection` = gross):
  (i) within 0.04 of `#28`'s  -> the FEATURE SET carries `#28` and the object has
      its first replication;
 (ii) below `#28`'s by more than 0.08 -> the FITTED MAGNITUDES carry it, `#28` is
      a ridge-calibration result rather than a feature-set result, and the
      handover must say so;
(iii) between -> unresolved at this design's resolution (2026-11-19 puts the
      within-cluster paired SE near 0.06 and found 0 of 10 of this lab's paired
      comparisons resolved at |t| > 1.96), and recorded as unresolved.
PRE-REGISTERED TURNOVER: `#28` was charged 2.48x on validation. A flatter
combination of the same six ranks moves its top-100 boundary at most as often,
so train 1.0-2.2x and validation 1.8-3.4x (2026-11-05/06's method: a range with
the wider split's churn in it, from this construction's own recorded ratio).
PRE-REGISTERED NULL PERCENTILE: `#28` read 86%; branch (i) implies 70-95% and
branch (ii) implies below 70%.

CONTAMINATION AND GUARDS. Both arms are functions of autocorrelations of
RETURNS, so the as-of-fetch back-adjustment factor of the 2026-10-18 /
2026-10-22 engine issues cancels algebraically and no stored LEVEL enters.
Returns are masked to days the name actually PRINTED, so the listing calendar
does not enter `rho_1` (the 2026-09-28 `%zero` artifact). Features are ranked
over the ELIGIBLE names only, which is the 2026-10-07 column-axis leak that
refused `sl_trend_span_wf` and `sl_ridge_six_features`; the header of the last
candidate in this family that the causality check refused was read before this
file was written, per the 2026-11-07/08 procedural rule.

NO TRAIN STATISTIC IS QUOTED IN EITHER DIRECTION as support for this file
(2026-11-28: `corr(train gross, validation gross)` is **-0.44** over the board,
and the standing rule is to quote neither sign). The case for the trial is that
the object being replicated is a recorded validation result with no replication
and one tuned number -- not that any screen likes it.
"""

from strategies.lib.sign_span import sign_score
from strategies.lib.third_moment import moment_book

STRATEGY = {
    "name": "sl_micro_span_signs",
    "family": "statistical-learning",
    "hypothesis": (
        "Replacing the walk-forward ridge's fitted coefficient MAGNITUDES by their SIGNS "
        "alone -- the mean of the six signed, centred, eligible-masked cross-sectional ranks "
        "of the own-return autocorrelations rho_k, k = 1..6, over 504 printed days lagged 21, "
        "with every other node of sl_micro_span_masked byte-identical (same features, same "
        "horizon, same protocol fill lag, same 12000-row release floor, same fill-lagged rank "
        "target, same zero floor, same K=100 calendar-peer x momentum-tercile quota in six "
        "overlapping monthly sleeves) -- leaves validation GROSS skill within 0.04 of #28's, "
        "because the fitted magnitudes are the only quantity the tuned constant RIDGE_ALPHA "
        "shapes and a weighting derived from the selecting quantity has twice been measured "
        "here to carry nothing out of sample; a gross reading more than 0.08 BELOW #28's "
        "instead says the board's best non-price-trend result is a ridge-calibration result "
        "rather than a feature-set result, which is a finding about the only object on this "
        "board that has ever come within 0.007 of its own random-selection null's bar."
    ),
    "track": "scout",
}


def generate_weights(prices, aux, eligible=None):
    """Six overlapping sleeves of the top-100 SIGN-AGGREGATED autocorrelation forecast,
    quota-allocated across calendar-peer x momentum-tercile cells. `#28` with the ridge's
    coefficient magnitudes replaced by their signs and nothing else changed."""
    return moment_book(prices, aux, eligible=eligible,
                       score_fn=sign_score("micro"), cells="mom")
