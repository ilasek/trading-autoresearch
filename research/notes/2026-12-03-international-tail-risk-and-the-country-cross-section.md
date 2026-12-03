---
title: "The same cross-sectional tail exponent computed COUNTRY BY COUNTRY across 48 markets — the out-of-sample test the parent object never had, the market-cap-weighted aggregate and its equal-weighted sibling, the evidence that national tail states are one highly integrated object with the US leading, the demonstration that the estimator still runs on cross-sections of a few dozen names, the threshold sweep from 3% to 7%, and the country-level sort whose MONOTONICITY TEST FAILS IN BOTH DIRECTIONS"
authors: Hollstein, Nguyen, Prokopczuk, Wese Simen
year: 2019
venue: "Journal of International Money and Finance 93, 244–259 — Tier 1/2 boundary: a long-established Elsevier field journal in international finance, peer-reviewed, below the rubric's named top list (JF/JFE/RFS/JFQA/Management Science/JPM) but well above a working paper. Full text read from the accepted-version deposit in CentAUR, the University of Reading repository (fourth author's institution)."
url: https://doi.org/10.1016/j.jimonfin.2019.01.004
citations: "33 (Crossref `is-referenced-by-count`, DOI:10.1016/j.jimonfin.2019.01.004, checked 2026-12-03). Semantic Scholar returns **2** for the same DOI the same day — a badly fragmented S2 record of the kind this folder recorded on 2026-12-02; the Crossref figure is the primary and both are given rather than silently picking one, per the rubric's instruction never to estimate from memory."
sample_period: "January 1990 – December 2017, 7,082 trading days, daily data."
markets: "FORTY-EIGHT national markets — all MSCI Developed and Emerging Markets countries. Firm-level cross-sections within each country (average cross-section from ~4,900 names for the US and ~2,400 for Japan down to ~25 for the thinnest), with the traded unit at the country-index level. MEETS the [2026-12-02] aim's criterion (iv) outright and supplies it for the whole cluster."
tier: "B+, and the reasons it is not A are worth stating precisely. For: peer-reviewed field journal; a 28-year daily sample; 48 markets with no country dropped for convenience; a full published filter cascade borrowed from the standard international-data literature (Griffin et al., Ince–Porter, Lesmond, Hou–Loh); in-sample AND recursive out-of-sample predictive tests with the Clark–West / Campbell–Thompson apparatus rather than in-sample R² alone; a threshold sweep over four alternatives either side of the baseline; an equal-weighted alternative to its own aggregation scheme, reported as weaker; and — the thing that earns it a place here — it applies the **Patton–Timmermann monotonicity test** to its own sort and reports that the test fails, which is the opposite of what a paper selling a sorted strategy is tempted to do. Against: no transaction costs anywhere, which for a country-rotation claim at monthly reconstitution is a real omission; multiple testing is not addressed, and the paper sweeps horizons from 1 to 60 months and thresholds from 3% to 7% without a joint correction; the replication record (Hou–Xue–Zhang, Jensen–Kelly–Pedersen, McLean–Pontiff) is engaged nowhere by name, and the source qualifies under the aim's criterion (iii) only as *itself* an out-of-sample replication attempt; and the pooled 48-country result mixes emerging markets this lab's panel excludes by construction, with no developed/emerging split reported for the cross-sectional sort."
validation_overlap: false
published_post_2018: true
read: "`centaur.reading.ac.uk/81649/1/ITR_complete_JIMF.pdf`, HTTP 200 on the first request (611 KB). `pdftotext -layout` → 93.3 KB of text, 429 instances of ` the `, clean, no shift, no math dropout. **Title-checked before parsing**: the first 700 characters read `International tail risk and world fear / Article / Accepted Version / Hollstein, F., Nguyen, D. B. B., Prokopczuk, M. and Wese Simen, C. (2019) ... Journal of International Money and Finance, 93. pp. 244-259 ... doi: 10.1016/j.jimonfin.2019.01.004`, i.e. the repository's own cover sheet names the article, which is the strongest form of the 2026-12-02 check. Read in place: the abstract; section II (data, filters, the 48-country cross-sections); section III.A (per-country estimation and persistence); III.B (Granger causality across national tail series); III.C (the World Fear aggregation and the common-component regressions); III.D (time-series predictability — read to bound scope, then not recorded); III.E (the country cross-section) in full; III.F (the real-activity channel); the conclusion; and Appendix B (alternative thresholds). This is the ACCEPTED version, so section numbering and table numbering may differ from the typeset article."
anti_lookahead_note: "This paper's sample ENDS 2017-12, one month before this lab's validation window opens, so `validation_overlap` is false — but it was published in 2019 and therefore carries `published_post_2018: true`, and that flag is the operative one: its authors chose their specification knowing the literature of 2018. Three classes of content in the paper are deliberately NOT recorded. (1) Every return, alpha, R², predictive coefficient and t-statistic from a return regression or a portfolio sort — none appears below; the sort is recorded by SIGN, by the direction of its pattern, and by the outcome of its monotonicity test. (2) Every dated or episode-specific number, of which the paper has several: it compares the estimator's value at two specific named months to make a point about volatility adjustment, and it discusses crisis and debt-crisis periods. The *mechanism* of that comparison is recorded (a fixed-quantile threshold makes the measure scale-free, so equal readings can sit on very different absolute thresholds); the months, the values and the episodes are not. (3) Every country-level ranking by average tail risk — the paper names which countries have the highest and lowest average tail risk, and recording a 'these markets are safe / those are dangerous' list would hand a cross-sectional ranking straight to a strategy agent on a panel that contains those very markets. That list is NOT recorded, in either direction. What IS recorded: the construction, the aggregation, the integration and lead-lag findings as structure, the thin-cross-section feasibility fact, the threshold sweep, and the monotonicity failure. Nothing in this note is post-2023."
access_note: "`centaur.reading.ac.uk/<id>/1/<file>.pdf` — the University of Reading institutional repository, CentAUR. HTTP 200, genuine PDF, clean text, first request, with a repository cover sheet that states the full citation and DOI. **Nominate as a standing channel**, and note the route: this is the [2026-12-02] co-author-institution procedure working on the FOURTH author of four — the three German-institution authors' repositories were never needed. A UK business-school co-author on an Elsevier finance article is a good bet for a green deposit. Two negatives from the same session. (1) `cris.maastrichtuniversity.nl/files/<id>/<guid>-ASSET1.0.pdf`, the Maastricht Pure deposit of a wanted JBES article, returns **HTTP 403 to an automated client even though its own record page renders fine and advertises the file as a 890 KB 'Final published version'** — a fourteenth 'looks like an answer' mode: the record is honest, the link is correct, and the file is simply refused. Reaching the record is not reaching the file. (2) The Long et al. (2019) refutation named in the companion note has **no deposit at all** — OpenAlex `closed`, `any_repository_has_fulltext: false`, one RePEc stub pointing at ScienceDirect; no retry is worth spending on it."
---

