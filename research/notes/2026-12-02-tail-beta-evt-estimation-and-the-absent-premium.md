---
title: "The OTHER answer to the thin-tail problem — a tail beta estimated from the k WORST observations only, with the Hill exponent and a joint-exceedance count as its two pieces; the equilibrium result that makes it the exact pricing beta for a safety-first investor; the ADDITIVITY that makes a portfolio's tail beta the weighted average of its names'; and the refutation this cluster turns on: the sort PREDICTS future crash losses, is persistent, and earns NO unconditional premium — it is paid in usual months and handed back in adverse ones"
authors: van Oordt, Zhou
year: 2016
venue: "Journal of Financial and Quantitative Analysis 51(2), 685–705 — Tier 1 (named in the rubric's top list). Full text read from De Nederlandsche Bank Working Paper No. 400 (November 2013), the central-bank working-paper version by the same two authors under the same title."
url: https://doi.org/10.1017/S0022109016000193
citations: "145 (Crossref `is-referenced-by-count`, DOI:10.1017/S0022109016000193, checked 2026-12-02). Semantic Scholar returns 6 for the same DOI (checked 2026-12-02) — a badly fragmented record; the Crossref figure is recorded as the primary and both are given rather than silently picking one, per the rubric's instruction never to estimate from memory."
sample_period: "Daily and monthly CRSP data July 1963 – December 2010; tail betas estimated at the start of each month from July 1968 to December 2010 (the first five years are consumed by the 60-month estimation window). Robustness subsamples: a pre-2007 cut, and a post-January-1978 cut for the NASDAQ-entry structural break."
markets: "ONE national market — NYSE / AMEX / NASDAQ non-financial equities, with an NYSE-only robustness cut. Firm-level cross-section. FAILS the [2026-12-01] aim's criterion (ii); admitted as the estimator and as the pricing-side refutation."
tier: "A. Tier-1 peer-reviewed journal; a nearly fifty-year daily sample; the measure is derived from an explicit equilibrium (Arzac–Bawa safety-first) rather than asserted, and the paper proves the estimated object IS that equilibrium's pricing beta under its own tail model; the central negative result is tested against eight presorted characteristics, three subsample cuts, an alternative conditional-regression estimator, and a second choice of the tail fraction; and the authors state the one interpretation that would rescue a premium and then argue against it from their own evidence. Qualifications: single market; no transaction costs (it is an asset-pricing test, not a backtest); the estimator needs the tail-index condition `α_j > α_m/2` which is argued from the literature rather than tested per name; and the version read is a central-bank working paper, three years before the typeset article, so section numbering and the exact robustness roster may differ from the published version."
validation_overlap: false
published_post_2018: false
read: "Full text of DNB Working Paper No. 400, `www.dnb.nl/media/yvjdgsgz/working-paper-400.pdf`, HTTP 200 on the first request (978 KB, 46 pages). `pdftotext -layout` -> 137.6 KB of text, 595 instances of ` the `, zero `( )` / `(  )` hits: clean, no shift. The `fi`/`ff` ligatures drop (`suffer` reads `suﬀer`), which is the mild, already-recorded form and does not affect any formula below. Read in place: the abstract; section 2 (the linear tail model and the Arzac–Bawa derivation) in full; section 3 (methodology, the estimator and its four components, the choice of k) in full; section 4.3 (the baseline asset-pricing result and the extreme-downturn subsample); section 5.2.1 (idiosyncratic volatility) and the presorting table; section 5.3 (methodological and subsample robustness); section 6 (the additivity result and the aggregation of systematic with idiosyncratic tail risk); and section 7 (conclusions)."
anti_lookahead_note: "The paper reports risk-adjusted portfolio returns and spreads over 1968–2010, and conditions some of them on months it labels 'extremely adverse'. NO return level, spread or alpha is recorded in this note, and NO month, episode or crisis is named — the 'adverse' category is recorded only as the paper's RULE (months whose excess market return falls below a stated threshold) and as a count, never as a list of dates or as a narrative. The pre-2007 robustness cut is recorded as a cut, with no statement about what happened after it. What is recorded otherwise is the estimator in full, the equilibrium result, the additivity identity, and the pattern of SIGNS and SIGNIFICANCE. The sample ends 2010, so nothing here touches the lab's 2018–2023 validation split. Nothing in this note is post-2023."
access_note: "`www.dnb.nl/media/<slug>/working-paper-<n>.pdf` — the De Nederlandsche Bank working-paper series. HTTP 200, genuine PDF, clean text, first request. **Nominate as a standing channel**, alongside the ECB and CREATES series nominated on 2026-12-01: central-bank series carry working-paper versions of closed-journal articles in exactly the econometric-finance area this folder keeps needing, and the media slug is printed on the series' own landing page (`dnb.nl/en/publications/research-publications/working-paper-2013/400-systematic-tail-risk/`). **A thirteenth 'looks like an answer' mode, recorded tonight and new:** `repub.eur.nl/pub/112177/Repub_112177_O-A.pdf`, which a search result named as the open-access version of THIS article, returns HTTP 200 and a genuine, clean, 117 KB-of-text PDF — **of a different article by the same two authors** ('Systemic risk and bank business models', *Journal of Applied Econometrics*, DOI 10.1002/jae.2666). Every check this folder runs passes: `file` says PDF, the size is right, `pdftotext` exits zero, the ` the ` count is healthy, there is no math dropout. **The only detector is reading the first few hundred characters of the extract before parsing anything**, and this note's existence depends on having done that. Treat a repository `pub/<id>` number taken from a search snippet as unverified until the title in the extract matches."
---

