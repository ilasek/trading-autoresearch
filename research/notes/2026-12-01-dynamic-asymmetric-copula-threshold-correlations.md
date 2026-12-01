---
title: "THRESHOLD CORRELATIONS across 29–33 national markets — the multi-market source the folder's signed-comovement vein lacked, the finding that the down/up asymmetry SURVIVES standardising by an asymmetric-GARCH-with-skewed-t marginal (so it lives in the copula, not in the marginals), the correlation-targeting and composite-likelihood pair that make a dependence model estimable at panel width, the long-only expected-shortfall diversification objective, and the second explicit statement that weekly returns were chosen to avoid non-synchronicity"
authors: Christoffersen, Errunza, Jacobs, Langlois
year: 2012
venue: "Review of Financial Studies 25(12), 3711–3751 — Tier 1 (peer-reviewed, named in the rubric's top list). Full text read from CREATES Research Paper 2012-48 (Aarhus University, 24 May 2012), which carries the same four authors, title and abstract."
url: https://doi.org/10.1093/rfs/hhs104
citations: 392 (Crossref `is-referenced-by-count`, DOI:10.1093/rfs/hhs104, checked 2026-12-01). Semantic Scholar's DOI endpoint returns `not found` for this DOI (checked 2026-12-01); no count was taken from it rather than guessing. OpenAlex not consulted (budget reserved).
sample_period: "Three overlapping WEEKLY panels — 16 developed markets, 1,901 observations from 1973-01-12 to 2009-06-12; 13 emerging markets (S&P/IFC Global), 1,021 observations from 1989-01-20 to 2008-07-25; 17 emerging markets (S&P/IFC Investable), 728 observations from 1995-07-07 to 2009-06-12. The macro/financial correlation regressions are quarterly and restricted to 1995Q3–2008Q2."
markets: "Up to 33 national equity markets — 16 developed (Datastream, weekly closing USD returns) plus 13 IFCG and 17 IFCI emerging markets (S&P). All index-level; no firm cross-section."
tier: "A. Tier-1 journal; four authors with long track records in exactly this area; the longest and widest sample in tonight's cluster (up to 36 years, up to 33 markets, three independent panels); nested-model comparison (the asymmetric copula against a symmetric-t copula and a normal copula) rather than a single specification; a battery of explanatory regressions with clustered standard errors; and an explicit statement of the one thing this folder most wanted tested — whether the asymmetry is an artifact of the marginals. Qualifications: no transaction costs (the paper's portfolio measure is a risk-decomposition, not a backtest, so by the [2026-11-29] asymmetry rule this is a weak gap), no formal multiple-testing treatment of the regression battery, and the version read is a working paper rather than the typeset article."
validation_overlap: false
published_post_2018: false
read: "Full text of CREATES Research Paper 2012-48, `repec.econ.au.dk/repec/creates/rp/12/rp12_48.pdf`, HTTP 200 first request (1.32 MB). `pdftotext -layout` → 176.8 KB of text, 572 instances of ` the `; clean. PARTIAL MATH DROPOUT in the mild form already recorded for this folder: Greek letters, sub/superscripts and the `fi`/`ff`/`fl` ligatures extract as nothing or as `…`, so `diversification` reads `diversi…cation` and every Greek parameter in a displayed equation is a blank. Every formula below was reconstructed from surrounding prose, which states each result in words; parameters that could not be resolved are named in English rather than written as a symbol. Read in place: the abstract, sections 2.1–2.5 (the marginal model, the copula, the correlation dynamic, and estimation), section 3.1 (data), sections 4.1–4.2 (the diversification measure and its Gaussian special case), sections 5.1–5.4 (tail dependence, threshold correlations, the long-horizon implication, and the correlation regressions), and the summary."
anti_lookahead_note: "The paper's central empirical claim is a SECULAR DIRECTION over its own sample — dependence rising, emerging-market dependence below developed-market dependence. That direction is recorded (it is a qualitative multi-decade robustness statement of exactly the form `research/README.md` permits) but NO dated level, NO year-by-year path, NO episode and NO figure value is. The sample ends 2009-06-12, so nothing here touches the lab's 2018–2023 validation split, and the folder must NOT extrapolate the trend past the sample — doing so would be a claim about 2010–2023 that this source does not make. Nothing in this note is post-2023."
access_note: "`repec.econ.au.dk/repec/creates/rp/<yy>/rp<yy>_<nn>.pdf` — the CREATES (Center for Research in Econometric Analysis of Time Series, Aarhus University) working-paper series. HTTP 200, genuine PDF, clean text, first request. **Nominate as a standing channel.** CREATES carries working-paper versions of closed-journal articles in exactly the econometric-finance area this folder keeps needing, and the number is findable from an EconPapers `RePEc:aah:create:<yy>-<nn>` listing. Also recorded tonight: `frbsf.org/christoffersen.pdf` is listed by search as an earlier draft of the same paper and was NOT tried, the CREATES copy having succeeded first."
---