## Why this source was admitted

Because the [2026-12-02] aim required the cluster to clear criterion (iv) — "reports more
than one national market **or** is explicitly a replication attempt" — and this source clears
it both ways at once. It is 48 markets, and it is an out-of-sample test of the parent object's
estimator on data the parent never saw, by authors with no stake in the original.

It also answers, without being asked, the question that decides whether the object is
buildable on *this* lab's panel at all. The parent paper estimates its tail state from the
whole of CRSP — thousands of names — and its own simulations show the estimator degrading
when the cross-section gets small. This paper runs the identical estimator on national
cross-sections averaging as few as **~25 names**, reports the resulting series as persistent
and as loading on a common global component, and sweeps the threshold either side of the
baseline to check that nothing hinges on `q = 5`. Whatever one concludes about the pricing
claim, that is the feasibility evidence a nine-index panel needs.

Against the aim's criteria: **(i) returns alone — yes**, and the authors say in as many words
that they use this estimator *because* the alternatives need data unavailable for most
countries. **(ii) cross-sectional loadings rather than market timing — half yes, and the honest
answer is that this paper is primarily a predictability paper.** Three of its five empirical
sections are time-series: local tail risk predicting that country's index, global tail risk
predicting indices, and a real-activity channel. All of that is **out of scope here** and is
not recorded — this lab's [2026-09-01] structural closure already kills in-window-versus-cash
timing, and the aim excluded timing and cash-raising constructions explicitly. But section
III.E is a genuine cross-sectional sort of countries on a characteristic, at constant gross
exposure, and that is the admissible half. **(iii) engages the replication record — only as
being one itself**, which the criterion permits and which is stated plainly rather than dressed
up. **(iv) multi-market — yes.**

