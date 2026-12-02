---
title: "FIRM-LEVEL lower tail dependence in FORTY national markets — the source the [2026-12-01] aim asked for and said probably did not exist, the construction operator that makes a sign-conditioned score WITHIN-SESSION by pairing each name with its OWN domestic market, the thin-tail answer by parametric extrapolation rather than by counting, and the honest finding that the TRADEABLE version is insignificant until the top volatility decile is dropped and remains insignificant in ASIA"
authors: Weigert
year: 2016
venue: "Review of Asset Pricing Studies 6(1), 135–178 — Tier 1 (Oxford/SFS peer-reviewed asset-pricing journal; the companion of the JFQA article filed beside it tonight). Full text read from the author's own institutional deposit at the University of Neuchatel (libra.unine.ch), the December 2015 version of the manuscript."
url: https://doi.org/10.1093/rapstu/rav019
citations: "36 (Crossref `is-referenced-by-count`, DOI:10.1093/rapstu/rav019, checked 2026-12-02). Semantic Scholar's DOI endpoint returns `Paper with id DOI:10.1093/rapstu/rav019 not found` (checked 2026-12-02); no count was taken from it rather than guessing. OpenAlex not consulted (budget reserved per the standing rule). Per the rubric, tier was NOT downgraded on the modest absolute count: the venue is peer-reviewed, the method's parent article (Chabi-Yo–Ruenzi–Weigert, filed tonight) carries 157 Crossref citations, and this is the multi-market extension of it."
sample_period: "January 1980 – December 2014 of daily data; LTD/UTD panel begins one year into each country's data (the pre-sample copula-selection year), and the last 12-month return period starts January 2014. Country start dates vary with Datastream availability; the pooled asset-pricing window is 1981–2011 for the contemporaneous tests."
markets: "FORTY countries, 49,409 individual common stocks (dead and alive), all major exchanges per country. US from CRSP (NYSE/AMEX, share codes 10/11); the other thirty-nine from Datastream International. Geographic subsamples reported: United States, America, Europe, Africa/Oceania, Asia, and worldwide including/excluding the US. FIRM-LEVEL cross-section, not index-level."
tier: "A. Peer-reviewed Tier-1 asset-pricing journal; the widest firm-level sample in the vein (forty countries, ~49k names, 35 years of daily data); survivorship addressed explicitly (dead stocks retained); the Ince–Porter Datastream data-quality screens applied by name; robustness across four market-return proxies, randomly-chosen copulas, four weighting/currency/factor-adjustment panels and six geographic subsamples; and — the reason it is Tier A rather than B — it reports its own TRADEABLE test as INSIGNIFICANT before rescuing it with a stated screen, instead of leading with the contemporaneous result. Qualifications, all material: NO transaction costs anywhere in the paper (stated in as many words); no formal multiple-testing treatment of the country-determinant battery; the predictive result depends on one post-hoc exclusion whose motivation is argued but not pre-registered; and the version read is the author's accepted manuscript rather than the typeset article."
validation_overlap: false
published_post_2018: false
read: "Full text of the December 2015 manuscript, `libra.unine.ch/bitstreams/5415c74d-bdbc-479d-9421-ec66edd94613/download`, HTTP 200 on the first request (590 KB). `pdftotext -layout` -> 169.2 KB of text, 569 instances of ` the `, zero `( )` / `(  )` hits: clean, no Caesar shift, no math dropout. NOTE for the method log: `file -b` reported '6 page(s)' for what is a complete ~40-page article — the 2026-10-07 lesson that a page count is not a completeness check, now at its fourth recorded instance. Read in place: the abstract and introduction; section 1.1 (the LTD definition and the copula machinery); section 1.2 (data, screens, the country table); sections 2.1 and 2.2 and the horizon discussion; the market-proxy and copula-choice robustness block; section 3 and 3.1 in full (persistence, the predictive sorts, the volatility refinement); the conclusion; and Appendix A.1–A.2 in full (the two-stage estimation procedure, the twelve basic copulas and their closed-form tail coefficients, and the canonical-MLE step)."
anti_lookahead_note: "The paper reports contemporaneous and predictive return spreads, alphas and Fama–MacBeth slopes over 1981–2011/2014. NO return spread, alpha, or annualised premium is recorded in this note. What is recorded is (a) the construction, in full; (b) the pattern of SIGNS and SIGNIFICANCE across regions, weighting schemes, currencies and factor adjustments — the form `research/README.md` explicitly permits; and (c) persistence REGRESSION coefficients, which are properties of the signal's own autocorrelation and not performance figures. The sample ends 2014, so nothing here touches the lab's 2018–2023 validation split, and the folder must not extrapolate the paper's aggregate-LTD time path (which it plots) past its sample. Nothing in this note is post-2023."
access_note: "`libra.unine.ch/bitstreams/<uuid>/download` — the University of Neuchatel DSpace repository. HTTP 200, genuine PDF, clean text, first request, for TWO different papers tonight (this one and the Chabi-Yo–Ruenzi–Weigert JFQA article, the latter as the TYPESET published version complete with Cambridge Core download stamps). **Nominate as a standing channel.** It is the deposit of an author who has moved institutions, which is why it holds papers whose publisher pages are closed, and it is the [2026-10-04] co-author-institution procedure paying off on the first try. The bitstream uuids are not guessable: they came out of a plain web search naming the title. Also recorded: `repub.eur.nl/pub/112177/Repub_112177_O-A.pdf`, which a search result named as the open-access version of tonight's third source, is a DIFFERENT ARTICLE by the same two authors ('Systemic risk and bank business models', JAE 2018) — HTTP 200, genuine PDF, clean text, wrong paper. A thirteenth 'looks like an answer' mode, and the cheapest detector is to read the first 600 characters of the extract before parsing anything."
---

