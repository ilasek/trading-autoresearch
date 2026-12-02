---
title: "The COPULA-BASED firm-level crash-sensitivity estimator at its source — the explicit argument for fitting the WHOLE joint distribution instead of counting tail observations, the double-sort horse race that separates lower tail dependence from beta, DOWNSIDE BETA, coskewness, cokurtosis and the Kelly–Jiang tail-risk beta, the GARCH-filtered robustness that rules out a volatility artifact, the survival of the effect after excluding small / illiquid / low-priced names, and the weak identification of the copula-selection step that licenses fixing ONE combination"
authors: Chabi-Yo, Ruenzi, Weigert
year: 2018
venue: "Journal of Financial and Quantitative Analysis 53(3), 1059–1100 — Tier 1 (named in the rubric's top list). TYPESET PUBLISHED VERSION read, via the University of Neuchatel deposit (libra.unine.ch), complete with Cambridge Core download stamps and the DOI on every page."
url: https://doi.org/10.1017/S0022109018000121
citations: "157 (Crossref `is-referenced-by-count`, DOI:10.1017/s0022109018000121, checked 2026-12-02). Semantic Scholar reports 78 for the same DOI (checked 2026-12-02) — a fragmented record, the gap being the usual working-paper/published split; the higher figure is recorded as the primary and both are given rather than picking one. OpenAlex not consulted (budget reserved)."
sample_period: "January 1963 – December 2012 of daily and monthly data (LTD panel from the rolling 12-month windows), plus an additional subperiod check on 1927–1963. Earlier circulating drafts carried the title 'Extreme Dependence Structures and the Cross-Section of Expected Stock Returns' (SSRN 2011746, 2012)."
markets: "ONE national market — all US common stocks traded on NYSE / AMEX / NASDAQ. Firm-level cross-section; also re-run with the Fama–French 49 INDUSTRY portfolios as test assets. This source therefore FAILS the [2026-12-01] aim's criterion (ii) and is admitted as the construction parent and the horse race, not as the multi-market evidence."
tier: "A. Tier-1 peer-reviewed journal; fifty years of daily data plus a pre-1963 extension; a first-moment claim subjected to five dependent double sorts against the five competing risk measures by name; robustness to the estimation window's volatility dynamics via three different GARCH-family filters; robustness to size, liquidity and price screens; robustness to six different fixed copula combinations and to an entirely different (Anderson–Darling-minimising, two-copula) estimator; alternative test assets; four different standard-error treatments; and characteristic-based as well as factor-based return adjustment. Qualifications: single market; NO transaction costs (stated in the text); no formal multiple-testing deflation of the robustness battery; and the central result is strongest in equal-weighted form, which is the form most exposed to the small-name corner the paper then screens separately."
validation_overlap: false
published_post_2018: false
read: "Full text of the typeset JFQA article, `libra.unine.ch/bitstreams/aca56d07-5538-43b8-88a2-f81ca3d46eb4/download`, HTTP 200 on the first request (737 KB). `pdftotext -layout` -> 197.8 KB of text, 723 instances of ` the `, zero `( )` / `(  )` hits: clean, no shift, no math dropout. Read in place: the abstract; the introduction including the comparison with Kelly–Jiang and the thin-tail argument; section II.A (the copula families, the convex combination, the estimation); section II.C (persistence and the transition matrix); section II.D.2 (which combinations are selected and how often); section III.A.1 (univariate sorts) and III.A.2 (the five double sorts); the factor-regression block; section III.D.3 (industry test assets) and III.D.4 (temporal stability, industry/characteristic adjustment, GARCH filtering, equal weighting); the size/illiquidity/penny screen table; and the conclusion. The Internet Appendix was NOT fetched — every claim attributed to it below is quoted from the main text's own summary of it, and is labelled as such."
anti_lookahead_note: "The paper reports return spreads, alphas, Fama–MacBeth slopes and subperiod breakdowns over 1963–2012 and 1927–1963. NO return spread, alpha or annualised figure is recorded here. What is recorded is the construction, the correlation structure among the competing measures (which is a property of the signals, not of returns), the LTD persistence coefficient, and the pattern of SIGNS and SIGNIFICANCE across double sorts, subperiods, weighting schemes, filters, screens and test assets. The transition-matrix frequencies are recorded because they describe the SIGNAL's own autocorrelation against an explicit 20% random benchmark. The sample ends 2012, so nothing here touches the lab's 2018–2023 validation split. Nothing in this note is post-2023."
access_note: "Second successful read of the night from `libra.unine.ch/bitstreams/<uuid>/download`, and the more valuable one, because what it served is the PUBLISHER'S TYPESET ARTICLE of a closed Cambridge journal, not a preprint. See the access note on the companion Weigert note for the channel nomination. The uuid is not guessable and came from a title search; `www.alexandria.unisg.ch/id/eprint/247327` (St. Gallen) and `madoc.bib.uni-mannheim.de/51794` (Mannheim) were listed as alternative deposits for the same article and were NOT tried, the Neuchatel copy having succeeded first — recorded so a future session has two untried fallbacks for this author group."
---

