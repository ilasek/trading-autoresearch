---
title: "Forecasting stock return distributions around the globe with quantile neural networks"
authors: Baruník, Hronec, Tobek
year: 2025
venue: arXiv working paper (q-fin.GN) / SSRN preprint; under review at a journal (the text thanks a named editor and two referees). Tier 2 by this folder's rubric, with the citation gap below.
url: https://arxiv.org/abs/2408.07497 (v2 read in full) · SSRN record https://doi.org/10.2139/ssrn.4925722
citations: 0 (Crossref is-referenced-by-count on 10.2139/ssrn.4925722, and OpenAlex `cited_by_count` on the same DOI, both checked 2026-12-07; Semantic Scholar returned HTTP 429. No journal DOI exists yet)
sample_period: 1995–2018
markets: US plus international regions (Europe, Asia Pacific and others), CRSP/Compustat for the US; "full" and "liquid" (most-liquid) subsamples reported separately
tier: B
validation_overlap: true
published_post_2018: true
---

Read in full: 257 KB of extracted text from the arXiv v2 PDF, 1,425 instances of `" the "`, zero
`( )` dropout, correct title line. **`validation_overlap` is `true` on a technicality worth
stating**: the sample ends in 2018 and the lab's validation window opens in 2018, so the overlap is
at most one year at the boundary. Discount accordingly but do not treat this as a source fitted to
the lab's validation window.

## Mechanism

This is the only source this folder holds that asks, cross-sectionally and across several national
markets, **which features of a stock's return distribution are priced** — and answers it with
decile portfolios rather than with regressions. It is included for that answer, which is largely a
**null**, and not for its forecasting machinery, which this lab cannot run.

The economic content is thin by design and that is the point. The authors forecast the whole
conditional return distribution, read a menu of summaries off it (37 quantiles, then mean,
variance, skewness, kurtosis by numerical integration), and sort on each in turn. The question
"which part of the distribution carries a price" is then answered by which sorts pay. Their answer:
**only the central quantiles, and the mean.** The periphery of the distribution — the tails of the
forecast, and every higher moment — does not sort returns monotonically.

Two mechanistic readings they offer, both useful here:

- **Asymmetry matters only through the mean.** Sorting on the forecast *mean* pays materially more
  than sorting on the forecast *median*, in every region and globally. Since the mean–median gap
  *is* distributional asymmetry, the asymmetry is priced — but it is priced as a shift in the
  centre, not as a separate shape characteristic. A book that already sorts on an expected-return
  forecast has therefore already collected whatever the asymmetry is worth.
- **Extreme quantiles are unlearnable before they are unpriced.** Their own forecast-accuracy
  results degrade at the far quantiles (`τ` out to `0.00005` and `0.99995`), and they say why: an
  event at `τ = 0.00005` occurs about once every 20,000 months, so the target is "inherently hard
  to learn even in a [large] sample". The tail sorts failing is thus overdetermined — it is not
  clean evidence that tail shape is unpriced.

## Construction recipe

Recorded for completeness; the first two steps are **not implementable here** (see below).

1. **Features.** Stock-level characteristics drawn from a 153-anomaly set, plus 18 stock-level
   volatility estimates, plus 5 market-level mean-return variables. CRSP/Compustat for the US.
2. **Model.** A two-stage **multi-head quantile neural network**: one head per quantile level,
   trained on the quantile (check) loss, over a grid of **37 `τ`s** from `0.00005` to `0.99995`
   (dense in the middle: `…, 0.05, 0.075, 0.1, 0.15, 0.2, …, 0.8, 0.85, 0.9, 0.925, 0.95, …`).
   Separate models for the full and liquid samples; monthly out-of-sample refit with a validation
   scheme that the authors state keeps future data out.
3. **Quantiles → a distribution.** Interpolate the 37 forecast quantiles with **cubic B-splines**,
   with linear interpolation in the tails and an explicit monotonicity enforcement step (their
   pseudocode clamps the fitted curve where it would cross), yielding a smooth CDF with no
   parametric assumption.
4. **Distribution → moments.** Mean, variance, skewness and kurtosis by numerical integration of
   the interpolated distribution — a *quantiles-to-moments* step, which is the mirror image of the
   L-moment construction in the sibling note and is the part that transfers.
5. **The sorts.** Each month, decile portfolios on each summary statistic in turn: long the top
   10% of forecasts, short the bottom 10%, equal-weighted (value-weighted in the appendix),
   `t`-statistics with Newey–West standard errors at 12 lags. Reported for the full and liquid
   samples and for each region.

## Robustness evidence (qualitative only)

The findings, in the order that matters for this lab, all stated qualitatively:

1. **Only the central `τ`-quantiles are systematically priced.** Long-short deciles on central
   quantile forecasts are significantly profitable; the peripheral ones are not. The authors state
   this twice, in the abstract and the conclusion, as the paper's main cross-sectional claim.
2. **No higher moment is monotonically priced.** *"Overall, none of the higher moments appear to be
   monotonically priced in the cross-section of stock returns in the liquid or full sample."*
   Long-short returns on variance, skewness and kurtosis are mostly insignificant. Value-weighted
   results are "mostly consistent" with equal-weighted. The exceptions are regional and confined to
   the **full** sample (volatility and skewness in two regions), not the liquid one.
3. **Skewness is non-monotone, and this is the finding with the most leverage here.** *"The results
   for skewness are inconclusive for a monotonic relationship with future returns. However, there
   is a noticeable hill-shaped effect; stocks with low skewness have lower future returns relative
   to stocks with more average skewness. The low returns of the high-skewness portfolio (10) lead
   to a non-monotonic relationship across the decile portfolios."* They add, candidly, that
   *"skewness would be more convincingly priced if 9-1 long-short portfolios were used instead"* —
   and then do not do that, which is the methodology-honesty column earning its place.