## Why this source was admitted

The [2026-12-01] open-questions entry set this session's primary aim as the one gap the
index-level signed-comovement cluster opened and could not close: **the step from an
index-level dependence statistic to a FIRM-LEVEL cross-section.** It set four admission
criteria and predicted the likely outcome — that every admissible source would turn out to
condition on one leg only (a downside beta, a semibeta, a coskewness), which would mean the
both-legs statistic is an index-level object in the literature and the lab's firm-level
version is unvalidated by construction.

**That prediction is wrong, and this note is the counter-example.** All four criteria are met:

1. **A sign- or tail-conditioned dependence statistic on the cross-section of individual
   stocks, not on market or portfolio indices.** The object is the lower tail dependence
   coefficient between *one stock's* daily return and its *domestic market's* daily return —
   a conditional probability on both legs simultaneously, estimated per stock per month, and
   the paper's unit of observation is the firm-month.
2. **More than one national market.** Forty, with six geographic subsamples reported
   separately.
3. **It states what it does about the thin-tail problem**, and its answer is a *design
   choice*, not a sample-size fix — see the construction recipe.
4. **It needs nothing but daily closes** for the signal itself. The screens and the control
   variables need more; the adaptation is in the implementability section.

The pre-download detector run over all 342 prior notes returned **zero** hits for
`Chabi-Yo`, `Weigert`, `Van Oordt`, `crash sensitivity`, `crash aversion`, `Hill estimator`
and `systematic tail`, and the nonzero hits (`lower tail dependence` 1, `tail beta` 2,
`copula` 7) were all opened: every one is index-level or risk-measure-theoretic. The object
is genuinely unfiled.

## Mechanism

**The economic story is crash aversion, and it is a risk premium, not a behavioural
mispricing.** If investors derive disproportionate disutility from large losses — the
safety-first tradition from Roy (1952) through the rare-disaster literature — then an asset
whose worst outcomes arrive *at the same moment* as the market's worst outcomes destroys
wealth exactly when marginal utility is highest. Such an asset is unattractive to a
crash-averse investor and must be held at a discount, i.e. must offer a higher expected
return. Conversely an asset whose returns decouple from the market in the left tail is a
hedge, and an investor willing to pay for that hedge accepts a lower expected return on it.

**Why the conditioning has to be on the tail rather than on the sign.** The paper's own
justification (via Embrechts–McNeil–Straumann) is that linear correlation does not capture
joint extreme events once the bivariate distribution is non-normal: two assets can have an
identical correlation and completely different probabilities of crashing together. This is
the same point as the Gaussian tail-independence theorem already filed
(`2026-11-26-correlation-is-not-the-dependence-and-the-tail-where-it-vanishes.md`), applied
one level down — to a stock against its market rather than to a market against a market.

**The formal object.** Following Sibuya (1960),

    LTD := lim_{u -> 0+} P( r_i <= F_i^{-1}(u) | r_m <= F_m^{-1}(u) )