A second reason, and it is the reason this note is worth more than its pricing result: the
object it sorts on is a **country-level characteristic on the one traded unit this panel holds
and has never ranked**. Research `#8133`'s vein (the country index as the traded unit) is open
in this folder, and this is a new, cheap, returns-only candidate score for it.

## Mechanism

The tail model and the estimator are the parent object's, unchanged — see the companion note
for the derivation. What this paper adds is three structural claims about the *geography* of
the state variable.

**National tail states are one highly integrated object.** Each country's tail series is
estimated from its own firms only, with no cross-country information entering the estimate.
Regressing each country's series on a global aggregate gives a positive and significant slope
for almost every country with a sizable adjusted R², and the contemporaneous correlations are
high. The largest and most developed markets correlate most strongly with the aggregate; the
countries whose series matter least for the global object are the ones with the thinnest
cross-sections, which is as much a statement about estimation noise as about integration.

**The state propagates, and there is a leader.** Pairwise VARs with BIC-chosen lag order and
`F`-tests give dense Granger-causality structure across the 48 series: every country's tail
series significantly Granger-causes several others and is caused by several others. The US
series Granger-causes that of 42 other countries — the single strongest node — and a handful
of mid-sized open markets cause more than 36 each. The authors' own summary is the right
one: high interdependence, no clean direction. For this folder the operative reading is that
a national tail state is not a local object, so a per-bloc estimate is not a per-bloc *risk*;
it is a noisy local reading of something largely shared.

**The measure is volatility-ADJUSTED, not volatility-driven, and the authors demonstrate it
the hard way.** They show two dates with an essentially identical exponent sitting on very
different absolute thresholds — a calm reading and a turbulent one producing the same number —
and conclude that the measure separates jump-like tail shape from continuous variation,
because the fixed-quantile threshold absorbs the scale change. (The dates and values are not
recorded here, per the anti-lookahead note; the mechanism is.) They further confirm the
parent paper's structural observation that the aggregate does **not** peak when volatility
peaks. The consequence is the same one the companion note draws and it is worth stating twice
because it is counter-intuitive: **a high reading of this measure is not a forecast of large
losses in level terms**, and nothing in this family is a de-risking signal.

## Construction recipe

**The per-country state.** For country `j` and month `t`: pool the daily returns of all
stocks in that country's cross-section within the month, set the threshold `u_t` at the **5%
quantile** of that pooled distribution, and compute the mean log exceedance ratio over the
`K_t` returns below it — identical to the parent estimator, cited as such. Higher value =
fatter left tail, interpretable as the rate of decay of the left tail. Simple (arithmetic)
returns on total-return series, **converted to USD** before estimation. One estimate per
country per month.

**The data cascade, which is the part worth copying.** This is a published, citable filter
list for an international daily panel and it is the closest thing this folder has to a
reference implementation of "clean a multi-market daily cross-section":

- Include all listed **and delisted** companies; exclude depository receipts, REITs and
  preferred stock; major securities and primary quotes only.
- Drop a day entirely as a non-trading day if **more than 90% of that market's stocks have a
  zero return in local currency** on it. (This is the generic version of the holiday problem
  this lab meets as NaN volume and forward-filled closes.)
- Handle delistings by setting observations from the end of the series back to the first
  non-zero domestic return to missing.
- Set any daily return above 200% missing; and for the return-reversal artefact, if `r_t` or
  `r_{t-1}` exceeds 100% while `(1+r_t)(1+r_{t-1}) − 1 < 20%`, set **both** to missing.
- Discard stocks priced below $1, explicitly to remove small and likely illiquid names.

