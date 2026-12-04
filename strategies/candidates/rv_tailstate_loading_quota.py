"""THE AGGREGATE TAIL STATE of the cross-section, priced as a firm-level loading — research
`#566`, the one legal candidate shape in the tail-risk cluster, run after its two gating
free screens both failed to close it.

=====================================================================
WHY THIS TRIAL EXISTS, AND WHY IT IS THE FOLDER'S DECISION AND NOT A HUNCH
=====================================================================

`research/SUMMARY.md`'s primary aim for this session names the order verbatim: run `#547`,
then `#557`, then `#564` and `#565`, "the cheapest kill switches now on the shelf", and
states that "nothing in tonight's cluster licenses a trial". `#547` was discharged on
2026-12-03. The other three were run tonight as free blocks BEFORE this file existed, and
**not one of them fired on its own stated ground**:

  * `#557` asked whether the WITHIN-MARKET conditioning operator removes the region
    loading that the 2026-12-01 learnings headline puts on every same-dated sign-agreement
    score. Measured on validation: the within-market Clayton LTD score reads rank rho
    **+0.044** to an Asia (JP+HK) indicator, above |0.20| on 3% of dates; the IDENTICAL
    score against the global equal-weight pool reads **-0.440**, above |0.20| on 92%.
    The operator is real, so the vein does not close there.
  * `#564` asked whether a pooled monthly tail exponent on this panel is a TAIL state or a
    REGION state. The three bloc series correlate at a mean pairwise **+0.503** on
    validation, inside the source's own 0.38-0.87 benchmark band, and the largest
    correlation of any bloc series with its own bloc's realised cross-sectional dispersion
    is **+0.230**. `#566`'s expected failure (iii) does not fire.
  * `#565` is the screen the folder says "decides whether a trial is owed at all": if the
    loading is strongly correlated with beta or volatility, the family closes. Measured on
    validation, mean rank rho **+0.045** to 252-day pool beta, **-0.059** to Garman-Klass
    volatility, **-0.059** to price-history depth, with top-100 Jaccards 0.087 / 0.086 /
    0.034 against a ~0.057 random-overlap floor. That is the cleanest novelty profile in
    this lab's v3 record. It does not fire either.

A D2 relabelling screen was then run, also before this file existed, because Block B2 had
found the state's sign backwards for a crash-risk variable: replacing lambda with the
pool's own monthly return gives loadings at rank rho **+0.444** / Jaccard 0.219, and with
minus the pool's realised volatility **+0.205** / 0.143. D2 fires at +0.90. It does not.

So no refusal ground applies and exactly one trial is owed. This is it.

=====================================================================
THE ONE THING THE FREE BLOCKS FOUND THAT IS AGAINST THE BOOK, STATED BEFORE THE NUMBER
=====================================================================

`#566`'s single favourable argument was that "the state has a monthly AR(1) near 0.93", so
the sort is slow-moving. **On this panel the state's AR(1) is +0.073 on validation**, and
a split-half reliability measurement proves that is not noise: two disjoint random halves
of the same month's cross-section agree at **+0.877** (Spearman-Brown reliability 0.935),
and the error-corrected AR(1) is **+0.078**. The state is measured well and simply does
not persist here.

That does not break the SCORE — the loading is a 120-month average and inherits none of
the state's persistence, which is why the free screen reads only **6.7% one-way monthly
name turnover** on the top-quintile set. It breaks the economic story: on this panel
corr(lambda, the pool's own monthly return) is **+0.532** and corr(lambda, the pool's
realised monthly vol) is **-0.402**, so the state reads HIGH in calm, rising months. It is
measuring how CONCENTRATED the month's extreme moves are, not how bad they are.

=====================================================================
PRE-REGISTERED, BEFORE THE RUN (`experiments/prereg-2026-12-04.md`, amendment 1)
=====================================================================

**P6 — the direction is pre-signed FROM THE SOURCE, against this lab's own free screen,
and I expect this book to lose.** The source's mechanism is a risk premium for bearing
aggregate tail risk, so the book is long the HIGH-loading end. Block C already measured
that exact slice's next-month excess over the live set at **-18.6 bps/month, t -1.02**,
over the 72 validation month-ends. Forecast: validation skill between **-0.15 and +0.02**,
point forecast **-0.06**, and a null percentile **below the 50th**. Refutation: validation
skill >= +0.02, or null percentile >= 50th.

**The book is deliberately NOT re-signed to the direction the panel shows.** Flipping the
sign after seeing the screen would be fitting it to validation, the low-loading end is a
de-risking construction that `#563`(a) and five reproductions of "Sharpe is flat in beta"
already decline, and the 2026-11-04/05 anti-candidate forbids reading a slice screen as a
property of a mechanism in either direction.

**P7 — turnover** 0.3x-2.0x. **P8 — its own mechanism label** (active-return rho below
+0.50 to every recorded object), which is consistent with the screens already taken rather
than contradicted by them (the 2026-12-03(c) amendment rule).

=====================================================================
WHAT IS HELD FIXED, AND WHAT IS MANDATORY
=====================================================================

The estimator is the source's: 5th-percentile pooled threshold, 120-month regression
window, 36-of-120 minimum. `#566` records that a shorter window is "a DEVIATION, not a
fix", so neither is touched. The **(calendar peer group x depth tercile) entry quota is
not optional** and the reason is measured: `learnings.md` 2026-10-26/27 has price-history
depth as the largest single confound on this panel (a pure depth sort earns up to +0.075
net train skill using no return information), and a 120-month regression silently prefers
long-standing index members — `#559`'s general screen applied to a new object. The peer
axis is the region axis the random-selection null is matched on.

The book is the construction this lab has already measured: `peer_quota_select` at K=100
over cells, six overlapping monthly sleeves with one reformed each month-end, ineligible
names pruned every month-end, and the equal-weight eligible pool held until the score
exists. K, the sleeve count and breadth are all standing anti-candidates as routes to the
null gate (2026-11-08/09) and none of them is varied.

`strategies/lib/tail_state.py` is a NEW file. `strategies/lib/third_moment.py` was not
edited — it is the source of recorded trials, and its cell axis is momentum or volatility,
neither of which is the axis `#566` makes mandatory.

WHAT ARGUES AGAINST THE BOOK beyond P6. (i) The seat is unreachable by arithmetic: the
gate needs about +0.64 of skill against a board best of +0.124 (2026-11-18). This is a
`scout` and is run for the measurement. (ii) The adversarial source in the same cluster
(van Oordt-Zhou) finds no unconditional premium for the magnitude version of this
exposure, with the spread positive in usual months and negative in adverse ones, so the
validation interval will be dominated by how many adverse months the window holds —
variance, not edge. (iii) The companion multi-market source's own Patton-Timmermann test
rejects neither an increasing nor a decreasing relation at country level, and a long-only
lab can buy only the top bin.
"""