with `F_i`, `F_m` the marginal CDFs of the stock and market return. It is the limiting
conditional probability that the stock is in its own lower `u`-quantile given that the
market is in its lower `u`-quantile, so it lives in `[0,1]` and is **zero under asymptotic
independence**. The mirror object is

    UTD := lim_{u -> 1-} P( r_i >= F_i^{-1}(u) | r_m >= F_m^{-1}(u) ),

read as upside potential: a name that peaks when the market peaks, which under the
Ang–Chen–Xing framework investors will hold at a discount.

**Two properties that matter for how a candidate would be written.** LTD is
*scale-free and marginal-free* by construction — it is a function of the copula alone, so
it is invariant to each leg's own volatility and to any monotone transform of either leg.
That is the opposite of a beta, which scales with the ratio of volatilities. And LTD is a
*probability*, not a sensitivity: it says how often the two tails coincide, never how far
the stock falls when they do. The source filed beside this one
(`2026-12-02-tail-beta-evt-estimation-and-the-absent-premium.md`) measures the magnitude
instead, and reaches the opposite pricing conclusion.

## Construction recipe

Enough detail to implement without re-reading the paper. The estimator is the
Chabi-Yo–Ruenzi–Weigert procedure; the companion note carries its US-market origin and the
simplifications the authors themselves fall back on.

**Step 0 — the market leg, and this is the single most important line in the note.** `r_m`
is the **domestic** market return of the country in which the stock is listed, computed as
the value-weighted average return of all stocks in that country, **excluding stock `i`
itself** (the paper's stated reason is to remove the endogeneity of a name against a market
it is part of). Not a global index. Not a regional pool.

**Step 1 — the copula kit.** Twelve basic bivariate copulas in three groups of four:

| group | members | tail coefficient |
|---|---|---|
| lower-tail dependent (`C_LTD`) | Clayton, rotated Gumbel, rotated Joe, rotated Galambos | `2^(-1/θ)` for Clayton and rotated Galambos; `2 − 2^(1/θ)` for rotated Gumbel and rotated Joe |
| asymptotically independent in both tails (`C_NTD`) | Gauss, Frank, Plackett, FGM | zero in both tails |
| upper-tail dependent (`C_UTD`) | Joe, Gumbel, Galambos, rotated Clayton | `2 − 2^(1/θ)` / `2^(-1/θ)` in the upper tail |

Every one has a **closed form for its tail coefficient**, which is why no simulation is
needed anywhere in the procedure.

**Step 2 — the flexible copula.** No single basic copula can carry lower and upper tail
dependence at once, so form a convex combination of one member of each group (Tawn 1988: a
convex combination of copulas is a copula):

    C(u1,u2;Θ) = w1·C_LTD(u1,u2;θ1) + w2·C_NTD(u1,u2;θ2) + (1−w1−w2)·C_UTD(u1,u2;θ3)

Five free parameters: `θ1, θ2, θ3, w1, w2`. There are `4×4×4 = 64` such combinations.

**Step 3 — the tail coefficients fall out of the weights.** Because the `C_NTD` and `C_UTD`
members contribute nothing in the lower tail,

    LTD* = w1* · LTD(θ1*)        and        UTD* = (1 − w1* − w2*) · UTD(θ3*)

so **the whole estimate is one weight times one closed form.** This is the step that makes
the method cheap: there is no tail-region subsetting and no numerical limit.

**Step 4 — estimation, canonical MLE (Genest–Ghoudi–Rivest 1995).** Replace both marginals
by their *scaled empirical* CDFs, `F̂(x) = (1/(n+1)) Σ 1{r_k ≤ x}` — i.e. convert each leg
to pseudo-observations `rank/(n+1)` on `(0,1)` — then maximise the copula likelihood on the
pseudo-observations. The marginals are therefore never specified, which the paper gives as
the reason for choosing this route: no misspecification of the marginal distributions can
contaminate the dependence estimate. (It is also what makes the GARCH-filtering robustness
of the companion note sensible rather than redundant.)

**Step 5 — which of the 64, decided once per country in a pre-sample year.** Using the first
year of daily data available for a country, fit all 64 combinations for every stock in that
country, and select the combination with the highest log-likelihood *per stock*; the
country's copula is then the **modal** choice across its stocks. Fixed thereafter.