## Why this source was admitted

It is the **construction parent** of tonight's primary. The multi-market source
(`2026-12-02-firm-level-lower-tail-dependence-worldwide.md`) states that its method *follows
Chabi-Yo, Ruenzi, and Weigert* and defers the estimator's justification to it; this is that
justification, plus the part the multi-market paper does not do at all — **the head-to-head
horse race against the five competing sign-conditioned and tail-conditioned measures**,
including the two this lab has already measured and refused.

It does **not** meet the [2026-12-01] aim's criterion (ii): it is a single national market.
It is filed as a cluster member under the README's "one note per source (or per tightly-related
source cluster)" rule, with its single-market status stated in the frontmatter so no later
session mistakes it for breadth evidence.

The pre-download detector returned zero hits for `Chabi-Yo`, `Ruenzi` and `crash sensitivity`
across all 342 prior notes.

## Mechanism

The economic mechanism is identical to the companion note's and is not restated here: crash
aversion, a risk premium for names whose worst outcomes coincide with the market's worst
outcomes. What this source adds is **why the object has to be estimated this particular way,
and what it is not.**

**The thin-tail problem, and this paper's answer in its own words.** Conditioning a
statistic on both legs being in their joint tail is self-defeating per name: the deeper the
conditioning, the fewer observations survive it. The authors' answer is to refuse the
conditioning entirely at estimation time:

> *"The copula approach has the advantage that extreme dependence is not estimated based on a
> small number of observations in the tail exclusively but that information from the whole
> joint distribution can be used. Furthermore, our approach updates dependence estimates
> frequently, thus allowing us to capture the potentially dynamic nature of tail
> dependence."*

So the tail coefficient is an **analytic limit of a fitted global dependence structure**, not
a sample frequency. Two consequences a candidate has to own. (1) The estimate exists even
when the joint tail of the 12-month window is literally empty, which is a feature for
coverage and a liability for honesty: it is an extrapolation, and its accuracy depends on the
parametric family being right in a region with no data. (2) It is the exact opposite design
choice from the EVT estimator filed beside it, which uses *only* the `k` worst observations
and nothing else — and the two reach opposite pricing conclusions, which is this cluster's
central fact.

**What LTD is not.** The paper's contribution claim is explicitly a *separation* claim: the
effect *"is different from the impact of beta, downside beta, coskewness, cokurtosis, and
Kelly and Jiang's (2014) tail risk beta."* Conceptually it differs from the Kelly–Jiang
object because that one is a loading on an **aggregate** tail-risk factor (a Hill power-law
exponent estimated each month from the cross section of all daily stock returns), i.e. a
time-series exposure to a common tail state, whereas LTD is a **pairwise** dependence between
one name and the market. The two answer different questions and, empirically, barely overlap.

## Construction recipe

The estimator is the one set out in full in the companion note (twelve basic copulas in three
groups, 64 convex combinations, five parameters, canonical MLE on scaled-empirical-CDF
pseudo-observations, rolling 12-month daily window, `LTD* = w1*·LTD(θ1*)` from the closed
form). What this note adds are the construction facts that only appear here.

