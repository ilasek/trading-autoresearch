---
title: "The expected NUMBER of markets in the tail given that one is — a non-parametric multi-market linkage measure built from the stable tail dependence function, the Peng pretest that decides whether tail dependence exists at all before anything is quantified, the Gaussian benchmark that predicts essentially ZERO joint crashes at high correlation, and the explicit statement that the horizon was lengthened to escape the session problem"
authors: Hartmann, Straetmans, de Vries
year: 2004
venue: "Review of Economics and Statistics 86(1), 313–326 — Tier 1 (peer-reviewed). Full text read from the ECB Working Paper Series version, No. 71 (July 2001), which carries the same title and authors."
url: https://doi.org/10.1162/003465304323023831
citations: 489 (Crossref `is-referenced-by-count`, DOI:10.1162/003465304323023831, checked 2026-12-01); 755 (Semantic Scholar DOI endpoint, same DOI, checked 2026-12-01). The two indexes disagree by a wide margin here, as they have before in this folder; both are recorded rather than one being preferred. OpenAlex not consulted (budget reserved).
sample_period: "Friday-to-Friday non-overlapping WEEKLY log returns, 623 observations, ending 1999-11-18. The working-paper text gives the start as '27 February' with the YEAR missing in both the shifted source and the decoded text — not an extraction failure I can repair, so it is recorded as missing. 623 weeks is ~12 years, so the sample begins in the late 1980s. Either way it ends in 1999 and cannot touch 2018–2023."
markets: "G-5 — France, Germany, United Kingdom, United States, Japan. Two asset classes per country: FT/S&P world *price* indices for equities (local market closing prices, 'usually between 4pm and 5pm' local time) and 10-year all-traded government bond price indices (struck 04:30–05:00 GMT for every market). Returns in LOCAL currency, no dividend or coupon adjustment."
tier: "A. Tier-1 journal; a method paper with an explicit asymptotic theory, a stated pretest, bootstrap standard errors (600 replications) and two hypothesis tests; multi-market and multi-asset-class; ~12 years of weekly data. Two qualifications, neither fatal: the sample is a single 12-year window of five countries (no sub-period stability analysis), and no transaction costs appear anywhere — the paper is a measurement paper and not about a trading rule, so by the [2026-11-29] asymmetry rule the absent cost model is not a gap."
validation_overlap: false
published_post_2018: false
read: "Full text of ECB Working Paper No. 71, `ecb.europa.eu/pub/pdf/scpwps/ecbwp071.pdf`, HTTP 200 first request (563 KB). `pdftotext -layout` produced 95 KB of text with only 10 instances of ` the ` — a NEW extraction failure mode for this folder, described under Access below, and fully reversible. After decoding, 411 instances of ` the `. Read in place: the abstract, the introduction, section 3 (theory), section 4 (estimation), section 5 (hypothesis testing), section 6.1 and 6.2 (results, including Table 3 in full), section 7 (conclusions), and Annex 1 (data description). Greek letters and some sub/superscripts are dropped or substituted by the font encoding, so every formula below was reconstructed from the surrounding prose, which states each result in words; symbols that could not be resolved with certainty are named rather than written."
anti_lookahead_note: "The paper's univariate results are stated as crash frequencies ('once or twice per human lifetime') and its bivariate results as conditional ratios ('roughly one out of five'). Those are STRUCTURAL ratios characterising a dependence structure, not strategy performance, and the dated sample behind them is not recorded; no date, no episode and no named event from the sample appears below. The '20% weekly loss' and '8% weekly loss' figures are recorded only because they are the paper's chosen THRESHOLD PARAMETERS — inputs to the estimator, not outcomes. Sample ends 1999. Nothing in this note is post-2023."
access_note: "TWO new facts. (1) `ecb.europa.eu/pub/pdf/scpwps/ecbwp<nnn>.pdf` is a clean, unauthenticated, first-request channel for the ECB Working Paper Series, and the ECB series carries working-paper versions of articles that later appear in closed journals — nominate it as a standing channel. (2) Its older LaTeX deposits extract under a **uniform ASCII −3 (Caesar) shift**: `zhhno|` is `weekly`, `J08` is `G-5`, `53(` is `20%`, `1` is `.`, `0` is `-`. The shift applies to every printable character in the BODY (letters, digits and punctuation alike) while running headers are unshifted, so the fix is `chr(ord(c)-3)` for `36 <= ord(c) <= 126` and the headers become garbage instead. This is a TWELFTH 'looks like an answer' mode and the most deceptive yet in one respect: `file` says PDF, the size is right, the page count is right, and `pdftotext` exits zero with 95 KB of plausible-looking word-shaped text. The only cheap detector is the one this folder already uses — count ` the ` in the output. Ten hits in 95 KB is the alarm."
---