## Why this source was admitted

The [2026-11-30] aim asked for a multi-market sign-conditioned comovement source meeting four
criteria. This one meets (i) — the statistic conditions on the threshold of *both* legs — (ii) — up
to 33 national markets, far past the three the aim demanded, and the folder's widest — and (iv) —
nothing but closes is needed to compute the statistic. On (iii) it answers in the same direction as
`2026-12-01-extreme-linkage-and-the-gaussian-tail-independence-benchmark.md` and the answer is
explicit:

> "We have used **weekly returns** in order to be able to capture volatility and dependence dynamics
> while **avoiding non-synchronicity** and other problems with daily data."

That is the second of two independent, in-text confirmations tonight. **The hard clause of the aim
resolves: among admissible multi-market sources, the signed-comovement literature escapes the
session problem by lengthening the horizon rather than by correcting the statistic** — which is the
informative empty result the aim anticipated, and which is why `#547`'s horizon-invariance test is
the right first move rather than a third retrieval attempt.

This source also does something none of the others do, and it is the reason it earns a note of its
own rather than a line in a coverage row: **it tests whether the asymmetry is an artifact of the
marginal distributions, and the answer is no.**

## Mechanism

The paper's organising claim is a decomposition. A joint return distribution factors into
**marginals** (each market's own conditional mean, variance, skewness and kurtosis) and a **copula**
(the dependence structure linking the marginals' probability integral transforms). Sklar's theorem
makes the two choices independent, so you can ask *where* an observed multivariate asymmetry lives.

Two candidate homes, and the literature has mostly conflated them:

1. **The marginals.** Each market individually exhibits a leverage effect — a large negative shock
   raises that market's volatility more than a positive shock of the same size (Black; Engle–Ng;
   Bekaert–Wu for international evidence) — and each market's innovations are individually skewed
   and fat-tailed. A pair of markets whose *own* distributions are left-skewed will show more joint
   left-tail events than a Gaussian pair, with **no asymmetry in the dependence structure at all**.
2. **The copula.** Dependence itself is stronger when both legs are down than when both are up.

The mechanism this paper argues for is (2), and it argues for it **by measurement rather than by
assumption**: it fits an asymmetric marginal model to each market, transforms every return into its
own conditional probability fractile, and *then* asks whether the asymmetry is still there. If
asymmetry lived in the marginals, standardising by them would remove it.

Two structural facts that fall out of this and that are more transferable than the paper's estimates:

- **A normal copula has zero tail dependence** — "the empirically questionable property" — and a
  symmetric-*t* copula has positive but **equal** upper and lower tail dependence **by construction**.
  So a model's ability to reproduce an observed asymmetry is a *specification test*, and a symmetric
  model failing it is not a surprise but a design consequence. This is the same point as the
  Gaussian tail-independence theorem already filed, now extended one rung: symmetry is also a
  modelling choice with a measurable price.
- **The asymmetry is in the dependence, not in the volatility.** The paper runs its dependence
  measure against average GARCH volatility in a panel regression and reports a positive relation, as
  a factor model would imply, but with the trend coefficients essentially unaffected — i.e. the
  dependence dynamics are **not** a restatement of volatility dynamics. The same holds against a
  battery of financial and macro variables.

## Construction recipe

Three layers. **Layer 1 is the one implementable here cheaply and is where the value is**; layers 2
and 3 are recorded because they contain two estimation tricks the lab needs independently.

### Layer 1 — the threshold correlation, which is the statistic itself

For a pair of series `i`, `j` and a threshold `θ` denominated in standard deviations:

    ρ_θ(z_i, z_j)  =  Corr( z_i, z_j | z_i <= θ, z_j <= θ )     if θ <= 0
    ρ_θ(z_i, z_j)  =  Corr( z_i, z_j | z_i >  θ, z_j >  θ )     if θ >  0

Three construction details that are the whole craft of it:

- **Conditioning is on BOTH legs**, which is what makes it the aim's object and what makes it
  different from a downside beta (one leg) or an exceedance correlation defined on the market only.
- **Compute it twice**: once on returns standardised by their *unconditional* mean and standard
  deviation, and once on **shocks** — returns standardised by the fitted conditional model of layer
  2. The comparison of the two is the test described under Mechanism, and it is the reason to do the
  extra work.
- **Report it across a grid of `θ`**, not at one threshold, "provided that at least twenty
  observations are available" at that threshold. The minimum-observation rule is the honest guard
  against reading a correlation off four points, and it is the constraint that eventually binds as
  `|θ|` grows.
- **Plot the Gaussian comparison line**: threshold correlations implied by a bivariate normal at the
  *estimated* linear correlation. Normal threshold correlations are **symmetric in `θ` and decline
  quickly as `|θ|` grows**, so the Gaussian line is the benchmark any asymmetry claim must beat —
  again the same discipline as the two other notes in tonight's cluster.
- For many markets, **average the pairwise statistic across all pairs** — the measure is inherently
  bivariate and does not generalise to higher dimensions, so an average over pairs is the honest way
  to summarise a wide panel. (The paper does the same for tail dependence and flags the averaging as
  a possible source of bias in model comparison.)

### Layer 2 — the marginal model, so that "shocks" means something

Per market, an Engle–Ng (1993) NGARCH with an AR mean:

    R_{i,t}      = μ_{i,t} + ε_{i,t},        ε_{i,t} = σ_{i,t} z_{i,t}
    σ²_{i,t}     = ω_i + a_i ( ε_{i,t-1} − c_i σ_{i,t-1} )² + b_i σ²_{i,t-1}

The `c_i` term is the leverage effect: it shifts the news impact curve so a negative `ε` raises next
period's variance more than a positive one. Innovations `z_{i,t}` follow **Hansen's (1994) skewed
*t***, with one skewness and one tail-thickness parameter per market, constant through time (the
*return* distribution still varies through time because mean and variance do). The fractile
`u_{i,t} = F_i(z_{i,t})` is the input to the copula.

The paper notes it verified the parametric marginals against a semiparametric alternative (empirical
CDF in the body, Generalized Pareto in the tails, after McNeil–Frey) and got similar estimates — the
parametric form is chosen so the asymptotic theory for inference applies, not because it fits better.

### Layer 3 — the dependence dynamic, and the two tricks worth stealing

The copula correlation follows a DCC-type recursion driven by the *copula* shocks rather than the
return shocks, with an extra term:

    Q_t  =  (1 − α − β) [ (1 − φ) R̄ + φ Λ_t ]  +  β Q_{t-1}  +  α  z̃_{t-1} z̃'_{t-1}
    ρ_{ij,t}  =  Q_{ij,t} / sqrt( Q_{ii,t} Q_{jj,t} )

where `R̄` is a constant correlation matrix, `Λ_t` carries a time trend (and, in the general form,
explanatory variables), `φ` weights the two, and the Aielli (2009) modification is applied to the
standardised shocks. Setting `φ = 0` recovers Engle's (2002) DCC applied to copula correlations.
Asymmetry enters through the skewed-*t* copula's skewness parameter; the **DSC** (dynamic symmetric
*t*) and **DNC** (dynamic normal) models are the two nested special cases used as benchmarks.