**Step 6 — the rolling panel.** For each stock `i` and each month `t`, re-estimate the five
parameters of the country's chosen combination on a **rolling 12-month window of daily
returns** (~250 observations), and read `LTD_{i,t}` and `UTD_{i,t}` off step 3. The result is
a firm-month panel. The 12-month window is chosen explicitly to trade off two stated
concerns: *"I need a large number of daily observations to obtain reliable estimates"* versus
the need to let a time-varying exposure move.

**Step 7 — the answer to the thin-tail problem, stated as the design choice it is.** The
estimator **never conditions on the tail observations**. It fits a parametric dependence
structure to the *entire* 12-month joint sample and then evaluates that structure's
*analytic limit* at the tail. The companion article states the trade-off in as many words:
extreme dependence *"is not estimated based on a small number of observations in the tail
exclusively but ... information from the whole joint distribution can be used."* The price
is parametric extrapolation into a region where there are almost no data — which is exactly
the choice the third source tonight refuses.

**Step 8 — the portfolio formation the paper tests.** Monthly, within country, sort names
into quintiles on the LTD estimated over the past 12 months; equal-weighted; evaluate
returns over the following month (predictive) or the same 12 months (contemporaneous).
Newey–West with 12 lags for the overlapping-horizon tests.

**Step 9 — the screens, which are part of the recipe and not hygiene.** A daily return is
set missing if the name's market cap is below the 5th percentile of its country that day; a
stock-month needs at least five non-zero daily returns; daily returns are winsorised at 1%;
a stock-year needs at least 70 non-missing daily observations; a country needs at least 30
qualifying stocks in every month to enter at all.

**Step 10 — the refinement that makes the predictive sort work, and it is a volatility
exclusion.** Classify a name as high-volatility if its trailing one-year return standard
deviation is in the **top decile of its own country**, and **drop those names** before
sorting. The stated mechanism: LTD estimated on a high-volatility name carries more
measurement error, so its LTD is less persistent, so a sort on past LTD proxies future LTD
worse. Measured persistence of LTD (regressing LTD at `t+12` on LTD at `t`) is far lower for
the top-decile-volatility group than for the rest, worldwide and in every geographic
subsample. The excluded group is a small share of the average country's market
capitalisation.

## Robustness evidence (qualitative only)

Signs, significance and breadth only; no magnitudes.

- **Contemporaneous relation.** Positive and significant in the pooled worldwide sample both
  including and excluding US stocks, and positive and significant at the 10% level or better
  in **every** geographic subsample. The slope is largest in the US and smallest in Asia.
- **Multivariate.** Survives joint control for market beta, size, book-to-market, Amihud
  illiquidity, momentum, idiosyncratic volatility and coskewness, in the pooled sample and in
  every subsample.
- **UTD is the weak twin.** Economically weaker throughout and not statistically significant
  in the subsamples — so the asymmetry between the two tails is present at firm level, in the
  same direction as the index-level cluster already filed.
- **Market-proxy robustness, and this is the result that matters most to this lab.** LTD
  remains significant worldwide and in all subsamples when the market leg is (1) the
  **equal-weighted** domestic average, (2) the local index, or (3) the **world index** — but
  the relation is *economically weaker* with the world index. The paper attributes this to
  Griffin (2002): country-specific factor models capture the time variation in stock returns
  better than global ones. **Conditioning on the global pool attenuates the effect; the
  within-country conditioning is the specification that works.**
- **Copula-choice robustness.** Replacing the per-country log-likelihood selection with four
  *ex ante randomly chosen* combinations leaves the impact significant and stable. The
  selection step is therefore not where the result lives.
- **The predictive (tradeable) test, reported honestly and failing first.** Sorting on *past*
  LTD gives a positive but **statistically insignificant** future spread worldwide, worldwide
  ex-US, in Europe, in Africa/Oceania and in Asia; it is significant only in the US and in
  America. The same insignificance holds under value weighting, under USD-denominated
  returns, after an international four-factor adjustment, and in Fama–MacBeth regressions.
  The stated reason is the gap between LTD's persistence coefficient and one.
- **The predictive test after the volatility exclusion.** The spread widens and becomes
  significant worldwide and in **every** geographic subsample **except Asia**, across all four
  of the same panels (value-weighted, USD, four-factor adjusted, Fama–MacBeth). **Asia is the
  one region where the tradeable version does not work, in either form.**
