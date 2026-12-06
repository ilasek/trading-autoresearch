---
title: "Prospect Theory and Stock Market Anomalies"
authors: Barberis, Jin, Wang
year: 2021
venue: Journal of Finance 76(5) (Tier 1)
url: https://doi.org/10.1111/jofi.13061 — version read: https://nicholasbarberis.github.io/rt33c.pdf (accepted manuscript, "Forthcoming, Journal of Finance")
citations: 196 (Crossref is-referenced-by-count, checked 2026-12-06; the Semantic Scholar DOI endpoint returns "Paper with id DOI:10.1111/jofi.13061 not found" for this real, Crossref-indexed DOI)
sample_period: July 1963 – December 2014 (US, NYSE/NASDAQ/Amex)
markets: US only
tier: A
validation_overlap: false
published_post_2018: true
---

Read **in full** from the first author's own flat `github.io` directory: 237 KB of extracted text,
1,926 instances of `" the "`, zero `( )` dropout, no ASCII shift. One request. The copy is the
accepted manuscript ("Forthcoming, *Journal of Finance*"), so pagination is not the published
pagination; the Internet Appendix sections it refers to (B, E, F, I, J) were **not** read and
anything this note attributes to them is attributed as a pointer, not as a reading.

`published_post_2018: true` — **discount the novelty accordingly**. The sample ends 2014, so
`validation_overlap: false` is clean. Per this folder's anti-lookahead rules **no alpha, pricing
error, `t`-statistic or decile characteristic level is recorded** — the paper's own descriptive
tables of decile volatility, skewness and gain overhang are deliberately omitted and only their
*orderings* are given. The single number below is a 50%/year investor-turnover calibration input,
which sets the model's horizon and is not a performance figure.

## Mechanism

This is the **forward-looking** companion to `TK`
(`notes/2026-12-06-prospect-theory-value-of-the-past-return-distribution.md`), and the pair
disagree in a way that is this note's most useful content for the lab. Where
Barberis–Mukherjee–Wang assume investors represent a stock by the distribution of its **past**
returns, this paper assumes they hold accurate beliefs about the distribution of its **future**
returns and evaluate *that* by prospect theory plus **narrow framing** (evaluating a new risk to
some extent in isolation from the rest of the portfolio). Preferences are mean-variance *plus* a
prospect-theory-and-narrow-framing term; the first component alone would give the CAPM.

The paper's central structural claim is that in such an economy an asset's expected return depends
on exactly **three** characteristics beyond its beta, and that the three push in **opposite**
directions:

- **return volatility → higher** required return. Loss aversion plus narrow framing makes a
  volatile stand-alone payoff unappealing.
- **return skewness → lower** required return. Probability weighting overweights the tails of the
  asset's own distribution, so positive skewness is attractive.
- **capital gain overhang → higher** required return. The value function's concavity over gains
  and convexity over losses means an investor sitting on a large prior gain in a name requires
  more to keep holding it. (Grinblatt–Han 2005; Li–Yang 2013.)

The contribution is **not** any of those three intuitions, each of which predates the paper. It is
that **because the three have opposite signs, no sign can be read off prospect theory without a
quantitative model** — and the paper supplies one. Empirically the three characteristics are
strongly **correlated across anomaly deciles**: when the typical decile-1 stock is more volatile
than the typical decile-10 stock it is also almost always more positively skewed and sitting on a
more negative gain overhang. So the three forces almost always fight, and which wins is an
arithmetic question, not a theoretical one.

A theoretical obstacle is worth recording because it is also a modelling lesson: with prospect
theory preferences and identical investors, **the symmetric equilibrium does not exist**. The
authors construct an equilibrium in which identical investors hold *different* portfolios
corresponding to non-unique maxima of the same objective. In the calibration **no investor shorts
in equilibrium** — even where holdings are heterogeneous, the lower optimum is non-negative —
which is a point of contact with a long-only lab, though it is a property of their calibration
rather than a theorem.

## Construction recipe

Reported for completeness and because the sign structure is reusable; see "Implementability here"
for why the pipeline as written is **not** a candidate.

1. **Anomaly deciles.** Each month from July 1963 to December 2014, rank all NYSE/NASDAQ/Amex
   stocks on the anomaly characteristic and form deciles. The economy is modelled as `N = 1000`
   stocks, 100 per decile, all stocks within a decile identical and carrying that decile's typical
   characteristics. `N = 1000` rather than 10 because a model-predicted return depends on the
   asset's weight in the market portfolio.
2. **Four inputs per decile per month.**
   - **beta** — each stock's beta from **daily returns over the following year**, averaged across
     the decile's stocks.
   - **capital gain overhang** — per stock, the percentage gain or loss since purchase for the
     average investor, averaged across the decile. Computed by the **Grinblatt–Han (2005)** route,
     `(P − R)/P` with `R` the turnover-weighted reference price built from past trading volume;
     chosen over Frazzini's mutual-fund-holdings route because it is easier to compute and covers
     both individual and institutional investors, and the two are reported to give similar
     estimates.
   - **return volatility and return skewness** — **the cross-sectional standard deviation and
     skewness of the next year's realised returns of the 100 stocks in the decile.**