4. **Volatility is negative and insignificant in the liquid sample**, and the authors attribute
   that to the large-cap focus: *"consistent with the focus on large-cap stocks, where volatility
   effects are typically weaker."* They read the full-sample pattern as partly microstructure
   distortion in equal weighting.
5. **Mean beats median, everywhere**, as above.

Soundness, honestly. **Strengths:** multi-decade, multi-market, large cross-sections, both
weighting schemes, both liquidity subsamples, dependence-adjusted standard errors, explicit
out-of-sample design, and — rare and decisive for a note's credibility — the paper's headline
cross-sectional results are **nulls that the authors report as nulls**, including one they could
easily have dressed up (the 9-1 remark). **Weaknesses, which cap the tier at B:** zero recorded
citations in two indexes and no journal DOI, so no independent replication and no citation
velocity to read; the whole result is conditional on one forecasting architecture, so a null on
"forecast skewness" is a null on *that* model's skewness forecast and not on realised skewness;
and transaction costs are not modelled anywhere in the portfolio exercise, which for monthly
decile long-shorts on a full sample including illiquid names is a material omission under this
lab's v3 cost schedule.

## Implementability here

**Not implementable as built, and that is most of what this note is for.** The forecasting stage
needs 153 anomaly characteristics from a merged fundamentals database. Under this repo's
constraints — daily OHLCV only, no fundamentals — step 1 is unavailable, so steps 2–4 cannot be
reproduced and **no part of this paper is a candidate strategy here.** It is admitted as *evidence
about the object*, not as a recipe.

What it is worth, under protocol v3 on the ~1,400-name large-cap panel:

1. **It is an independent, multi-market, large-cap corroboration of three of the lab's own
   closures**, which matters because those closures were reached on this panel alone and were
   therefore open to the "the panel is the artefact" objection. Variance not priced, skewness not
   monotonically priced, volatility weak **specifically in the liquid/large-cap subsample** — the
   lab reached all three by measurement and this source reaches them independently with different
   data, a different estimator and a different cross-section. **The folder should stop treating the
   low-volatility and third-moment closures as local to this panel.** Note the direction of the
   agreement, though: this is evidence the *objects* are null, not evidence the lab's *estimators*
   were right, and the sibling notes argue the estimators are suspect.
2. **It supplies the one screen that reconciles a non-monotone truth with a rank-IC null.** The
   lab's skewness evidence is `skew252`'s partial IC of about `0.0095` inside a null block. A rank
   IC — and a Spearman correlation, and a decile long-short — is a **monotone** statistic and is
   near-blind to a hill shape: a characteristic whose middle decile beats both ends has an IC of
   roughly zero *by construction*. This source reports exactly that shape for skewness, in two
   samples and several regions. So the lab's skewness null and a real hill-shaped effect are
   **consistent with each other**, and distinguishing them is free: compute the train-only mean
   forward return by decile of `skew252` and look at the shape, rather than at one correlation.
   That is a diagnostic on an already-computed feature, costs no trial, and is the cheapest item
   this note produces. It generalises — **every IC screen the lab has run is monotone, and the
   folder has no record of a shape check on any of them.**
3. **It prices the "forecast the distribution, then sort on a summary" design out of consideration
   before anyone builds it.** The design's own author-reported conclusion is that everything except
   the centre is unpriced, and the centre is what a plain expected-return forecast already targets.
   A session tempted by distributional forecasting should read finding (1) and stop.

**Pitfalls.**

- **Their "skewness" is a model forecast, not a realised statistic.** Do not record this as
  evidence about realised third moments, and do not let it close the estimator question that
  `notes/2026-12-07-robust-quantile-based-skewness-and-kurtosis.md` opens — the two are about
  different quantities.
- **No costs anywhere in the sort exercise.** Under v3 the lab's own schedule is per-name with
  statutory taxes; a monthly decile rotation across a global panel is not cheap, and nothing here
  has been charged for it. Treat every reported sort as a gross result.
- **`validation_overlap` is `true`**, at the boundary. Nothing in this note should be read as a
  performance expectation for any window, which is why no number from the paper's tables appears
  above.

## Related

- `notes/2026-12-07-robust-quantile-based-skewness-and-kurtosis.md` and
  `notes/2026-12-07-l-moments-as-distribution-summaries.md` — the two estimator notes this one
  supplies the pricing context for. The three together say: the moment estimators are bad, there
  are good replacements, and the best available cross-sectional evidence says the *central* shape
  is the only part with a price — which is also the part the robust estimators measure well and
  the part L-moments are strongest on.
- `notes/2026-09-17-coskewness-and-the-third-moment-estimation-window.md`,
  `notes/2026-09-01-max-lottery-extreme-positive-returns.md` and
  `notes/2026-09-22-arbitrage-asymmetry-ivol-sign-flip.md` — the lab's closed third-moment and
  volatility objects, independently corroborated here, with the large-cap caveat the authors
  themselves draw.
- `notes/2026-10-19-learning-to-rank-cross-sectional-selection.md` — the other source in this
  folder that puts a non-standard loss on a cross-sectional neural net; the quantile (check) loss
  here is the natural sibling of the ranking losses there.
- `notes/2026-09-15-reality-check-max-statistic-under-dependence.md` — relevant to reading a menu
  of 37 quantile sorts plus four moment sorts as evidence; the paper does not deflate for the
  count, and its headline is a null, so the direction of the bias is in its favour.
