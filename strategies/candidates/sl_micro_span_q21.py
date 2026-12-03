"""ARM 2 OF THE HORIZON PROFILE — `#28`'s own-return autocorrelation span resampled to
MONTHLY spacing (`q = 21`), everything else held byte-identical.

This file is the long end of the profile whose motivation, held-fixed node list,
estimator note, refused-object relation and pre-registration are set out in full in
`sl_micro_span_q5.py`. Read that header first; it is not restated here, and the two arms
differ in exactly one number.

WHY TWO ARMS AND NOT ONE. Research `#547`'s instruction is to read the **TREND** in the
sampling interval `q`, not the level, and a trend is not a thing one point can show. With
`#28`'s recorded `q = 1` reading supplying the first point for free, `q = 5` and `q = 21`
make three, which is the minimum that can distinguish:

    monotone decreasing in q   -> the span is the daily sampling instant
                                  (bid-ask bounce / non-synchronous close / one-day
                                  return discreteness), and `#28`'s +0.055 is an artifact
                                  of where the clock was read
    flat in q                  -> the span is slow diffusion; the content survives
                                  aggregation and `#28` is about the price path
    rising in q                -> the content is LONGER-horizon than `#28` samples, and
                                  the daily version understates it

`q = 21` is the arm that carries the test's weight, because `1/q` at q = 21 leaves a
sampling-instant distortion at ~5% of its daily share, while a slow-diffusion term is
undiminished. It is also the arm that pays the most for the reading: `rho_6` at monthly
spacing reaches back 126 days further than `#28` does, so under protocol v2 it selects
longer-standing index members slightly harder (research `#559`'s general screen, named in
arm 1's objection (iii)). That cost is one-signed and is stated before the run rather
than discovered in the verdict.

PRE-REGISTERED, BEFORE THE RUN, same as arm 1 and signed for the microstructure branch:
`S(21) < S(5) < S(1) = +0.055`. A flat or rising profile refutes it and will be reported
as refuted.
"""

from strategies.lib.micro_span_q import learned_score_q
from strategies.lib.third_moment import moment_book

STRATEGY = {
    "name": "sl_micro_span_q21",
    "family": "statistical-learning",
    "hypothesis": (
        "Resampling #28 sl_micro_span_masked's six own-return autocorrelations from daily "
        "to MONTHLY spacing -- rho_k = corr(r^(21)_t, r^(21)_{t-21k}) for k = 1..6 over "
        "the same 504 printed days lagged 21, with every other node of the book "
        "byte-identical -- lowers validation skill further than the weekly arm does, "
        "giving a profile monotone decreasing in the sampling interval, because research "
        "#547's horizon-invariance argument leaves a sampling-instant distortion at about "
        "a twentieth of its daily share at this interval while a genuine slow-diffusion "
        "term would be undiminished; a flat or rising profile refutes this and identifies "
        "the span as a property of the price path rather than of the sampling clock."
    ),
    "track": "scout",
}


def generate_weights(prices, aux, eligible=None):
    """Six overlapping sleeves of the top-100 walk-forward monthly-spaced
    autocorrelation-span forecast, quota-allocated across calendar-peer x
    momentum-tercile cells."""
    return moment_book(prices, aux, eligible=eligible,
                       score_fn=learned_score_q(21), cells="mom")