3. **Horizon — one year, and the reason is behavioural.** Individual-investor portfolio turnover of
   order 50%/year implies a two-year average holding period; the decision point sits halfway, so
   the forward interval is one year. Volatility and skewness are therefore **annual**.
4. **Averaging.** Repeat monthly, giving a time series per decile per input; take each series'
   mean. Four numbers per decile.
5. **Pricing.** Feed the four numbers into the model's first-order condition (their equation 20),
   determine whether investors hold identically or heterogeneously in that asset, and solve for the
   expected return. The parameters are prospect theory's experimentally estimated ones, not fitted
   to returns.
6. **Cost.** The solution needs **numerical integration and takes "a few minutes of computing
   time"** per asset.

**Why cross-sectional rather than time-series volatility and skewness.** The authors argue it
measures what a forward-looking investor cares about; it mimics a plausible real-world heuristic
(look at similar stocks, check whether any posted an extreme right-tail return); and it is stable
month to month, so investors could learn it from a short sample. Footnote 20 records that they
**did** consider the time-series alternative — per-stock volatility and skewness of **daily**
returns over the next year, averaged across the decile — and rejected it because converting daily
to annual skewness needs assumptions about return autocorrelation. **Both variants are
forward-looking.** No backward-looking variant is reported.

## Robustness evidence (qualitative only)

- **Coverage.** 23 anomalies, chosen as a representative set: the 11 of Stambaugh–Yu–Yuan, 11 more
  from the 97 of McLean–Pontiff, one from a referee — explicitly **not** selected on prior beliefs
  about whether prospect theory would explain them. Section V.B repeats the exercise on a different
  anomaly set.
- **Performs well on 14**, in the sense of predicting a substantially higher CAPM alpha for
  whichever extreme decile empirically has the higher alpha: **momentum, failure probability,
  idiosyncratic volatility, gross profitability, expected idiosyncratic skewness, return on assets,
  capital gain overhang, maximum daily return, O-Score, external finance, composite equity issuance,
  net stock issuance, post-earnings-announcement drift, difference of opinion.** All 14 are
  explained the **same way**: the low-average-return extreme decile has more volatile, more
  positively skewed returns and a lower gain overhang, and quantitatively the skewness-and-overhang
  effect dominates the volatility effect.
- **Performs poorly on seven** — predicts a substantial decile spread **of the wrong sign**:
  **size, value, long-term reversal, short-term reversal, accruals, asset growth, investment.**
- **No strong prediction on two**: net operating assets, organisational capital.
- **Why the failures fail.** For five of the seven (value, investment, long-term reversal,
  accruals, asset growth) a large fraction of the anomaly's return accrues **around earnings
  announcement dates**, which the authors read as evidence those anomalies are **belief-based**
  (mistaken forecasts, corrected at announcements) rather than **preference-based**. They propose
  that split as a general taxonomy. Short-term reversal is set aside separately as widely thought
  to be a liquidity phenomenon. An alternative within-model account is that investors' beliefs
  about volatility/skewness are themselves wrong — their Internet Appendix J asks how large a
  skewness-belief error the value premium would require.
- **Against factor models.** Average absolute pricing error across the 23 long-short anomaly
  portfolios: **better than the CAPM and the Fama-French three-factor model, similar to the Carhart
  four-factor model, worse than the Fama-French five-factor model and a six-factor
  five-plus-momentum model.** The authors' own framing of why "similar to Carhart" is striking:
  Carhart was constructed in full knowledge of several of these anomalies and theirs was not.
- **Time variation.** The model is reported to explain time variation in anomaly alphas, attributing
  it to changes in stocks' volatility, skewness and gain overhang over time. **No dated figures
  recorded.**
- **One scope limit on a neighbouring mechanism.** Wang–Yan–Yu's proposal that higher volatility can
  *lower* an expected return for an asset trading at a loss (the convex region of the value
  function) is reported **not** to operate here: for almost all 230 decile-assets priced, return
  volatility exceeds the absolute gain overhang, so investors sit near the kink and higher
  volatility raises the required return.
- **Replication status.** None found. Single market, single sample, one research group; the paper is
  a calibrated model rather than a measured effect, so "replication" would mean re-deriving the
  equilibrium. Rate the *mechanism* Tier A on venue and citation count and the *specific
  decile-level predictions* as unreplicated.

## Implementability here

**This is a decomposition and a prior-setting source, NOT a signal source, and the reason is one
sentence: the model's volatility and skewness inputs are measured from the NEXT year's realised
returns.** Both variants the authors considered are forward-looking, by design and defended as
such. A candidate using them would fail `causality_check` outright; a candidate replacing them
with trailing estimates is **not this paper's model** and the authors explicitly judged the
backward-looking route inferior. Against the [2026-09-17] acceptance criterion this source fails
(ii) and (iv) as a signal — the inputs are not computable from information at the rebalance date —
even though it passes (i), (iii) and (v). It is admissible, and filed, as a **construction and
interpretation** source, which is where the `#507` audit says the remaining room is.