**The horizon argument, in the authors' words, is the same trade-off and is worth quoting
because it is the only justification either paper gives:** a 12-month window *"trades off two
concerns: First, we need a sufficiently large number of observations to get reliable estimates
for our tail dependence coefficients. Second, ... we need to account for time-varying extreme
dependence risk by using an estimation window that is not too long."* There is no
sensitivity analysis over the window length in either paper. **A candidate should treat 12
months as an unexamined choice, not a calibrated one.**

**The copula-selection step is weakly identified, and that is the licence to skip it.** Across
US stocks the most frequently selected combinations are Clayton–Gauss–Galambos,
Clayton–Gauss–rotated-Clayton and rotated-Galambos–Gauss–rotated-Clayton — each chosen for
only about six per cent of the fits. **No combination is close to dominant.** The authors
respond the right way: they report the main result for **six different fixed combinations**
(the three above plus rotated-Gumbel–Frank–Gumbel, rotated-Gumbel–FGM–Gumbel and
rotated-Gumbel–Frank–Joe), and when they need to simplify a secondary test they *"rely on the
results of Section II.D.2 and choose the Clayton–Gauss–Galambos copula as our fixed convex
copula combination."* They also report a second estimator entirely: a **two-copula**
combination whose parameter minimises the integrated **Anderson–Darling** distance rather
than maximising a likelihood.

**Implication for an implementation here, and it is a large one.** The 64-combination search
and the per-country modal selection can be dropped in favour of **one fixed combination**, on
the source's own authority and with its own robustness table behind it. That removes a
pre-sample stage, removes 63 of 64 fits, and makes the per-name cost a single five-parameter
optimisation — or, with a one-parameter Clayton, a rank correlation.

**Standardised screens the paper applies, which map onto this lab's panel.** The main result
is re-run excluding, separately: **small** names (bottom 10% NYSE size breakpoint),
**illiquid** names (bottom 10% NYSE Amihud-illiquidity breakpoint) and **low-priced** names
(nominal price under 5 USD). The LTD spread survives all three and stays significant.

**Persistence, measured two ways.** A year-over-year quintile transition matrix against an
explicit 20%-per-cell random benchmark: a name in the top (bottom) LTD quintile reappears
there with frequency about 32% (27%), so there is real persistence concentrated in the
extremes, with substantial migration elsewhere. And a Fama–MacBeth persistence regression of
LTD on its own lag gives a coefficient of 0.208 with a t-statistic of 11.46 (reported from the
Internet Appendix via the main text). **Highly significant, and far from one** — the same gap
that makes the multi-market paper's unrefined predictive sort insignificant.

**The correlation structure, which is the whole case for the object being new.** LTD against
upper tail dependence: 0.15 — the two tails are nearly separate objects, which is what
justifies a copula flexible enough to carry both. LTD against **downside beta**: 0.38. LTD
against plain **beta**: 0.34. LTD against the **Kelly–Jiang tail-risk beta**: described as
only weakly positively correlated. So LTD shares roughly a third of its variation with the
conventional downside measures and almost none with the aggregate-tail-factor loading.

## Robustness evidence (qualitative only)

Signs, significance, breadth and counts only; no magnitudes.

- **Univariate predictive sorts.** Strong-LTD names earn higher future average returns than
  weak-LTD names, value-weighted; equal weighting *strengthens* the impact (reported from the
  Internet Appendix via the main text). Note the direction of that difference — it is the
  reverse of the usual microcap-artifact signature, and it is why the separate size/liquidity
  screens matter.
- **The five double sorts, which are the paper's core robustness and the reason it is in this
  folder.** Dependent double sorts form quintiles on the competing measure first, then on LTD
  within each quintile. Within **beta** quintiles: the LTD spread is positive in every
  quintile and significant. Within **downside-beta** quintiles: positive and significant.
  Within **coskewness** quintiles: positive and significant, *slightly reduced*. Within
  **cokurtosis** quintiles: positive and significant, not reduced. Within **Kelly–Jiang
  tail-risk-beta** quintiles: the tail-risk-beta effect itself replicates in the expected
  direction, and the LTD spread survives inside it.