## Access

The retrieval lesson of the night, and it generalises beyond this paper.

- **`ecb.europa.eu/pub/pdf/scpwps/ecbwp071.pdf` — HTTP 200, genuine 563 KB PDF, first request.**
  No challenge, no shell, no redirect. **Nominate `ecb.europa.eu/pub/pdf/scpwps/ecbwp<nnn>.pdf` as
  a standing channel** on the same footing as NBER. The ECB Working Paper Series is numbered
  sequentially from 1 and the number is findable from a RePEc or EconPapers listing.
- **The text came back Caesar-shifted by −3 and this folder had no entry for that.** The body
  decodes with a three-line transform; the symptom is that ` the ` almost never appears while the
  text otherwise looks like prose. `research/README.md` already records a `/xHH`-escape mode for
  Type-3 fonts; this is a different one and it is worth adding to that list, because the standard
  `grep -c ' the '` sanity check **does** catch it while `file`, the byte count and the page count
  all pass.
- **Two dead channels recorded for the record**, both tried tonight while chasing the other named
  primary: `repec.cepr.org/repec/cpr/ceprdp/Dp<n>.pdf` → **HTTP 403, 4,544-byte HTML body** (CEPR
  discussion papers are closed to an automated client, for two different DP numbers); and
  `hec.fr/var/fre/storage/original/application/<hash>.pdf` → **HTTP 200 with the 248 KB HEC Paris
  French homepage**, an eleventh 'looks like an answer' mode, reached both directly and through the
  `ebslgwp.hhs.se/scripts/redir.pl` wrapper that RePEc prints.
- **`api.archives-ouvertes.fr/search/?q=title_t:"<title>"&fl=halId_s,submitType_s` is a cheap
  one-request test of whether HAL holds a FILE or only a record.** `submitType_s: "notice"` means
  record-only and there is no point fetching the landing page. This is the Pure/DSpace lesson of
  2026-10-04 reduced to a single API call, and it saved two requests tonight.

## Mechanism

The paper's object is not a correlation and not a premium. It is a **count**, like Bae–Karolyi–Stulz's,
but derived from extreme-value theory rather than imposed as a 5% quantile rule, and its economic
reading is *breadth*: given that at least one market is in crisis, how many markets are in crisis?

Write the linkage indicator as

    E[ S | S >= 1 ]

where `S` is the number of markets with an extreme return. By elementary conditional probability,
for two markets `X` and `Y` with thresholds `Q1`, `Q2` (and with losses studied as negated returns,
so that everything lives in the first quadrant):

    E[ S | S >= 1 ]  =  ( P{X > Q1} + P{Y > Q2} ) / P{X > Q1 or Y > Q2}

and equivalently `E[S | S>=1] = 1 + P{S = 2 | S >= 1}`, i.e. one plus the conditional probability
that *both* crash given that at least one does. The measure is bounded in `[1, 2]` for two markets:
`1` means no extreme comovement at all, `2` means they co-crash with certainty.

The mechanism claim is that this quantity **cannot be recovered from a correlation**, and the
reason is the same theorem the folder already holds from Embrechts–McNeil–Straumann. Taking the
threshold to the tail, the joint excess probability factors through a limit object — the **stable
tail dependence function** `l(x, y)` (Huang 1992; de Haan–de Ronde 1998) — whose curvature
"completely determines the dependency structure between X and Y in the tail area". It is linearly
homogeneous and bounded:

    max(x, y)  <=  l(x, y)  <=  x + y

The **lower** bound is attained under complete tail dependence; the **upper** bound `l(x,y) = x + y`
is attained under tail independence. And the decisive fact:

> the bivariate normal distribution with correlation `ρ < 1` has `l(x, y) = x + y`, **even if `ρ` is
> not zero**.

So a Gaussian dependence structure predicts `E[S | S>=1] = 1` — *no* co-crashes — at any
correlation short of one. The whole measurement therefore has a sharp null that is **not** "zero
correlation" but "any correlation, Gaussian copula", and a positive reading of the measure is
evidence about the *copula*, not about the correlation level.

With matched marginal excess probabilities `p1 = p2 = p`, the measure collapses to a function of the
dependence function alone:

    E[ S | S >= 1 ]  ~  2p / l(p, p)  =  2 / l(1, 1)

which is the form to use in practice, because it removes the marginals entirely.

## Construction recipe

A two-step semi-parametric estimator. Everything runs on closes; the only choices are two
threshold-count nuisance parameters and the quantile at which the measure is reported.

**Step 0 — returns.** Weekly (Friday-to-Friday) non-overlapping log differences of daily closing
price indices, in local currency. The weekly horizon is a deliberate design choice and the paper
says so in footnote 14, quoted in full because it is the answer to the [2026-11-30] aim's hard
clause:

> "Weekly data have the advantage that one significantly reduces the typical **time zone problems**
> encountered with international data at the daily frequency. Moreover, they capture more sustained
> crash phenomena than one would usually pick up with daily returns."

**Step 1 — marginal tail probabilities, by a power law rather than by the empirical CDF.** Assume
regular variation at infinity, i.e. the tail obeys a power law with **tail index** `α`, so that only
moments below `α` are finite (the Student-*t* is the canonical case). Estimate `α` by the **Hill
(1975) estimator** on the `m` highest order statistics:

    1/α̂  =  (1/m) Σ_{i=1..m-1}  log( X_{n-i+1,n} / X_{n-m,n} )

Then estimate the excess probability at a quantile `Q` beyond the sample range with the de Haan et
al. (1994) semi-parametric estimator

    p̂(Q)  =  (m/n) · ( X_{n-m,n} / Q )^{α̂}

whose point is precisely that **it extrapolates past the largest observation** by riding the fitted
Pareto tail. That is what lets the paper report a linkage measure conditioned on a 20% weekly equity
loss and an 8% weekly bond loss — thresholds no single observation in the sample need reach.

**Step 2 — the joint excess probability, non-parametrically.** Rather than impose a functional form
for `l` (as the logistic-dependence EVT approach does), estimate it by counting:

    l̂(p̂1, p̂2)  ≈  (n/k) · (1/n) Σ_{t=1..n}  1{ X_t > X_{n-[k p̂1], n}  or  Y_t > Y_{n-[k p̂2], n} }

i.e. the empirical frequency with which *either* series exceeds its own order statistic at the
matched probability level, scaled by the second nuisance parameter `k`. Linear homogeneity is then
used to rescale to the reporting level. Substituting `l̂` into the expression for
`E[S | S >= 1]` gives the estimate.

Both nuisance parameters (`m` for the Hill step, `k` for the dependence step) are of the usual
`o(n)`, `→ ∞` kind, and the paper notes there is an intermediate threshold range in which squared
bias and variance vanish at the same rate while outside it one dominates — i.e. **the choice is a
bias–variance trade-off with no free lunch**, resolved in practice by eyeballing the standard
stability plots.

**Step 3 — test BEFORE quantifying, and this is the step to copy.** Two tests:

- **Peng's (1999) pretest for asymptotic dependence**, run *first*. It estimates a tail-dependence
  coefficient `η` from the second-order expansion of the joint excess probability. Under asymptotic
  *independence* `l(x,y) = x + y` and the leading term vanishes, forcing `η < 1`; under asymptotic
  *dependence* `η = 1` and it does not. **Quantify the linkage measure only for pairs whose
  asymptotic dependence is not rejected.** This is the discipline a "compute the statistic and look
  at it" approach lacks: the statistic is reported for 1 by construction under independence, so
  reading a number off it without the pretest cannot distinguish "weak dependence" from "no
  dependence".