- **Cross-country determinants (mechanism evidence, not implementable here).** The premium is
  stronger in countries with more negative market skewness, higher income per capita, and
  higher Hofstede individualism — consistent with the premium being paid by crash-averse
  investors rather than being a statistical artifact. These require country-level non-price
  data this repo does not have.
- **The honesty gap, stated by the author.** *"Notice that these results do not take into
  account any forms of trading costs and other limits of arbitrage."* There is no cost model
  anywhere in the paper, and by the [2026-11-29] asymmetry rule this is a real gap rather
  than a weak one, because the construction's own refinement step (dropping a volatility
  decile monthly) adds turnover.

## Implementability here

**What is computable from this repo's panel, and what is not.**

- **The signal is computable from daily closes alone.** LTD needs two daily return series and
  a copula fit. No market cap, no fundamentals, no intraday. `scipy.optimize` plus the closed
  forms in step 1 is the whole kit; the `C_NTD`/`C_UTD` members only ever enter through their
  weights, so a minimal implementation needs one lower-tail copula's likelihood and two
  nuisance members.
- **The market leg is the design decision, and this panel makes it ambiguous in Europe.** The
  paper's baseline needs market caps, which this repo does not have — but its own robustness
  table says the **equal-weighted domestic average** works, and that is computable from the
  `eligible` panel by grouping columns on listing market. The lab also holds 42 ETFs, so a
  single-country ETF is an alternative `r_m` with no construction at all. The ambiguity: this
  panel's nine indices are not nine countries. Euro Stoxx 50 overlaps DAX, CAC 40 and AEX, so
  a German name has two candidate "domestic markets"; and **SMI (~20 names) and AEX (~25
  names) are below the paper's own 30-stocks-per-country minimum**, so a within-market
  equal-weighted average for those two is thinner than anything the paper admits. A faithful
  adaptation groups on *listing market* with the Euro Stoxx names assigned to their national
  index, and says out loud that two of the nine groups are under-strength.
- **Runtime is the binding constraint, and it must be measured before a file is written.** The
  protocol calls `generate_weights` about seven times per trial and wants a call under ~60s.
  This construction asks for a five-parameter MLE **per name per rebalance date**: at ~1,000
  eligible names and monthly rebalances over a 6-year validation split, that is on the order
  of 70,000 optimisations per call. That is almost certainly out of budget as specified. Three
  reductions, in the order to try them: (a) use the companion article's own fallback of a
  **single fixed convex combination** (it uses Clayton–Gauss–Galambos) instead of a selected
  one, which removes step 5 entirely and is explicitly shown to be robust; (b) rebalance
  quarterly rather than monthly, which the 12-month estimation window makes nearly free since
  consecutive monthly estimates overlap by eleven twelfths; (c) **replace the MLE with a
  one-parameter Clayton fit**, for which the lower-tail coefficient is `2^(-1/θ)` and `θ` has
  a closed-form method-of-moments estimate from Kendall's tau (`θ = 2τ/(1−τ)`), reducing the
  per-name cost to a rank correlation. (c) is a different estimator and must be labelled as
  one, not presented as the paper's.
- **The region confound: this construction is the FIX, not another instance of it.** The
  lab's [2026-12-01] headline is that on a panel spanning time zones, any score built from the
  sign agreement of **same-dated** returns is an Asia score, and that the threshold for
  refusal is a rank rho above about 0.2 to an Asia (JP+HK) indicator measured on validation.
  LTD against the name's **own domestic market** compares two series that trade in the same
  session, so the session offset does not enter the statistic at all — which is precisely
  what the global-pool conditioning in `#24`, `#25`, `#54` and `#55` could not say. **This is
  the first construction operator in the folder that removes the confound by design rather
  than by correcting the data or quota-ing the book.** It is free to screen: compute the
  within-market LTD score on the validation panel and read its rank rho to the Asia indicator.
  If the operator works, that rho should be near zero; if it is not, the operator does not do
  what this paragraph claims and the whole vein is dead for a few minutes of compute.
- **And the source's own result says Asia is where it fails.** The tradeable spread is
  insignificant in Asia in both the raw and the refined form, in every panel. This panel's
  non-US breadth is Europe plus Nikkei 225 plus Hang Seng, so **the one region the paper
  excludes is one of this panel's three blocs.** Expect a weaker effect here than a US-only
  reading of the literature would suggest, and expect the within-Asia leg to contribute
  nothing.