**Trick 1 — correlation targeting, which also buys positive semi-definiteness for free.** With
`N = 33` the model has `N(N−1)/2 + 8 = 536` parameters, which cannot be optimised numerically. Fix
the time-invariant correlation matrix at a closed-form function of the **sample average** of the
outer products of the copula shocks, leaving the optimiser **eight scalars**. Because the sample
average of `z_t z'_t` is positive semi-definite by construction, so is the implied matrix — **the
PSD constraint is satisfied by the targeting, not imposed as a side condition.**

**Trick 2 — the composite likelihood (Engle–Shephard–Sheppard 2008), and this is the one the lab
should want most.** Instead of evaluating the `N`-dimensional likelihood (which requires inverting an
`N × N` correlation matrix at every date, at every optimiser step), sum the **bivariate** copula
log-likelihoods over all pairs:

    CL(θ)  =  Σ_t  Σ_i  Σ_{j>i}  log c_t( u_{i,t}, u_{j,t}; θ )

Each pair gives a valid-but-inefficient likelihood for `θ`; the sum is "relatively efficient,
numerically fast, and **free of bias even in large-scale problems**." The bias motivation is the
important half: Engle–Shephard–Sheppard find that the dynamic parameters `α` and `β` are estimated
**with bias** by conventional full-likelihood techniques in large systems, so the composite
likelihood is not merely a speed hack — it is a bias correction. The authors describe it as
"effectively turning a numerically impossible task into a manageable one."