- A **t-test for equality of two tail indices**, with the asymptotic standard error from a
  **bootstrap of the variance and covariance terms, 600 replications**. Used to ask whether
  co-crashes and flight-to-quality are equally likely.

## Robustness evidence (qualitative only)

**The Gaussian benchmark fails by orders of magnitude, and this is the paper's cleanest result.**
For the most tightly linked country pair in the sample, applying a multivariate normal with the
*estimated* correlations gives a linkage measure of essentially exactly 1 at the paper's chosen
equity and bond loss thresholds — that is, **the Gaussian model predicts no joint crashes at all**,
despite "fairly high correlation coefficients". Only by weakening the threshold to half the equity
loss level does the Gaussian parametrisation produce any co-dependence at all. The authors' own
summary: "in spite of fairly high correlation coefficients the multivariate normal massively" (the
sentence continues past the page break) understates extreme linkage. This is the empirical, dated-free
counterpart of the theorem in
`2026-11-26-correlation-is-not-the-dependence-and-the-tail-where-it-vanishes.md`, and it is the
reason a correlation is the wrong summary for any question about joint tails.

**The pretest never rejects.** For every cross-border pair, within equities and within bonds, the
Peng test fails to reject asymptotic dependence at the paper's significance level. So the
dependence is real; what is in question is only its magnitude.

**Order of magnitude of the breadth, as a ratio.** Roughly one in five equity-market crashes is a
co-crash; for bond markets the figure is below one in ten; a cross-asset (stock-and-bond) co-crash is
rarer still. Flight-to-quality — one market's equities in the lower tail with another's bonds in the
upper tail — is about as common as a stock-bond co-crash, which the paper reads as a **limit** on
propagation rather than as evidence for it.

**National borders are NOT the axis along which extreme linkage varies, and that is a refutation
worth carrying.** "With the exception of the Continental European country pair GE-FR … no clear
geographical patterns of crisis linkages can be discerned", and in the conclusion: "national borders
do not seem to matter very much. Cross-border crisis linkages are not weaker than domestic
linkages." Within an integrated developed-market group, in this evidence, geography does not predict
tail comovement.

**What is not tested.** No sub-period split, no second sample, no alternative return frequency, no
cost model (not needed — see the tier justification), and no multiple-testing adjustment across the
ten country pairs × two asset classes × several measures the paper reports. For a measurement paper
reporting a dependence structure rather than selecting a winner, the last of those matters less than
it would for a discovery, but it is a real gap and the folder's own
`2026-09-01-multi-signal-overfitting-critical-t.md` applies.

## Implementability here

**The admissibility verdict, stated plainly, because it is the answer the aim asked for.** This
source meets criteria (i) — the measure conditions on the tail of *both* legs — (ii) — five national
markets — and (iv) — nothing but closes. On criterion (iii) it answers in the **negative direction**:
it does not test whether the asymmetry survives a non-synchronicity control; it **changes the return
horizon to weekly in order to avoid needing one**, and says so. Together with
`2026-12-01-dynamic-asymmetric-copula-threshold-correlations.md`, which makes the identical move for
the identical stated reason, this is the second of two independent confirmations that the
multi-market signed-comovement literature **escapes the session problem rather than correcting it**.
The one source that does not is `2026-12-01-coexceedance-counts-and-the-session-ordered-lag.md`, and
it escapes it by lagging per direction rather than by aggregating.

**What is worth taking, in descending order of value.**

1. **The pretest-before-quantify discipline, applied to a question the lab asks constantly.** The
   lab routinely computes a dependence summary (a correlation between two leads' active returns, a
   decorrelation screen, an effective-count proxy) and reads a magnitude off it. Peng's test is the
   reminder that **a dependence statistic has a null under which it is pinned at a constant**, and
   that reading its level without testing that null conflates "small" with "absent". The specific
   estimator needs a tail; the *discipline* does not.
2. **The Gaussian tail-independence benchmark as the null for any joint-tail claim.** If a future
   candidate's story is "these names fall together when it matters", the benchmark to beat is **not**
   zero correlation and **not** the lab's relabelling null. It is a Gaussian copula fitted at the
   *observed* correlation, which predicts asymptotically no joint tail events. This sharpens
   Bae–Karolyi–Stulz's lesson in the same direction: the Gaussian null is the weak one, so clearing
   it is nearly free, and a fat-tailed or *t*-copula null is the one that discriminates.