- **Factor adjustment.** The result holds against CAPM, four-factor and five-factor
  adjustment, and (per the main text's summary of the appendix) with the Kelly–Jiang
  long–short tail-risk factor included as an additional factor.
- **Subperiod stability.** The sign is right in **every** ten-year subperiod from 1963 to 2012
  **and** in the earlier 1927–1963 period. Significant in three of six periods for the
  portfolio sorts and five of six for the multivariate regressions. This is the
  "present in most decades studied" form the README permits, and it is the strongest
  multi-decade statement in tonight's cluster.
- **Alternative test assets.** Re-run on the Fama–French **49 industry portfolios** instead of
  individual stocks, with a single fixed copula combination: slightly weaker but still
  significant, in raw returns and in CAPM / four-factor / five-factor alphas. **The effect
  therefore exists at the level of a diversified portfolio, not only at the level of a single
  name.**
- **Volatility is not the mechanism.** The daily series — both the individual stock's and the
  market's — are pre-filtered with an ARCH(1), a GARCH(1,1) and an EGARCH(1,1) model and LTD
  is recomputed from the standardised residuals. The impact is *very similar* to the
  unfiltered version. **The tail dependence lives in the copula, not in the marginals'
  conditional variance** — the same conclusion the index-level cluster reached on
  2026-12-01 by a different route (an NGARCH with skewed-*t* innovations), now at firm level.
  Note the tension with the companion paper's *predictive* refinement, which works precisely
  by dropping high-volatility names: this result says volatility does not drive the
  *contemporaneous* dependence, while that one says volatility degrades the *persistence* of
  its estimate. Those are compatible claims about different things, and a candidate needs both.
- **Size, liquidity and price screens.** Survives excluding small, illiquid and sub-5-dollar
  names separately, significant in each case.
- **Inference robustness.** Holds without Newey–West in the second stage, without winsorising
  the regressors, in pooled OLS with time fixed effects and stock-clustered errors, and in
  pooled OLS with industry-clustered errors. Also holds against industry-adjusted returns (FF12,
  FF48, SIC 2/3/4-digit) and against the 125 Daniel–Grinblatt–Titman–Wermers
  characteristic-based benchmarks.
- **The sort's own validation, as a mechanism check rather than a performance claim.** On the
  sample's largest market-decline days the sign **flips**: weak-LTD names strongly outperform
  strong-LTD names. That is the behaviour the measure is supposed to have — it is a crash
  *sensitivity* measure — and it is the reason the unconditional premium is read as
  compensation rather than as mispricing.
- **The honesty gap, stated by the authors.** *"These results are only indicative because we do
  not take into account any trading costs."* No cost model, and no multiple-testing deflation
  of a robustness battery that runs to dozens of specifications.

## Implementability here

- **This is where the cheap version of the estimator comes from.** Everything in the companion
  note's runtime discussion rests on this paper's section II.D.2: one fixed convex combination
  is defensible on the source's own evidence, so the 64-fit search never has to be written.
  Start from **Clayton–Gauss–Galambos**, which is the combination the authors themselves fall
  back on and the one most often selected.
- **The industry-portfolio result is the most directly transferable fact in the note.** This
  lab's panel contains 42 ETFs, and the protocol's second argument supplies the full daily bar
  for them. The effect surviving on 49 diversified portfolios says a **tail-dependence sort
  over ETFs** is a legal object with source support, needs ~42 copula fits per rebalance
  instead of ~1,000, and runs in seconds rather than hours. That is a far cheaper first probe
  than the name-level book, and it is a *different family* from the name-level version for
  budget purposes only if its returns decorrelate — which the leaderboard's `mechanism`
  grouping, not the slug, decides.
- **The size / illiquidity / price screens line up with this panel's own admission rule.**
  This repo's universe is nine large-cap national indices' members, so the microcap and
  penny corners this paper screens are **already absent by construction**. Under the
  [2026-11-21] reading of the panel's own selection, that is good news for once: the effect is
  shown to survive precisely the screen this panel applies for free, so a null here could not
  be blamed on the panel having excluded where the effect lives. Contrast
  `2026-11-06-illiquidity-premium-and-where-the-size-screen-sits.md`, where the opposite was
  true.
- **The correlation table is a free pre-trial screen and it should be run as one.** The lab
  has already measured and refused the semibeta wedge and the downside-beta parent (`#54`,
  `#55`, research `#545`, closed 2026-12-01). This paper's correlations say LTD is 0.38 to
  downside beta on a US panel — moderate, not redundant — and the double sort says the LTD
  spread survives within downside-beta quintiles. **So the lab's refusal does not
  automatically transfer.** But the number to trust is the one measured *here*: compute the
  rank rho between a within-market LTD score and the already-computed `bM-` / downside-beta
  columns on this panel's validation window, and the top-100 Jaccard between the two books.
  If they come back where `bN − bM-` and `bN + bM-` came back (rho +0.842, Jaccard 0.68), the
  object is the one already graded and no trial is owed. That measurement costs one `groupby`
  and must precede any candidate file.
- **The GARCH-filter result removes one otherwise-mandatory arm.** A session might otherwise
  spend a trial asking whether a tail-dependence score is a disguised volatility score. The
  source answers it: filtering the conditional variance out of both legs leaves the measure's
  impact essentially unchanged. The lab should still run its own volatility-loading check
  (raw loadings on 126-day volatility were +0.774 for `bN` and +0.851 for its parent, which is
  why `calendar_peers`-style quotas exist), but it does not need a candidate to establish it.
- **Direction and the beta problem are unchanged from the companion note** and are not
  restated: the premium is on the crash-SENSITIVE end, a long-only version is a risk-seeking
  book, and Sharpe is flat in beta on this panel. The bps / beta / turnover triple is the
  screen, not a rank IC.
- **What cannot be reproduced.** The NYSE breakpoint screens, the book-to-market and
  DGTW characteristic benchmarks, the Kelly–Jiang tail-risk factor (which needs a monthly Hill
  estimate over the full daily cross-section — actually computable here from closes alone, and
  worth noting as an unfiled object in its own right), and the industry classifications. The
  Amihud illiquidity screen IS reproducible: `strategies/lib/features.py` already has a causal
  Amihud helper, and `#422` records the signed error in the volume-only tier.

## Related

- `2026-12-02-firm-level-lower-tail-dependence-worldwide.md` — the multi-market extension and
  tonight's primary. Read that one for the forty-country breadth, the within-session
  construction operator and the predictive/volatility-exclusion result; read this one for why
  the estimator looks the way it does and what it is not.
- `2026-12-02-tail-beta-evt-estimation-and-the-absent-premium.md` — the estimator that makes the
  opposite design choice (only the `k` worst observations) and reaches the opposite pricing
  conclusion on the same market over an overlapping sample. The disagreement cannot be settled
  from these sources and must be stated as open.
- `2026-11-29-realized-semibetas-signed-covariation-in-the-cross-section.md`,
  `2026-11-29-downside-beta-around-the-world-and-the-us-exception.md`,
  `2026-09-17-coskewness-and-the-third-moment-estimation-window.md`,
  `2026-09-17-downside-beta-and-the-volatility-confound.md` — the four competing measures this
  paper double-sorts against, all already filed. **This is the note that says how much of each
  the LTD object shares**, which none of them could say about LTD.
- `2026-11-26-correlation-is-not-the-dependence-and-the-tail-where-it-vanishes.md`,
  `2026-12-01-extreme-linkage-and-the-gaussian-tail-independence-benchmark.md` — the
  distribution theory under the object: tail dependence is not a correlation, and it is pinned
  at zero under a Gaussian copula at any correlation level, which is why a pretest matters
  before reading a level off it.
- `experiments/learnings.md`, the [2026-11-30] and [2026-12-01] entries on `#54` / `#55` — the
  lab's own refusal of the semibeta wedge and the downside-beta parent on a region-matched
  null. The tension is handled in the implementability section above rather than ignored: the
  correlation this paper reports is the reason the refusal may not transfer, and the
  measurement named there is the way to find out for free.