### Layer 4 — the objective: a long-only, expected-shortfall diversification measure

Recorded because it is a **long-only optimisation objective** that the folder's
`statistical-arbitrage` / `portfolio-learning` construction veins have been circling.

Take expected shortfall `ES^q_t(R_i) = −E[ R_{i,t} | R_{i,t} <= F^{-1}_{i,t}(q) ]`. Because ES is
coherent (Artzner et al.), it is subadditive, so:

- **upper bound** (no diversification at all): `ES̄^q_t = Σ_i w_{i,t} ES^q_t(R_i)` — the weighted
  average of individual shortfalls;
- **lower bound**: `ES_t^q = −F^{-1}_{P,t}(q)`, the portfolio's own quantile, i.e. the case where the
  portfolio never loses more than its `q`-th quantile.

Then the **conditional diversification benefit**:

    CDB_t(w, q)  =  [ ES̄^q_t  −  ES^q_t(w) ]  /  [ ES̄^q_t  −  ES_t^q ]

which lies in `[0, 1]`, increases in diversification, and — the property that matters for this lab —
**does not depend on expected returns at all**. The paper maximises it subject to
`w >= 0, Σw = 1` (long-only, fully invested) and also reports it for an **equal-weight** book, using
the gap between the two as the measure of how much dynamic allocation can add over equal weighting.

## Robustness evidence (qualitative only)

**The headline test and its result.** Threshold correlations computed on *shocks* — returns
standardised by the AR-NGARCH with skewed-*t* innovations, i.e. with the leverage effect and the
marginal skewness and fat tails already removed — are described as "very similar" to those computed
on raw standardised returns. The authors' conclusion, quoted because it is exactly what the folder's
signed-comovement vein needed to know: this indicates "the **limited role that the modeling of the
marginals can play** in capturing multivariate asymmetries, and emphasiz[es] the need for asymmetric
copula models." **The down/up asymmetry is a property of the dependence structure, not a shadow of
each market's own left skew or leverage effect.**

**Replication of the parent result, and its extension.** Averaging all pairwise threshold
correlations across 16 developed markets reproduces Longin–Solnik's (2001) finding — downside
threshold correlations much larger than upside ones — at the weekly frequency and on a wider panel,
"regardless of how returns are standardized". Longin–Solnik worked on monthly US-versus-other-DM
returns; this is an independent confirmation at a different horizon, a different panel width and a
different standardisation. The emerging-market panel, which the authors state "has not yet been
documented in the literature", shows the **same sign** of asymmetry.

**Cross-sectional and nested-model patterns, as patterns.** Lower tail dependence exceeds upper tail
dependence **in all cases** reported, which the authors read as substantial negative skewness in the
multivariate distribution. Developed-market dependence exceeds emerging-market dependence on every
measure (copula correlation, tail dependence, downside threshold correlation). The asymmetric model's
composite likelihood is much larger than the symmetric-*t* and normal models'; the symmetric model
does produce higher-than-Gaussian threshold correlations but, by design, symmetric ones; and the
asymmetric model does **not** match the empirical threshold-correlation curve perfectly, which the
authors attribute honestly to the fact that its parameters optimise a likelihood rather than the
distance to that curve.