3. **The Hill tail index as a per-name, causal, closes-only characteristic that the folder has never
   filed as a cross-sectional score.** `α̂` from a trailing window is one rolling sort of the largest
   `m` losses per name — cheap, deterministic, and not in `strategies/lib/features.py`. Whether it
   carries anything cross-sectionally here is unmeasured and **must not be assumed**; it is a new
   entry for the owed-measurement set, screened the way the 2026-10-09/10 lesson demands — the
   slice's excess in **bps**, its **beta**, and its **turnover** together, never a rank IC alone.

**Why a trial should not be written on this tonight, and the honest reading of why.** The paper's
unit of observation is a **market**, not a stock, and its measure is a property of a *pair*. Turning
it into a long-only, fully-invested book on ~1,400 names requires inventing the cross-sectional step
the paper does not have, and the obvious inventions are the ones the lab has already priced:
selecting names with low tail dependence to the market is a **de-risking construction**, and
de-risking is refuted on this panel for a stated reason (2026-10-09/10: Sharpe is flat in beta here,
the low-volatility anomaly is absent, and the return fell in proportion to the risk). A tail-dependence
tilt is a beta bet in costume until a measurement says otherwise, and the screen that catches that is
the bps/beta/turnover triple, not an IC.

**Two further constraints specific to this estimator on this panel.** Tail-index and
tail-dependence estimators need the `m` and `k` largest order statistics; on a monthly rebalance
grid with a trailing window of a few years of daily data, `m` is small, and the folder's own
2026-10-09/10 band rider applies in a second form — **a statistic built from a handful of
observations per name has error bars the gate will not survive**, so run the minimum-detectable-skill
arithmetic (`#473`'s cluster) first. And the paper's returns are **local currency** while this panel
is USD-converted, which per `2026-09-10-country-demeaned-versus-country-mean-characteristics.md` adds
an exchange-rate term to every foreign name's tail; a USD-converted tail index is not the paper's
object.

## Related

- `2026-11-26-correlation-is-not-the-dependence-and-the-tail-where-it-vanishes.md` — the theorem.
  This note is its empirical confirmation at estimated correlations on real index data, and the pair
  should always be read together: EMS says a Gaussian copula has zero tail dependence at any
  `ρ < 1`; this paper shows what that implies quantitatively when you plug in real correlations.
- `2026-12-01-coexceedance-counts-and-the-session-ordered-lag.md` — the same question with a
  threshold-count statistic instead of an EVT one, at the daily frequency, with the session handled
  by direction-specific lags. **Its Monte Carlo lesson and this paper's Gaussian benchmark are the
  same lesson from opposite ends**: the Gaussian null is far too weak, the fat-tailed null is the
  binding one.
- `2026-12-01-dynamic-asymmetric-copula-threshold-correlations.md` — the third of tonight's cluster,
  and the second independent "we used weekly returns to avoid non-synchronicity" statement.
- `2026-11-30-exceedance-correlation-and-the-conditioning-bias.md` — Ang–Chen's statistic is the
  *correlation* conditioned on both legs; this paper's position is that such a statistic is the wrong
  object in the tail, where the correct one is the dependence function. Note the tension explicitly
  rather than treating them as interchangeable.
- `2026-11-30-synchronizing-daily-closes-across-time-zones.md` and
  `2026-11-30-stale-closes-and-the-one-beta-fair-value-correction.md` — what this paper declined to
  do. Its footnote 14 is the clearest statement in the folder of *why* a literature avoids the
  correction, and it is also why `#547`'s horizon-invariance test is the right first move: at weekly
  and above, the contamination this paper was avoiding has already decayed.
- `2026-08-23-statistics-of-sharpe-ratios.md` and `2026-10-23-coherent-measures-of-risk-axioms.md` —
  the bootstrap-standard-error and tail-risk-measure machinery this paper uses, already filed.
- `experiments/learnings.md`, Protocol v3, 2026-10-09/10 — the de-risking refutation and the
  bps/beta/turnover screen, both of which bind on any candidate this note could motivate.