A second, independent bar it fails as a candidate: the equilibrium solve needs numerical
integration at **minutes per asset**. The protocol calls `generate_weights` about seven times per
trial with a ~60s budget per call on a panel of ~1,000 eligible names. Even with the per-decile
collapsing the paper uses, this is three to four orders of magnitude over budget. A session
tempted by "implement the prospect-theory model" should stop here.

**What the source is worth to this lab, which is more than the above makes it sound.**

1. **It says that five of the lab's separately-refused objects are ONE bet.** `IVOL`, `MAX`,
   `expected idiosyncratic skewness`, `capital gain overhang` and `momentum` are four of the 14 the
   model explains **by the same three characteristics acting in the same direction**. The lab has
   refused or closed IVOL/low-vol (five reproductions), MAX (2026-09-01, the `MAX`/`MIN` sign test),
   idiosyncratic skewness (deleted as filed, [2026-12-05]) and the CGO family (2026-09-19) — as
   **separate** items, in separate sessions. This source supplies the theory under which those are
   one mechanism with one cause. That is a **cheaper explanation of the lab's own refusal cluster
   than four independent nulls**, and it is a prediction: their active returns should correlate.
   The leaderboard's `distinct_mechanisms` grouping is the place that would show it.
2. **It is therefore a correlation warning on the `TK` candidate.** If a low-`TK` book is
   promoted to a trial, this source predicts it will load on the same three characteristics as the
   lab's existing refused legs, so a decorrelation claim for it should be measured, not argued.
3. **It contradicts its own companion on reversal, and the contradiction is informative.** `TK`
   (backward-looking) ranks high past returns as attractive and so buys **long-term losers**,
   aligning with long-term reversal. This model (forward-looking) gets **both** long-term and
   short-term reversal's sign **wrong**. Same authors, same theory, opposite representations,
   opposite predictions on the one characteristic `learnings.md` says dominates this panel. The
   honest reading: **prospect theory does not supply a sign for a reversal-adjacent book**, and any
   candidate citing "prospect theory" as motivation must say which representation it assumes and
   accept that the other one disagrees.
4. **The preference/belief taxonomy is a usable free screen.** The anomalies the model fails on are
   the ones whose return concentrates around earnings announcements. This repo has **no**
   fundamentals and no announcement dates, so it cannot trade the belief-based side at all. Read
   positively: the part of the anomaly space this panel *can* reach is the part this model claims to
   explain, so a preference-based mechanism is the right thing for this lab to look for. Read
   negatively: it also means the lab's inability to find anything in the belief-based half is
   structural and not a search failure.
5. **The sign structure is reusable even though the pipeline is not.** Three characteristics, known
   signs, no fitted parameters: higher trailing volatility → higher expected return; higher trailing
   skewness → lower; higher gain overhang → higher. A **causal** composite of trailing analogues
   with those three signs is implementable from daily closes plus volume (the Grinblatt–Han
   reference price needs turnover, which `aux["volume"]` supplies) and would be a
   **theory-pinned composite with no free parameters** — attractive under a deflated-skill bar.
   **But it must be proposed as an analogy and labelled as one**: it is not this paper's model, the
   authors rejected the backward-looking inputs, and the model's whole point is that the net sign
   depends on magnitudes the trailing analogues would not reproduce. Note also that the two
   constituent signs the lab has already measured — volatility and skewness — came out
   **refuted** on this panel, so the composite's prior is poor; its only novelty is the weighting,
   and the weighting is exactly what cannot be carried over.

## Related

- `notes/2026-12-06-prospect-theory-value-of-the-past-return-distribution.md` — the
  backward-looking companion, two shared authors, the implementable half of the pair. Read
  together; they disagree on reversal.
- `notes/2026-09-01-max-lottery-extreme-positive-returns.md`,
  `notes/2026-09-19-capital-gains-overhang-reference-price.md`,
  `notes/2026-09-19-dynamic-reference-point-composite-cgo.md`,
  `notes/2026-09-22-arbitrage-asymmetry-ivol-sign-flip.md`,
  `notes/2026-08-18-low-risk-investing-industry-neutral.md` — four of the objects this model
  claims are one mechanism. All filed; all refused or closed by the lab's own measurement.
- `notes/2026-09-20-salience-theory-choice-under-risk.md` — the rival distortion (context rather
  than rank), and the note that first flagged this folder's incomplete coverage of prospect
  theory's primitives.
- `notes/2026-08-17-mclean-pontiff-publication-decay.md` and the replication cluster — the source
  of 11 of the 23 anomalies, and the standing discount on all of them.
- `experiments/learnings.md`, 2026-09-01 — the `MAX`/`MIN` identifying test that refutes the
  tail-overweighting limb on this panel, and the reversal-in-costume screen.