**Secular direction, recorded as direction only.** Across its multi-decade sample the paper reports
dependence — copula correlation and tail dependence alike — rising for both developed and emerging
markets, with emerging-market levels remaining materially below developed-market ones throughout,
and the trend coefficient staying highly significant after controlling for volatility, de jure market
openness, a volatility risk premium, the US short rate, term and credit spreads, G7 real rates, market
capitalisation to GDP, turnover, world GDP growth and trade openness. The authors' own closing
position is that **the long-run dynamics in dependence are not explained by standard macro and
financial variables**, and they flag that as an open question rather than a finding. **The folder
must not extrapolate that direction past 2009-06-12**; doing so would be a claim about the lab's own
validation window that this source does not make.

**Horizon.** Monthly and annual copula correlations are obtained by simulating the fitted model
forward 4 and 52 weeks and compounding, not by re-estimating on longer returns. Long-horizon
dependence is smoother and the cross-sectional ordering is unchanged. Note this is **model-implied**
aggregation, so it is evidence about the fitted model, not independent evidence about longer-horizon
data.

**What is not tested.** Daily frequency (declined, as quoted). Firm-level cross-sections (the panel
is index-level throughout). Transaction costs (not applicable to a risk decomposition). A formal
multiple-testing correction across the regression battery. And no out-of-sample or sub-period split
of the dependence model itself.

## Implementability here

**What is free, today, on this panel.** The threshold correlation of layer 1 is two boolean masks
and a `corr` on the survivors — nothing more. On this lab's panel it can be computed at three
levels, and they answer different questions:

- **name against the pool**: `Corr(r_i, r_pool | r_i <= θ, r_pool <= θ)`, a per-name score, which is
  the sign-conditioned analogue of the beta the lab already computes;
- **region against region**: the nine national groups' equal-weight returns pairwise, which is the
  `lead-lag-spillover` object and the one `#493`/`#494` are about;
- **lead against lead**: the active-return streams of the leads on the leaderboard, which is the
  **decorrelation screen the lab actually uses**, computed in the tail instead of unconditionally.

**That third use is the most valuable thing in this note and it is a measurement, not a candidate.**
The lab's blending and decorrelation work (`#519`, `#525`, `#526`, `#529`, `#530`, `#531`) rests on
*unconditional* correlations between leads' active returns, and
`2026-11-26-correlation-is-not-the-dependence-and-the-tail-where-it-vanishes.md` already says that an
unconditional correlation does not pin down tail agreement. This paper supplies the estimator and the
discipline: compute each pair of leads' threshold correlation across a grid of `θ` with the
twenty-observation floor, plot the Gaussian line at their estimated unconditional correlation, and ask
whether the leads' active returns are **more** dependent in their joint left tail than the Gaussian
benchmark says. If they are, the effective-bet count the blend relies on is **overstated exactly when
it matters**, and that is a finding about the lab's own portfolio that costs one `groupby` to obtain.
Pre-register the `θ` grid.

**The two estimation tricks map directly onto open items.** Correlation targeting is the cheap route
to a **PSD** correlation matrix at panel width — relevant to `#532`'s feasibility/PSD stages and to
the precision-matrix work, where the lab's problem is exactly that `N` is large relative to `T`. The
composite likelihood is the general answer to "I need a dependence parameter on ~1,000 names and the
full likelihood is infeasible": **sum bivariate log-likelihoods over pairs**, which is embarrassingly
parallel, needs no matrix inversion, and is *less* biased than the full likelihood in large systems,
not more. Neither trick is in `strategies/lib/`, and neither needs new data.

**The CDB objective is a legal v3 candidate shape and is worth noting as such.** It is long-only,
fully invested, expected-shortfall-based, and independent of expected returns — so it sidesteps the
2026-10-09/10 structural fact that a cash position forfeits the equity premium, and it is a
*concentrated* tilt rather than a near-pool book, so it has something for the region-matched
relabelling null to randomise (per the 2026-10-15 correction). It also connects directly to
`2026-11-22-stochastic-dominance-over-the-benchmark-and-the-shortfall-lp.md` and `#508`'s shortfall
LP: the CDB numerator and denominator are both linear in `w` given the ES estimates, so maximising it
is a ratio of linear forms and therefore a linear-fractional program — solvable exactly, and cheaper
than `#508`'s formulation.

**Three reasons to expect less than the construction promises, stated before anyone writes it.**