**The global aggregate.** A **market-capitalisation-weighted** average of the per-country
states, with weights being each country's share of total world market capitalisation at `t`.
The authors' stated rationale is that heterogeneous markets carry heterogeneous information
quality, so cap weighting down-weights the thin, noisy cross-sections. They also report an
**equal-weighted** version of the same aggregate, which gives qualitatively similar but
**somewhat weaker** results. That is the version this lab could build; it is the worse one,
and the paper says so.

**The country cross-section (the admissible half).** Each month, sort the countries in
**ascending** order of their current tail-risk estimate, form **quartiles**, and hold for
**1, 3, 6, 9, 12, 24, 36 and 60 months**, value-weighted within portfolio. The tested object
is the top-minus-bottom quartile spread, regressed on a global four-factor model (market,
SMB, HML, WML, from the standard global factor library) nested down through the three-factor
model, the CAPM and the raw mean. **Note what the sort is on: the LEVEL of the characteristic,
not a loading on it** — this is a different object from the parent paper's 120-month
predictive-beta sort, and the two should never be conflated.

## Robustness evidence (qualitative only)

**The direction, and then the failure.** At the one-month horizon the quartile portfolios run
from low average excess return for the lowest-tail-risk countries to high for the highest, the
top-minus-bottom spread is positive and significant, and the alphas against all four nested
factor models are of similar size and also significant. Longer holding periods are reported as
qualitatively similar. **And then the authors apply the Patton–Timmermann monotonicity test and
report that it rejects neither the null of a monotonically increasing relation nor the null of a
monotonically decreasing one, at the one-month horizon and similarly at the others.** They state
in the text that the returns and alphas of the sorted portfolios "are not monotonic". For a
long-only lab this is the single most important sentence in the paper, and it is in
`Implementability here`.

**Threshold robustness.** The baseline `q = 5` is swept to 3%, 4%, 6% and 7%. Results are
reported as qualitatively similar throughout, and the authors motivate the check exactly as this
lab would — the number of firms differs across countries, so the number of exceedances behind
each estimate differs, and one wants to know the conclusion is not an artefact of where the tail
was cut.

**Persistence.** Per-country AR(1) coefficients are reported as typically above 0.5, and every
series passes both a Phillips–Perron and an Augmented Dickey–Fuller test for stationarity. So
the state is persistent but clearly less so, country by country, than the parent paper's
US-wide series (AR(1) ≈ 0.93) — which is what estimating the same latent object from one or two
orders of magnitude fewer exceedances should do to it.

**Aggregation robustness.** Cap-weighted and equal-weighted global aggregates agree
qualitatively; the equal-weighted one is weaker.

**Out-of-sample discipline, on the half that is out of scope.** The predictability results are
run recursively with Campbell–Thompson out-of-sample R² and Clark–West MSPE-adjusted tests
rather than in-sample fit alone. Recorded here only as evidence about the authors'
methodological standards, which is what the rubric's "methodology honesty" row asks for; the
results themselves are timing results and are not recorded.

**What is absent.** No transaction costs, anywhere. No multiple-testing correction across the
eight holding horizons, five thresholds and two tail-risk variants. No developed/emerging
split of the cross-sectional sort, which is the gap that makes `#517` bite below.

## Implementability here

