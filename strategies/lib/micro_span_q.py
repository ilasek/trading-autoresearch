"""The OWN-RETURN AUTOCORRELATION SPAN AT SAMPLING INTERVAL `q` — research `#547`'s
horizon-invariance instrument applied to the one object on the v3 board that is live.

NEW FILE, not an edit. `strategies/lib/learned_span.py` holds the `q = 1` version
(`micro_features`) and is left byte-identical, because `#28 sl_micro_span_masked` is a
recorded trial that imports it.

=====================================================================
WHAT THIS IS, AND WHY THE SAMPLING INTERVAL IS THE RIGHT KNOB
=====================================================================

`#28` prices the span `rho_k = corr(r_t, r_{t-k})`, `k = 1..6`, over 504 printed days
lagged 21, and it is the best non-`price-trend` result in the v3 record (validation skill
+0.055, the board's narrowest positive interval, a mechanism of its own). Two recorded
facts leave its content unidentified:

  * `rho_1` IS Roll's implied effective spread and reads +0.0003 at t +0.05 — a measured
    null (`learnings.md`, 2026-11-07/08);
  * "whatever is there is not in any single lag" — none of the six clears |t| = 1.4.

So the span is either MICROSTRUCTURE at the daily sampling instant (bid-ask bounce, a
non-synchronous close, the discreteness of a one-day return) or SLOW DIFFUSION (genuine
multi-period mean reversion or continuation in the name's own path). Research `#547` is
the instrument that separates them and it has never been run here on anything: a
distortion originating in the sampling instant is **bounded in the sampling interval `q`**
while a signal term grows with `q`, so the distortion's share of the statistic falls like
`1/q`. `#547`'s own instruction is to read **the TREND in `q`, not the level**.

`q` is therefore not a tuning knob. It is the axis along which the two competing
explanations of a recorded number make opposite predictions, and the recorded `q = 1`
reading supplies one of the three points for free.

=====================================================================
THE ESTIMATOR, AND WHY IT USES OVERLAPPING `q`-RETURNS
=====================================================================

`rho_k^(q) = corr(r^(q)_t, r^(q)_{t-kq})` where `r^(q)_t = P_t/P_{t-q} - 1`.

The `q`-returns are formed on the DAILY grid, so a 504-day window still contributes
~504 - (6+1)q observations rather than the ~504/q a non-overlapping grid would give. The
overlap induces dependence between neighbouring observations and so inflates the
estimator's variance relative to its nominal degrees of freedom; it does not bias the
autocorrelation being estimated. The alternative — non-overlapping sampling — would leave
24 observations at `q = 21`, at which `rho_6` is not estimable at all, and would confound
the horizon test with a collapse in sample size. The overlap is the choice that keeps the
`q = 1`, `5`, `21` readings comparable, which is the whole point of a profile.

Spacing convention: lag `k` means `k` FULL `q`-periods, i.e. a shift of `k*q` days. At
`q = 1` this reduces to `learned_span.micro_features` exactly, which is the identity the
profile's first point needs.

RELATION TO A REFUSED OBJECT, stated rather than discovered later. The Lo-MacKinlay
**variance ratio** at any horizon is a standing anti-candidate (`learnings.md`,
2026-11-09/10). A variance ratio is a function of the VARIANCE of overlapping
`q`-returns and imposes its own sign; this is the six-coefficient AUTOCORRELATION term
structure at spacing `q`, with the signs learned walk-forward. Related, not the same.

Every other node is imported from `learned_span` rather than restated, so the arms stay
matched to `#28` on the required own history (504 days), the feature lag (21), the
printed-day mask, mask-before-ranking, the ridge alpha, the release floor, the horizon
and the tradeable-from-the-fill target.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from . import features as F
from . import walkforward as W
from .learned_span import (
    MICRO_LAGS,
    MICRO_WINDOW,
    MICRO_LAG,
    HORIZON,
    FILL_LAG,
    RIDGE_ALPHA,
    MIN_TRAIN_ROWS,
    tradeable_rank_target,
)


def _elig_frame(prices: pd.DataFrame, eligible) -> pd.DataFrame:
    if eligible is None:
        return pd.DataFrame(True, index=prices.index, columns=prices.columns)
    return (eligible.reindex(index=prices.index, columns=prices.columns)
            .fillna(False).astype(bool))


def _masked_rank(frame: pd.DataFrame, elig: pd.DataFrame) -> pd.DataFrame:
    """Row-wise rank over the ELIGIBLE names only, centred on zero.

    `features.xs_rank` is causal in the time axis and NOT in the column axis, and under
    protocol v2/v3 `visible_frame` drops columns that have not yet been eligible — so a
    truncated frame holds fewer names and every rank in every earlier row shifts. Masking
    BEFORE ranking is the fix, and it is the lesson the causality check refused two
    candidates in this family for (`learnings.md`, 2026-10-07 and 2026-11-07/08).
    """
    return F.xs_rank(frame.where(elig)) - 0.5


def micro_features_q(q: int):
    """Feature family: `rho_k` at sampling interval `q`, cross-sectionally ranked.

    Returns are masked to days the name actually PRINTED (`volume` is not forward-filled,
    so a NaN there is a closed listing market). Without the mask a run of forward-filled
    holiday zeros would put the listing calendar straight into the statistic, which is the
    `%zero` artifact `learnings.md` records on 2026-09-28.
    """
    if q < 1:
        raise ValueError("q must be >= 1")

    def _features(prices: pd.DataFrame, aux: dict | None = None,
                  eligible=None) -> dict[str, pd.DataFrame]:
        elig = _elig_frame(prices, eligible)
        # The `q`-day return is formed on the SAME price frame `learned_span` uses and
        # then masked to days the name PRINTED, so that at `q = 1` this reduces to
        # `learned_span.micro_features` byte-for-byte on the real panel, holidays
        # included. (Masking the prices instead of the return would drop the
        # across-holiday observation and break that identity.)
        rq = prices / prices.shift(q) - 1.0
        if aux is not None and "volume" in aux:
            printed = aux["volume"].reindex(index=rq.index, columns=rq.columns).notna()
            rq = rq.where(printed)
        w, mp = MICRO_WINDOW, MICRO_WINDOW // 2
        m = rq.rolling(w, min_periods=mp).mean()
        v = rq.rolling(w, min_periods=mp).var(ddof=0)
        out: dict[str, pd.DataFrame] = {}
        for k in MICRO_LAGS:
            prod = (rq * rq.shift(k * q)).rolling(w, min_periods=mp).mean()
            with np.errstate(divide="ignore", invalid="ignore"):
                rho = (prod - m * m) / v.where(v > 0)
            out[f"rho{k}q{q:02d}"] = _masked_rank(
                rho.shift(MICRO_LAG).clip(-1.0, 1.0), elig)
        return out

    return _features


def learned_score_q(q: int, floor: bool = True):
    """A `moment_book`-compatible score function for the `q`-spaced span.

    Signature matches `third_moment.moment_book`'s expectation
    (`score_fn(prices, aux, eligible=, window=, sign=)`); `window` and `sign` are
    accepted and ignored, because this score's window is the feature family's own and
    its six signs are learned walk-forward.
    """
    feats = micro_features_q(q)

    def _score(prices, aux=None, eligible=None, window=None, sign: float = 1.0):
        panels = feats(prices, aux, eligible)
        dates = W.rebalance_dates(prices)
        fc = W.walk_forward_scores(
            panels,
            tradeable_rank_target(prices, eligible, HORIZON, FILL_LAG),
            dates,
            HORIZON + FILL_LAG,
            W.ridge_fit_predict(RIDGE_ALPHA),
            min_train_rows=MIN_TRAIN_ROWS,
        )
        if floor:
            fc = fc.where(fc > 0.0)             # research `#388`(ii)
        return fc.reindex(index=prices.index, columns=prices.columns)

    return _score