## Why this source was admitted

Because it is the **adversarial twin** of tonight's other two notes, and the cluster is
worthless without it.

Tonight's primary and its parent estimate a firm-level, tail-conditioned dependence
statistic by **fitting the whole joint distribution and extrapolating analytically into the
tail**, and find it is priced. This paper estimates a firm-level, tail-conditioned
co-movement statistic by **using only the `k` worst observations and nothing else**, on the
same market over an overlapping sample, and finds **no premium**. The disagreement is not
about whether the dependence exists — both sides find it, and this paper shows its measure
genuinely predicts which names fall hardest in future extreme downturns. It is about whether
that exposure is **compensated**.

It is admitted under the README's cluster rule. It is single-market and so fails the
[2026-12-01] aim's criterion (ii); it meets criterion (i) (firm-level, conditioned on the
market's tail), meets criterion (iii) in the most direct way of the three sources — the
few-observations problem is the paper's stated central difficulty and the estimator is built
around it — and meets criterion (iv) for the signal itself.

## Mechanism

**The equilibrium, which is why the object is not arbitrary.** Start from the safety-first
tradition: Roy (1952) has agents minimising the probability of a large loss; Telser (1955)
and Arzac–Bawa (1977) have them maximising expected return subject to a Value-at-Risk
constraint, i.e. subject to the probability of a loss worse than some admissible level `p`
staying bounded. Arzac–Bawa prove, distribution-free, that in such an equilibrium every
asset is priced by

    E(R_j^e) = β_j^AB · E(R_m^e),        β_j^AB = E(R_j^e | R_m^e = −VaR_m(p)) / (−VaR_m(p))

so the relevant beta is the asset's **contribution to the market portfolio's VaR** at the
investor's own admissible probability, not its unconditional covariance.

**The linear tail model, which makes that object estimable.** Assume that *only under
extremely adverse market conditions* the asset return is linear in the market return:

    R_j^e = β_j^T · R_m^e + ε_j ,     for R_m^e < −VaR_m(p̄)

with `ε_j` mean-zero and uncorrelated with the market in that region. Then, for any
admissible probability `p` deeper than the model's threshold `p̄`, the idiosyncratic term
drops out of the conditional expectation and **`β_j^AB = β_j^T` exactly**. The tail beta is
not a heuristic downside measure; it *is* the pricing beta of the safety-first equilibrium,
given the tail model.

