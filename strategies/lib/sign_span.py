"""SIGN-ONLY aggregation of a walk-forward learner's features: the replication
instrument for `sl_micro_span_masked` (trial #28).

WHY THIS FILE EXISTS. `#28` is the board's best non-`price-trend` object --
validation skill +0.055 [-0.10, +0.20], its own mechanism, the narrowest
positive interval on the board, and the closest any v3 trial has come to the
random-selection null's bar (0.392 against 0.399). `experiments/learnings.md`
also records that it has **no train support whatever** (2026-11-08/09: the same
book sits at the 2nd percentile of its own region-matched null on train), so the
validation number is the only evidence there is for it. The file it runs through
carries exactly one tuned constant: `learned_span.RIDGE_ALPHA = 10.0`.

The 2026-11-26 entry establishes this lab's only replication instrument, and it
is a rule about construction nodes rather than about scores: *when a construction
node carries a result, re-run it with the node's free parameter replaced by a
parameter-free rule.* That is how `#47` replicated `#32` -- a fixed log(3) cut
replaced by a cross-sectional median -- and it is the only replication in the v3
record.

For a penalised linear model the parameter-free decomposition is already named
by the lab's own findings. The FITTED MAGNITUDES are the tuned content: they are
what `alpha` shrinks, and `learnings.md` has twice measured that a weighting
derived from the selecting quantity buys nothing out of sample (2026-10-15/16,
risk weighting inside a selected slice: +0.016 of train skill for -0.033 of
validation skill; 2026-11-04/05, `bit = top` to four decimals on all eight
objects, which is the IC-side proof and holds for *any* weighting derived from
the selecting score). The SIGNS are the robust content, and they are still
learned walk-forward from data strictly in the past, so replacing the magnitudes
by signs removes a tuned number without introducing hindsight.

WHAT IS AND IS NOT HELD FIXED. Everything except the coefficient magnitudes:
the same six features from `learned_span.micro_features` (own-return
autocorrelations at lags 1-6 over 504 PRINTED days, lagged 21, ranked over the
eligible names only), the same `MICRO_WINDOW`, the same `MICRO_LAG`, the same
`HORIZON`, the same `FILL_LAG`, the same `MIN_TRAIN_ROWS` release floor, the
same fill-lagged cross-sectional rank target, the same `#388` zero floor, and
the same `third_moment.moment_book` book (K = 100, calendar-peer x
12-1-momentum-tercile quota, six overlapping monthly sleeves). `learned_span` is
IMPORTED, never edited -- `CLAUDE.md` forbids editing an existing `lib` file
because a promoted candidate keeps importing it.

THE FLOOR MEANS THE SAME THING IN BOTH ARMS, which is the one non-obvious
matching requirement. `#28` floors the ridge's prediction at zero, and the
ridge's target is a cross-sectional rank centred on zero, so "above the floor"
reads "the model predicts an above-median forward rank". Each feature here is
also a centred rank (`learned_span._masked_rank` subtracts 0.5), so the MEAN of
the signed features is centred on zero too and "above the floor" reads "the
signed features say above median". No intercept is added: an intercept would be
a fitted magnitude, which is the thing under test.

ALPHA-INVARIANCE IS CHECKABLE AND IS CHECKED, not assumed. `coefficient_signs`
reports the per-fold sign vector at several `alpha`, so a session can see
whether the signs this score aggregates are themselves a function of the tuned
constant. If they are not, the arm isolates the magnitudes exactly.

CONTAMINATION. Both arms are functions of autocorrelations of RETURNS, so the
as-of-fetch back-adjustment factor `D_i(t)` of the 2026-10-21/22 engine issue
cancels algebraically and no stored LEVEL enters either score.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from strategies.lib import learned_span as L
from strategies.lib import walkforward as W


def sign_fit_predict(alpha: float = L.RIDGE_ALPHA):
    """`walkforward.walk_forward_scores`-compatible learner that keeps the ridge
    fit's coefficient SIGNS and discards its magnitudes.

    Deterministic, closed-form, single-threaded and seedless, exactly as
    `walkforward.ridge_fit_predict` is -- the causality check compares holdings
    at 1e-6 and reads non-determinism as a peek.
    """
    from sklearn.linear_model import Ridge

    def _fit_predict(x_train: np.ndarray, y_train: np.ndarray, x_pred: np.ndarray):
        model = Ridge(alpha=alpha, fit_intercept=True, solver="cholesky")
        model.fit(x_train, y_train)
        signs = np.sign(model.coef_)
        n = max(int(np.count_nonzero(signs)), 1)
        return x_pred @ signs / n

    return _fit_predict


def sign_score(family: str, floor: bool = True, alpha: float = L.RIDGE_ALPHA):
    """A `third_moment.moment_book`-compatible score function: `learned_span`'s
    feature family, aggregated by the walk-forward fit's signs alone.

    `window` and `sign` are accepted and ignored, as `learned_span.learned_score`
    accepts and ignores them: this score's window is the feature family's own and
    its direction is learned.
    """
    def _score(prices, aux=None, eligible=None, window=None, sign: float = 1.0):
        panels = L.FAMILIES[family](prices, aux, eligible)
        fc = W.walk_forward_scores(
            panels,
            L.tradeable_rank_target(prices, eligible, L.HORIZON, L.FILL_LAG),
            W.rebalance_dates(prices),
            L.HORIZON + L.FILL_LAG,
            sign_fit_predict(alpha),
            min_train_rows=L.MIN_TRAIN_ROWS,
        )
        if floor:
            fc = fc.where(fc > 0.0)             # research `#388`(ii), as in `#28`
        return fc.reindex(index=prices.index, columns=prices.columns)
    return _score


def coefficient_signs(prices, aux, family: str, eligible=None,
                      alphas=(1.0, 10.0, 100.0), stride: int = 1) -> pd.DataFrame:
    """DIAGNOSTIC, not used by any book: the per-fold coefficient sign vector at
    several `alpha`, so the alpha-invariance of the signs can be read rather than
    assumed. Scores no returns.

    `stride` subsamples the fold grid (every `stride`-th rebalance date). It is a
    cost control on a diagnostic and never touches a book: the score a candidate
    trades always refits on every date, because `walk_forward_scores` owns that
    grid, not this function.
    """
    from sklearn.linear_model import Ridge

    panels = L.FAMILIES[family](prices, aux, eligible)
    target = L.tradeable_rank_target(prices, eligible, L.HORIZON, L.FILL_LAG)
    dates = W.rebalance_dates(prices)
    names = sorted(panels)
    index = target.index
    pos = {d: i for i, d in enumerate(index)}
    gap = L.HORIZON + L.FILL_LAG

    rows = []
    for d in dates[::max(int(stride), 1)]:
        i = pos.get(d)
        if i is None:
            continue
        upto = index[: max(i - gap + 1, 0)]
        if len(upto) == 0:
            continue
        xs = pd.concat([panels[n].loc[upto].stack().rename(n) for n in names], axis=1)
        ys = target.loc[upto].stack()
        frame = xs.join(ys.rename("_y"), how="inner").dropna()
        if len(frame) < L.MIN_TRAIN_ROWS:
            continue
        x, y = frame[names].to_numpy(), frame["_y"].to_numpy()
        rec = {"date": d, "n_rows": len(frame)}
        for a in alphas:
            m = Ridge(alpha=a, fit_intercept=True, solver="cholesky").fit(x, y)
            rec["signs_%g" % a] = "".join("+" if c > 0 else "-" for c in m.coef_)
            if a == L.RIDGE_ALPHA:
                rec["coef_abs_spread"] = float(np.max(np.abs(m.coef_)) / max(np.min(np.abs(m.coef_)), 1e-12))
        rows.append(rec)
    return pd.DataFrame(rows)
