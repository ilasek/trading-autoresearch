"""The QUARTILE asymmetry of a name's own trailing daily-return distribution,
neutralised on the one axis it was measured to carry.

WHY THIS FILE EXISTS, AND IT IS AN ESTIMATOR OBJECT RATHER THAN A PREFERENCE
STORY. `learnings.md` (2026-12-07) closed the functional-of-own-returns class in
the two places its content had always gone -- the trailing volatility LEVEL and
the five-year reversal long leg -- and left the class itself explicitly not
proven empty, with a standing bound: measure any new functional's rank
correlation to the volatility level and its top-K overlap with the reversal long
leg before writing it. Research `#581` supplied the one principled reason to
look again, which is that the lab's shape nulls are nulls about a particular
ESTIMATOR: `skew252` is a standardised third sample MOMENT, and a third power of
a 252-point sample is not a robust statistic.

Bowley's coefficient is the quartile version of the same quantity:

    SK2 = (Q3 + Q1 - 2*Q2) / (Q3 - Q1)

bounded in [-1, 1], zero under symmetry, and -- the property that makes it a
different object rather than a different number for the same object -- a
function of three order statistics only, so no single extreme observation can
move it at all. That is also why it is NOT `MAX` and cannot become `MAX`: it
cannot see the sample maximum.

WHAT WAS MEASURED BEFORE THIS FILE WAS WRITTEN (free, train only, 264 month-ends
truncated at 2017-12-31 through the protocol's own view, characteristics and rank
correlations only, no return scored anywhere):

    mean spearman over 264 train month-ends        mean       t
    skew252 ~ L-skewness t3                      +0.826   +302     <- a relabelling
    skew252 ~ Bowley SK2                         -0.023      -4     <- a different object
    Bowley  ~ L-skewness t3                      +0.041      +6
    l2 (L-scale) ~ 252d volatility               +0.989  +3700     <- a relabelling
    Bowley  ~ 252d volatility                   -0.081     -12
    Bowley  ~ five-year reversal score           -0.057     -12
    Bowley  ~ window real-print count            +0.005     +1.5
    Bowley  ~ trailing 252-day RETURN            +0.362     +38     <- the one axis

    top-100 long-leg Jaccard vs the five-year reversal long leg
      high Bowley 0.132   low Bowley 0.154   random-overlap floor 0.140

So `#581`'s pre-registered rule SPLITS: `t3` is above its 0.8 threshold and the
existing `skew252` null transfers to it, while Bowley is at -0.02 and is a
characteristic this lab has never computed. Bowley also clears BOTH halves of
the [2026-12-07] standing bound -- -0.08 to the volatility level, and a long leg
at the random-overlap floor against the reversal leg -- which no previous
functional of a name's own returns has done here. `#583`(f)'s unequal-print-count
confound was measured and is inert: print-count tercile means span 0.205 of the
cross-sectional sd and demeaning by count group leaves the ranking at rho +0.994.

THE ONE AXIS IT DOES CARRY IS MOMENTUM, AND IT IS NEUTRALISED HERE. rho +0.362 to
the trailing 252-day return, and the raw high-Bowley top-100 overlaps the momentum
top-100 at 0.297 against a 0.175 floor (1.70x). Ranking Bowley WITHIN terciles of
that same 252-day return -- the lab's own mandated neutralisation operator, not a
knob -- takes rho +0.362 -> +0.051 and both legs' overlap with the momentum long
leg to the floor (high 0.191, low 0.164, floor 0.175), while leaving the ranking
at rho +0.908 to raw Bowley. Unlike [2026-12-07]'s `TKn`, the axis removed here is
the axis that was identified, which is what makes the operator the right one
rather than merely a real one.
"""

from __future__ import annotations

import pandas as pd

WINDOW = 252      # trading days of daily returns in the formation window
MIN_OBS = 200     # real prints required inside WINDOW
MOM_BINS = 3      # terciles of the trailing WINDOW-day return


def bowley_frames(prices: pd.DataFrame) -> pd.DataFrame:
    """Daily simple returns. Row t uses rows t-1 and t only, so slicing this at a
    decision date is causal."""
    return prices.pct_change(fill_method=None)


def bowley_leg(prices: pd.DataFrame, sign: float = 1.0, neutralise: bool = True):
    """A `slow_mix_book` leg: (date, names) -> Series on a subset of `names`,
    HIGH = buy.

    The score is `sign` times the within-momentum-tercile percentile rank of
    Bowley's quartile asymmetry of the name's own trailing `WINDOW` daily
    returns. Only rows at or before `date` are read; names with fewer than
    `MIN_OBS` real prints in the window are dropped, so every scored name is
    ranked on a comparable count (`#583`(f)).
    """
    ret = bowley_frames(prices)

    def leg(date, names) -> pd.Series:
        win = ret.loc[:date, ret.columns.intersection(pd.Index(names))].iloc[-WINDOW:]
        if len(win) < MIN_OBS:
            return pd.Series(dtype=float)
        cnt = win.notna().sum()
        keep = cnt[cnt >= MIN_OBS].index
        if len(keep) < 50:
            return pd.Series(dtype=float)
        win = win[keep]
        q1 = win.quantile(0.25)
        q2 = win.median()
        q3 = win.quantile(0.75)
        spread = q3 - q1
        sk2 = ((q3 + q1 - 2.0 * q2) / spread).where(spread > 0)
        sk2 = sk2.dropna()
        if len(sk2) < 50:
            return pd.Series(dtype=float)
        if not neutralise:
            return sign * sk2
        # The identified axis: the trailing WINDOW-day return over the same window.
        px = prices.loc[:date, sk2.index]
        mom = (px.iloc[-1] / px.iloc[-WINDOW] - 1.0).reindex(sk2.index).dropna()
        sk2 = sk2.reindex(mom.index)
        if len(sk2) < 50:
            return pd.Series(dtype=float)
        try:
            bins = pd.qcut(mom.rank(method="first"), MOM_BINS, labels=False)
        except ValueError:
            bins = pd.Series(0, index=mom.index)
        return sign * sk2.groupby(bins).rank(pct=True)

    return leg