**What this source makes feasible that the parent alone did not.** The feasibility question
the companion note leaves open is whether the Hill-type estimator survives on a cross-section
of a few dozen names, because that is what a per-index estimate on this panel would be (DAX,
SMI, AEX, CAC 40, Euro Stoxx 50 and Hang Seng are 20–50 names; ~21 trading days gives
~420–1,050 pooled observations and so ~21–53 exceedances at `q = 5`, which is the parent
paper's own simulated bias corner). This paper runs the estimator on country cross-sections
averaging ~25 names and obtains series that are stationary, persistent and significantly
loaded on a common global factor. **That is a positive feasibility result, and it is the
licence for a per-bloc or per-index estimate here** — with the caveat that "estimable" is not
"precise", and the precision arithmetic is in tonight's third note.

**The sort this panel could actually run, and the four reasons to be cautious.** The panel
holds 42 ETFs including country and region funds, and it holds point-in-time members for nine
national indices. So there are two separable constructions, and they are not equally legal:

1. *Estimate the state per index from its own members, trade the corresponding country/region
   ETF.* This is the paper's construction, as close as this panel can come. Four problems.
   **(a) The cross-section is nine, not forty-eight** — a quartile sort on nine units is two or
   three names per leg, which collides with the lab's concentration gate and leaves nothing for
   the region-matched null to be matched against. **(b) The index members are not the country's
   market**; they are its large-cap index, so the estimated state is the tail of 30 blue chips,
   not of a national cross-section, and the parent paper's own finding that tail risk is a
   *firm-level crash* phenomenon makes that a materially different object. **(c) The ETF's
   constituents are not the panel's constituents**, so the estimate and the traded instrument
   are only loosely coupled. **(d) `#517` applies, hard**: the paper's pooled result is over 48
   markets including emerging ones this panel excludes by construction, with no developed-only
   subsample reported for the sort, so it is **not a statement about this panel's three blocs**.
2. *Estimate one pooled state across all eligible names, then sort NAMES on their loading on
   it.* That is the parent paper's construction and it is where the trial, if any, belongs; the
   companion note carries its two screens and its depth problem. This note's contribution to
   that route is the warning in the next paragraph.

**The monotonicity failure is the finding to carry, and it is a long-only finding.** This lab
can only buy the top of a sort. A quartile spread that is significant while the *pattern* across
quartiles is formally non-monotonic — rejecting neither increasing nor decreasing — means the
evidence does not establish that the **top** quartile beats the **middle**, which is what a
long-only book against an equal-weight pool actually needs. The folder already carries a
cross-family section on exactly this (the shape of a sorted book: how many bins, whether the
ranking is monotone, which end is used); this is a clean instance where the authors measured it
and published the negative. And the contrast with the parent is the most useful thing the two
notes say jointly: the **firm-level loading** sort is reported as stably monotonic across five
quintiles, while the **country-level characteristic** sort is not. If a trial is ever spent in
this family, it should be spent on the firm-level loading, not on the country characteristic.

**Directly reusable regardless of any pricing claim.** The filter cascade above is a published
recipe for cleaning a multi-market daily panel, and two of its rules map onto problems this lab
has solved ad hoc: the ">90% zero returns ⇒ non-trading day" rule is a principled replacement
for guessing at foreign holidays from NaN volume, and the two-step return-reversal filter
(`r_t` or `r_{t−1}` > 100% with a two-day compound under 20% ⇒ both missing) is a cheap
detector for the adjusted-close artefacts a free data vendor produces. Both are free to apply
and neither costs a trial. Filed as `#566`.

**Not implementable.** The market-cap-weighted aggregation (no market caps on this panel); the
value-weighted quartile returns (same reason); a 48-country sort (the panel has nine index
cross-sections and a few dozen ETFs, not 48 national cross-sections); the unemployment channel
(macro data, and a timing result besides).

## Related

- `2026-12-03-aggregate-tail-risk-from-the-cross-section-of-returns.md` — the parent object, in
  full: the tail model, the estimator and its two expectation results, the volatility-weighting
  problem, the 120-month loading, and the depth confound that governs any firm-level candidate
  here. **Read that note first**; this one is its multi-market half.
- `2026-12-03-estimating-a-tail-exponent-bias-and-the-standard-error.md` — the precision
  arithmetic behind "estimable on ~25 names" versus "precise on ~25 names", and the reason a
  per-index state series will be noticeably noisier than a pooled one.
- `2026-12-02-firm-level-lower-tail-dependence-worldwide.md` — the other multi-market
  tail-conditioned source in this folder, and the one whose `#517` caveat is written in the same
  terms: a forty-country pooled result whose emerging-market half this panel does not contain.
- `2026-11-29-downside-beta-around-the-world-and-the-us-exception.md` — the standing warning
  that a US tail- or sign-conditioned premium need not survive going multi-market. This paper is
  the one case in the cluster where going multi-market did **not** overturn the sign — it
  overturned the *shape* instead.
- `experiments/learnings.md` [2026-09-01] — the structural closure that makes the
  predictability half of this paper inadmissible here, and the reason only section III.E is
  recorded as a construction.