- **Direction, and the cost of getting it wrong.** The premium is on **strong** LTD — the
  crash-SENSITIVE names. A long-only book here is a deliberately *risk-seeking* book, which is
  the opposite of every de-risking overlay this lab has refuted and is therefore **not
  covered by that closure**. But it collides with a different measured fact: the 2026-10-09/10
  entry establishes that **Sharpe is flat in beta on this panel**, so a book that loads on a
  risk should be expected to earn in proportion to that risk and to show no skill against the
  pool. LTD's correlation to plain beta is moderate (0.34 in the US companion article), so the
  book is not *only* a beta bet — but the screen that decides this is the **bps / beta /
  turnover triple**, never a rank IC, and it should be run on the strong-LTD slice before a
  candidate file exists.
- **Costs and turnover.** Monthly re-sorting on a signal with a persistence coefficient
  materially below one, plus a monthly volatility-decile exclusion, is a churning
  construction, and v3 charges 15–40 bps per side plus transaction taxes. The no-trade band
  (hold the top `K`, keep a held name while it is inside the top `B`) is the one construction
  that paid on this panel and should be carried onto this signal rather than re-derived.
- **What cannot be reproduced.** The paper's screens use market cap and its controls use
  book-to-market; the country-determinant analysis needs skewness, income and cultural
  indices. None of that is in scope. The nearest available screens are the v3 liquidity tier
  and the `eligible` panel's own large-cap admission rule, which already remove the
  microcap corner the paper's 5th-percentile screen targets — see the companion note, where
  the effect is shown to survive excluding small, illiquid and low-priced names.

## Related

- `2026-12-02-lower-tail-dependence-copula-construction-and-the-horse-race.md` — the US parent
  of this method. Carries the construction's origin, the thin-tail argument in the authors'
  own words, the double-sort horse race against beta, downside beta, coskewness, cokurtosis
  and the Kelly–Jiang tail-risk beta, and the robustness this note's screens depend on.
- `2026-12-02-tail-beta-evt-estimation-and-the-absent-premium.md` — the **opposite answer**, on
  both the estimator and the pricing. Measures the tail co-movement's *magnitude* using only
  the `k` worst observations, finds the sort persistent and genuinely predictive of future
  crash losses, and finds **no premium**. Read the two together: the disagreement is the
  cluster's real content.
- `2026-12-01-dynamic-asymmetric-copula-threshold-correlations.md`,
  `2026-12-01-extreme-linkage-and-the-gaussian-tail-independence-benchmark.md`,
  `2026-12-01-coexceedance-counts-and-the-session-ordered-lag.md` — the index-level cluster
  this note is the firm-level answer to. Same asymmetry direction, different unit of
  observation.
- `2026-11-29-downside-beta-around-the-world-and-the-us-exception.md` — **the tension, and it
  must not be papered over.** That source is a multi-market refutation of the *downside-beta*
  premium outside the US; this one is a multi-market confirmation of the *lower-tail-dependence*
  premium in forty countries. They are reconcilable on the evidence rather than by assertion:
  LTD's correlation with downside beta is moderate, and the companion note's double sorts show
  the LTD spread surviving within downside-beta quintiles. The two objects are not the same
  object. But note which way the asymmetry cuts — downside beta fails outside the US, and
  LTD's tradeable form fails in Asia, so **both sources agree that the US is where a
  sign-conditioned premium is most reliably found**, which is the one region whose weight in
  this panel the lab's region-matched null already controls for.
- `experiments/learnings.md`, the [2026-12-01] entry closing research `#545` — the semibeta
  wedge and downside-beta parent are refused on this panel at any sampling interval, with the
  anti-candidate extended to *"any construction whose case is removing the session-offset
  confound from a score the region-matched null already graded."* **This note does not reopen
  that.** `#54`/`#55` were scores built from same-dated returns against a global pool; the
  object here is a different statistic against a within-session market leg, and the honest
  reading is that the lab's closure prices the *old* construction and says nothing about this
  one — while the lab's beta-flatness and de-risking closures say a great deal about which
  *direction* of this one is worth a trial.
- `2026-11-26-correlation-is-not-the-dependence-and-the-tail-where-it-vanishes.md` — the
  theorem that licenses the whole object: a correlation does not pin down tail dependence, and
  under a Gaussian copula the tail dependence is zero at any correlation.