**How this differs from the objects already in the folder.** A **downside beta** (Ang–Chen–Xing)
conditions on the market being below its *mean* — a soft condition that keeps roughly half
the sample. A **semibeta** conditions on the signs of both legs. **Lower tail dependence**
(tonight's other notes) is the limiting *probability* that both legs are in their joint
tail. The tail beta is the *slope* in the market's extreme-loss region: it answers "how much
does this name fall when the market falls a lot", where LTD answers "how often do their worst
days coincide". Both-legs conditioning enters only through the dependence term of the
estimator, not through a subsample of days on which both legs were bad.

**And how it differs from the Kelly–Jiang object**, which the companion note also
distinguishes: that is a loading on an aggregate tail-risk *factor*; this is a pairwise
sensitivity to the market's own tail.

## Construction recipe

**Data and window.** Daily excess returns for the name and for the market. The estimation
window is **60 months of daily returns (≈1,250 observations)**, re-estimated at the start of
every month. The paper's stated reason for using daily rather than monthly data is the whole
problem this cluster is about: *"A potential difficulty with the estimation of tail betas is
the low number of observations that correspond to extremely adverse market conditions.
Researchers often estimate market betas based on the past 60 monthly returns. Such a low
number of observations is insufficient for our purpose."*

**The heavy-tail assumption.** Both legs are assumed regularly varying in the left tail:

    P(R_m^e < −u) ~ A_m · u^(−α_m)   and   P(R_j^e < −u) ~ A_j · u^(−α_j),   as u → ∞

with `α` the tail index and `A` the scale. The idiosyncratic term is independent of the
market, and the linear tail model induces the dependence between the two tails.

**The estimator — four pieces, all computable from daily closes.** Write losses as
`X_t = −R_t^e`, rank them, let `n` be the window length and `k` the number of tail
observations used:

    β̂_j^T = τ̂_j(k/n)^(1/α̂_m) · V̂aR_j(k/n) / V̂aR_m(k/n)

1. **The market tail index `α̂_m`, by the Hill (1975) estimator** on the `k` largest market
   losses:

       1/α̂_m = (1/k) · Σ_{i=1..k} [ log X^(m)_{n,n−i+1} − log X^(m)_{n,n−k} ]

   i.e. the mean log-excess of the top `k` losses over the `(k+1)`-th.
2. **The tail dependence `τ̂_j(k/n)`, a nonparametric joint-exceedance count:**

       τ̂_j(k/n) = (1/k) · Σ_{t=1..n} 1{ X^(j)_t > X^(j)_{n,n−k}  AND  X^(m)_t > X^(m)_{n,n−k} }

   the fraction of the name's own `k` worst days that are also among the market's `k` worst
   days. **This is the both-legs conditioning, and it is the piece that is thin by
   construction.**
3. **`V̂aR_j(k/n)` and `V̂aR_m(k/n)`**, each estimated by the `(k+1)`-th highest loss of the
   respective series. Their ratio is a scale term, exactly as a conventional beta carries a
   ratio of volatilities.

**Choosing `k`, and the paper is explicit that the asymptotic theory does not help.** The EVT
conditions (`k → ∞`, `k/n → 0`) are *"not relevant for a finite sample size"*; low `k` gives
high variance, high `k` admits ordinary days and biases the estimate. The authors use
**`k = 50` in a 60-month window, i.e. `k/n ≈ 4%`**, and report the results robust at
**`k = 30`**.

**The regularity condition.** The approach needs `α_j > α_m / 2`. They measure `α̂_m ≈ 3.5`
on average for the market, so the condition reduces to `α_j > 2` — satisfied whenever
individual excess returns have finite variance. Worth knowing, not worth testing per name.

**The alternative estimator the authors tried and rejected.** A conditional regression on the
`k` largest market losses (in the spirit of Post–Versijp's regressions conditional on market
returns below a fixed percentage). Their results are robust to it, **but** that estimator
*"yields a less persistent ranking of firms over time"* and a *smaller* differentiation of
losses in extreme downturns. **This matters directly for the lab: the obvious cheap
implementation — regress the name on the market over its worst days — is the version the
source says is worse, and it says so for the reason a candidate would care about
(persistence).**

**Portfolio formation.** At each window end, rank names on tail beta (or on the spread
between tail beta and market beta) and form five equal-count portfolios, equal- and
value-weighted. The paper's diagnostic split is to label months by whether the excess market
return fell below a stated threshold ("adverse", a small minority of the sample — 54 months
across the whole panel) and to read the same portfolio's returns separately in the adverse
and in the remaining ("usual") months.

**The additivity identity, which is a construction tool rather than a result.** Under the
linear tail model, for non-negative weights,

    R_P^e = (Σ_j w_j β_j^T) · R_m^e + Σ_j w_j ε_j ,   for R_m^e < −VaR_m(p̄)

so **a portfolio's tail beta is the weighted average of its constituents' tail betas.** The
total tail risk of the book then aggregates systematic and idiosyncratic parts via Feller's
convolution theorem — the probability of a large portfolio loss is approximated by the sum of
the two component probabilities, because for heavy tails the sum's tail is the sum of the
tails.

## Robustness evidence (qualitative only)

Signs, significance, breadth and counts only; no magnitudes.

- **The measure works as a risk measure.** Sorting on historical tail beta produces a strongly
  monotone ordering of average losses in *future* adverse months, with large t-statistics
  throughout, and the quintile transition matrices show the ranking is persistent. The
  authors' summary: historical tail betas *"are able to capture the sensitivity to future
  systematic tail risk."* This is the part a risk manager wants and it is not in dispute.
- **The premium is absent.** The unadjusted spread between the high- and low-tail-beta
  portfolios is not significantly different from zero; CAPM- and three-factor-adjusted
  spreads are slightly positive and still insignificant (t-statistics between about 0.6 and
  1.0); and this holds equal-weighted and value-weighted, and within presorted size cohorts.
  The authors state the conclusion as a failure to reject: they *"cannot reject the null
  hypothesis that having an exposure on systematic tail risk did not receive an additional
  (ex post) risk premium."*
- **The conditional decomposition, which is the single most useful fact in this note.** The
  tail-beta-minus-market-beta spread portfolio earns a **significantly positive** average
  risk-adjusted return in *usual* months and a **significantly negative** one in *adverse*
  months — the latter with much larger t-statistics — and the two net to an insignificant
  unconditional average. This pattern reproduces **inside every presort the paper runs**:
  idiosyncratic volatility, coskewness, cokurtosis, past one-month return, past 2–12 month
  return, past 13–60 month return, volume and size. **A long book on the high-tail-beta end is
  therefore a bet that gets paid a small amount most of the time and hands it all back in the
  tail** — which is what a risk exposure with no premium looks like from the inside.
- **Idiosyncratic volatility.** The size of the tail-beta-minus-beta spread is **U-shaped** in
  idiosyncratic volatility, which the authors read as intuitive: both a strongly positive and
  a strongly negative spread signal departure from linearity with the market, and residual
  standard deviation picks up departures of either sign. The conditional usual/adverse pattern
  holds in every ivol cohort.
- **Subsample robustness.** Re-run on a pre-2007 cut (to test whether late-sample turmoil
  erased the premium): the adjusted spread rises slightly and remains insignificant, while the
  positive-in-usual and negative-in-adverse components remain **strongly** significant.
  Re-run from January 1978 (the CRSP NASDAQ-entry structural break) and on NYSE firms only:
  robust.
- **A weak negative premium in the small and medium cohorts**, which the authors treat as
  further evidence against a positive one.
- **The one interpretation that could rescue a premium, and the authors' own argument against
  it.** Time variation in true tail betas could attenuate a measured premium when sorting on
  historical estimates. But their historical estimates demonstrably differentiate future
  extreme-downturn losses, so that story *"is satisfactory only if the risk premium for
  loading on systematic tail risk is rather low, which suggests that the room for a positive
  systematic tail risk premium in the cross-section of expected returns is limited."* Their
  proposed explanations for the absence are agency (managers less concerned with tail
  performance than their clients are) or inattention to cross-sectional tail-risk differences.
- **Honesty gaps.** No transaction costs — it is an asset-pricing test and does not claim to
  be a strategy. No multiple-testing treatment. Upside tail betas are defined and left
  untested on the grounds that the safety-first framework makes them irrelevant to pricing.

## Implementability here

- **The estimator is cheap, and cheaper than tonight's other one by orders of magnitude.** A
  Hill mean-log-excess, a joint-exceedance count, and two order statistics — all of them
  vectorised `numpy` over a rolling window, with **no optimisation anywhere**. Where the
  copula route needs a five-parameter MLE per name per date (the companion notes estimate
  ~70,000 fits per `generate_weights` call on this panel, which is out of budget), this route
  is a few sorts and a boolean AND. **If a tail-dependence candidate is ever written here,
  this is the estimator that fits inside the protocol's ~60s per call.**
- **But the window is the problem, and it is a hard one on this panel.** 60 months of daily
  data is ~1,250 observations, and under protocol v2 a column only appears once the name has
  been eligible. A five-year lookback therefore silently restricts the book to long-standing
  index members and throws away every recent entrant — which is exactly the `#431`-class
  selection the folder has flagged before (index membership is an event, not a sample frame).
  Shortening the window to make coverage acceptable cuts `k` or raises `k/n`, and the paper is
  explicit that both directions hurt. **Measure the eligible-name coverage of a 1,250-day
  window on the validation panel before writing anything.** That is a free `groupby` and it
  may end the vein on its own.
- **The additivity identity is the part worth stealing even if no candidate is written.** A
  long-only book's tail beta is the weighted average of its names' tail betas, exactly, under
  the linear tail model. That makes a tail-beta *constraint* a **linear** constraint on `w` —
  so it composes with `#508`'s shortfall LP and with `#555`'s linear-fractional CDB program
  without changing either's class. It is the cheapest tail-risk control in the folder: no
  covariance matrix, no PSD repair, one dot product.
- **The refutation is the operative content, and it transfers with unusual force.** This lab
  has already measured that **Sharpe is flat in beta on this panel** and that the
  low-volatility anomaly is absent (2026-10-09/10, five reproductions). This paper is the tail
  analogue of that measurement, made independently: an exposure that demonstrably predicts
  crash losses earns nothing unconditionally. Put the two together and the prior on any
  long-only tail-exposure book — either sign — is that it earns in proportion to the risk it
  takes and shows no skill against the pool. **The high-tail-beta end is a risk-seeking book
  the lab has not tried; the low-tail-beta end is a de-risking book the lab has closed.** The
  conditional decomposition above says the first one's returns are *positive in usual months
  and negative in adverse ones*, so on a 2018–2023 validation window its measured skill will
  be dominated by how many adverse months that window happens to contain — which is a
  statement about variance, not about edge, and it is a reason to expect a wide interval
  rather than a null.
- **It also prices the obvious shortcut.** The cheap thing a session would reach for — regress
  each name on the pool over the pool's worst days — is the conditional-regression estimator
  the authors tried and found *less persistent*. Persistence is the binding property for a
  tradeable sort (it is exactly what makes the companion paper's unrefined predictive test
  insignificant), so **the shortcut is worse in the dimension that decides the trial**, and
  this note is the source for saying so without spending a trial to find out.
- **What cannot be reproduced.** The FF3 residual idiosyncratic volatility used for presorting
  (needs the factor library), the NYSE breakpoints, and the risk-free and market series from
  the standard library — though the protocol's own `RATE_US3M` seed and the equal-weight
  eligible pool are serviceable substitutes, and the pool is the benchmark the gate actually
  grades against.

## Related

- `2026-12-02-firm-level-lower-tail-dependence-worldwide.md` — tonight's primary, and the
  source this one contradicts. Forty countries, copula-based LTD, a premium on the
  crash-sensitive end. **The contradiction is real and is not resolved by these three
  sources.** What can be said: the two measures are different functionals (a probability
  versus a slope), estimated by opposite philosophies (whole-distribution extrapolation versus
  tail-only counting), over samples that overlap but are not identical, and in one case
  multi-market and in the other US-only. Anyone writing a candidate must pick one and say why.
- `2026-12-02-lower-tail-dependence-copula-construction-and-the-horse-race.md` — the
  construction parent of the other side, and the note that reports how much LTD shares with
  downside beta, coskewness, cokurtosis and the Kelly–Jiang tail-risk beta.
- `2026-11-29-downside-beta-around-the-world-and-the-us-exception.md` — the multi-market
  refutation of the *downside-beta* premium. **This note is the single-market refutation of
  the tail-beta premium, which makes two independent refutations of a sign- or
  tail-conditioned second-moment premium against one multi-market confirmation of a
  copula-based tail-probability premium.** That is the honest state of the vein and the
  folder should carry it that way.
- `2026-11-29-realized-semibetas-signed-covariation-in-the-cross-section.md` — the signed
  second-moment decomposition the lab has already measured and refused (`#54`, `#55`, research
  `#545`, closed 2026-12-01). The tail beta is a *third* object: neither a semibeta nor a
  downside beta, conditioned on a far deeper threshold.
- `2026-10-23-generalized-deviation-measures.md`,
  `2026-10-23-noise-sensitivity-of-risk-measures.md` — the two prior notes that mention a
  "tail beta" in passing, both in a risk-measure-axioms context rather than as a
  cross-sectional characteristic. This is the folder's first dedicated treatment.
- `2026-12-01-extreme-linkage-and-the-gaussian-tail-independence-benchmark.md` — the Hill-type
  machinery and the pretest problem at index level; the `τ̂(k/n)` count here is the same family
  of estimator applied to a name against its market, and the pretest caution applies to it
  identically: a small `τ̂` cannot be distinguished from asymptotic independence without one.