from strategies.lib.tail_state import tail_loading_book

STRATEGY = {
    "name": "rv_tailstate_loading_quota",
    "family": "range-variance",
    "hypothesis": (
        "A long-only book holding the 100 highest predictive loadings on the AGGREGATE "
        "LEFT-TAIL STATE of the cross-section -- one pooled Hill estimate per month at a "
        "5th-percentile threshold, each name's next-month return regressed on the current "
        "state over a rolling 120 months with a 36-month minimum, entered under a "
        "mandatory (calendar-peer x depth-tercile) quota and held in six overlapping "
        "monthly sleeves -- earns NEGATIVE validation skill against the equal-weight "
        "eligible pool and sits below the 50th percentile of its region-matched null, "
        "because the source's risk-premium direction (high loading, high return) is the "
        "direction this session's free screen already measured at -18.6 bps per month on "
        "exactly this slice, and because the state the loading is estimated against has "
        "an AR(1) of +0.073 here against the source's 0.927 at a split-half reliability "
        "of 0.935 and reads HIGH in calm, rising months -- so it is a concentration "
        "statistic rather than a crash-risk state; positive skill at or above +0.02, or a "
        "null percentile at or above the 50th, refutes this."
    ),
    "track": "scout",
}


def generate_weights(prices, aux, eligible=None):
    """Six overlapping sleeves of the top-100 aggregate-tail-state loadings,
    quota-allocated across calendar-peer x depth-tercile cells."""
    return tail_loading_book(prices, aux, eligible=eligible)
