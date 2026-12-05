"""A third SLOW leg for `slow_mix`: the 126-day Amihud illiquidity LEVEL.

A new file rather than an edit, because `strategies/lib/slow_mix.py` now has
recorded trials against it (#65 `pl_slow_crossfamily_mix` FAMILY_LEAD and #66
`pl_slow_crossfamily_negleg`) and editing it in place would silently change an
already-measured strategy. The construction is imported from it unchanged.

WHY THIS LEG. `lv_illiq_peer_neutral_band` (trial #3) holds the highest TRAIN
skill ever recorded on the v3 board, **+0.084**, measured at +94.2 bps/63d and
t +5.75 on train and positive in both train sub-periods -- and it scored the
**0th** percentile of 200 region-matched replicas on validation.
`learnings.md` (2026-10-13/14) decomposes that failure rather than leaving it as
noise: an unconstrained illiquidity sort is about half non-US against a pool that
is three-quarters US on train, so it "pays for the premium with an opposite-signed
geography bet", and the whole-pool and region-matched readings of the same slice
disagree by 28 bps/63d in opposite directions (+18.3 whole-pool, +46.8
region-matched, the reverse of the seasoning score's error). The peer x depth x
type quota in `slow_mix_book` is built to remove exactly that axis, and in a
three-leg rank mix the leg carries one third of the score rather than all of it.

So this leg is admitted on a stated repair of a recorded failure, not on its train
number. `learnings.md` records its rank correlations: ILLIQ rank-correlates -0.912
with region-relative log ADV (it IS the size/liquidity axis), -0.294 to -0.306
against the quiet-volume score, and the zero-return-days variant is "the same
mechanism in a different costume and is refuted with it" -- so this leg is NOT
independent of the share-turnover trend leg in the way the old half is, and that is
stated here rather than discovered later.
"""

from __future__ import annotations

import pandas as pd

from strategies.lib.features import amihud_illiquidity

ILLIQ_WINDOW = 126     # trading days, the window trial #3 used
ILLIQ_LAG = 21         # trading days, so the score is clear of the decision day


def illiquidity_leg(prices: pd.DataFrame, aux: dict, sign: float = 1.0):
    """Trial #3's score: log mean(|daily return| / dollar volume) over 126 days,
    lagged 21 trading days. A HIGH value is an ILLIQUID name, which is the signed
    direction (`sign = -1` buys the liquid half instead -- `learnings.md`
    2026-10-13/14 explicitly forbids flipping this sign to chase validation).
    """
    frame = amihud_illiquidity(prices, aux["dollar_volume"], window=ILLIQ_WINDOW)
    frame = frame.shift(ILLIQ_LAG)

    def leg(date, names):
        rows = frame.loc[:date]
        if not len(rows):
            return pd.Series(dtype=float)
        v = rows.iloc[-1].reindex(names).dropna()
        return (float(sign) * v) if len(v) else pd.Series(dtype=float)

    return leg