- **A tail-diversification objective is a risk-reduction objective, and risk reduction is refuted on
  this panel for a stated reason.** 2026-10-09/10: Sharpe is flat in beta here and the
  low-volatility anomaly is absent, so a book that lowers tail risk should be expected to lower return
  in proportion. The screen that catches this is the **bps / beta / turnover triple**, not a rank IC —
  run it on the CDB-maximising book's slice before writing a candidate file.
- **The paper's object is 33 index series; this panel is nine large-cap national indices' members.**
  The emerging-market half of every one of its cross-sectional findings is **excluded by construction**
  from this panel, which per `research/README.md` makes a null on it uninformative rather than
  evidence against it. And its magnitudes are index-level, so `#517` applies: the *direction* of the
  asymmetry may transfer, the *level* must be re-measured.
- **The conditioning cost is severe at panel width.** At `θ = −1.5` standard deviations on both legs
  of a weekly series, the twenty-observation floor binds quickly; on the lab's monthly rebalance grid
  with a trailing window of a few years, a both-legs-conditioned correlation per pair rests on tens of
  observations. The folder's own
  `2026-11-26-what-a-top-k-cut-costs-the-dichotomization-attenuation.md` and the band rider of
  2026-10-09/10 both say the same thing: a statistic from a handful of observations has error bars the
  gate will not survive. **Run the minimum-detectable-skill arithmetic first.**

## Related

- `2026-11-30-exceedance-correlation-and-the-conditioning-bias.md` — Ang–Chen, the single-market
  source whose statistic this one generalises. Ang–Chen gives the conditioning-bias correction and the
  non-synchronicity control on one market; this gives the same statistic on up to 33 and declines the
  control by moving to weekly. **Read as a pair: between them criteria (i)–(iv) of the aim are met, but
  by no single source.**
- `2026-12-01-coexceedance-counts-and-the-session-ordered-lag.md` — the only one of tonight's three
  that stays daily, and it does so with a direction-specific lag rather than a correction.
- `2026-12-01-extreme-linkage-and-the-gaussian-tail-independence-benchmark.md` — the other "weekly to
  avoid the time zones" statement, and the EVT counterpart of layer 1. Its Peng pretest is the
  discipline this paper's threshold-correlation grid lacks: this paper plots the Gaussian line, Peng
  tests against it.
- `2026-11-26-correlation-is-not-the-dependence-and-the-tail-where-it-vanishes.md` — why a normal
  copula has zero tail dependence, which is the theorem behind this paper's benchmark line and behind
  the claim that a symmetric-*t* copula cannot reproduce an asymmetry.
- `2026-11-29-realized-semibetas-signed-covariation-in-the-cross-section.md` and
  `2026-11-29-realized-semicovariances-and-the-coarse-sampling-drift-bias.md` — the signed-moment
  route to the same asymmetry, from a second-moment rather than a copula direction. The semibetas are
  single-market; this is the multi-market criterion (ii) the [2026-11-30] aim said that vein lacked,
  and it is **supportive on the sign** — lower tail dependence above upper tail dependence in all
  reported cases.
- `2026-11-29-downside-beta-around-the-world-and-the-us-exception.md` — the multi-market **refutation**
  on the pricing side. No tension: that paper says the sign-conditioned second moment does not carry a
  cross-sectional *premium* outside the US; this one says the sign-conditioned *dependence* is real and
  asymmetric in 29–33 markets. **Dependence existing and dependence being paid for are different
  claims**, and nothing here licenses a premium hypothesis.
- `2026-11-22-stochastic-dominance-over-the-benchmark-and-the-shortfall-lp.md`,
  `2026-10-23-coherent-measures-of-risk-axioms.md`, `2026-11-23-filter-then-deconcentrate-instead-of-score-weighting.md` —
  the objective side. The CDB measure is the normalised, bounded version of the shortfall objective
  already filed, and its subadditivity argument is the coherence note's.
- `2026-08-17-naive-vs-optimized-weighting.md` — the equal-weight benchmark. This paper's
  `CDB` versus `CDB^EW` gap is the same comparison in a tail-risk metric, and the folder should expect
  the same answer: the optimised book's advantage is small relative to its estimation error.
- `experiments/learnings.md`, Protocol v3, 2026-10-09/10 and the 2026-10-15 correction — the
  de-risking refutation, the bps/beta/turnover screen, and the fact that a concentrated tilt (unlike a
  near-pool equal-weight book) is gradable against the region-matched null.
