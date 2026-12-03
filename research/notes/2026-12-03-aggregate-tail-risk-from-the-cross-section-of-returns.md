---
title: "The AGGREGATE TAIL STATE estimated from the cross-section of daily returns and nothing else — one Hill exponent per month on the pooled panel, the time-varying threshold that makes it a volatility-ADJUSTED rather than volatility-driven measure, the commonality evidence that licenses treating it as one factor, the 120-month predictive loading that is the only cross-sectional half of it, and the exceedance-probability weighting that makes the pooled estimate a VOLATILITY-WEIGHTED average exponent"
authors: Kelly, Jiang
year: 2014
venue: "Review of Financial Studies 27(10), 2841–2871 — Tier 1 (RFS is named in the rubric's top list). Full text read from NBER Working Paper 19375 (August 2013), the pre-publication version by the same two authors under the same title, which carries the Internet Appendix."
url: https://doi.org/10.1093/rfs/hhu039
citations: "782 (Semantic Scholar, DOI:10.1093/rfs/hhu039, checked 2026-12-03). Crossref `is-referenced-by-count` returns 781 for the same DOI the same day — the two indexes agree to within one, which is unusual in this folder's experience and worth recording as such."
sample_period: "Daily CRSP returns, January 1963 – December 2010. The cross-sectional loading analysis consumes the first 120 months, so its portfolio formation dates begin ten years into that window. An option-based validation subsample runs 1996–2010 and a quarterly sales-growth comparison needs Compustat; neither is reachable here."
markets: "ONE national market — NYSE / AMEX / NASDAQ, CRSP share codes 10 and 11. Firm-level cross-section pooled into a single national tail series. FAILS the [2026-12-02] aim's criterion (iv) on its own; admitted as the named parent object, with criterion (iv) carried by the companion note's 48-country replication."
tier: "A. Tier-1 peer-reviewed journal; a near-fifty-year daily sample; the estimator is derived from an explicit tail model with the Pickands–Balkema–de Haan limit theorem cited as its licence rather than asserted; the paper proves what its estimator is in expectation under both homogeneous and heterogeneous exceedance probabilities; the commonality premise is tested on two independent partitions of the panel; the estimator's behaviour under dependence, volatility heterogeneity and tail-exponent heterogeneity is established by Monte Carlo in a published appendix with the bias corner identified explicitly; and the cross-sectional result is tested in independent two-way sorts against three competing characteristics. Qualifications, all material here: single market; the measure's external validation runs through index options, which this lab does not have; the paper's headline is a MARKET-TIMING result and the cross-sectional half is one section of it; transaction costs are modelled nowhere (it is an asset-pricing test, not a backtest); the 120-month loading window and the q = 5 threshold are each a single choice rather than a swept parameter; and the paper predates the replication literature the rubric asks about and engages none of it."
validation_overlap: false
published_post_2018: false
read: "`www.nber.org/papers/w19375.pdf`, HTTP 200 on the first request (581 KB). `pdftotext -layout` → 157.5 KB of text, 712 instances of ` the `, no Caesar shift, no math dropout; ligatures and some inline math render imperfectly but every formula below was read in prose as well as in symbols. **Title-checked before parsing**, per the 2026-12-02 method lesson: the first 700 characters of the extract read `NBER WORKING PAPER SERIES / TAIL RISK AND ASSET PRICES / Bryan Kelly / Hao Jiang / Working Paper 19375`. Read in place: the abstract; section 2.1 (the dynamic power-law specification and the Hill estimator) in full, including both expectation results and all footnotes; section 2.2 (other empirical considerations — the threshold definition and the factor-removal option); section 2.3 (hypotheses); section 3.1 (estimation, the data filters, persistence, and the commonality tests on industry and size partitions); section 3.2 (market predictability — read to establish what is in scope and then deliberately not recorded); section 3.3 (the cross-section of expected returns) in full; section 3.4 (crash insurance, options — not implementable); and Internet Appendix A and A.1 (heterogeneity, the exceedance-probability-weighted expectation, and the Monte Carlo) in full."
anti_lookahead_note: "The paper's abstract and sections 3.2–3.3 are full of dated performance figures — predictive coefficients per standard deviation, quintile spread returns, three- and four-factor alphas, in- and out-of-sample R², and a narrative walk through the tail series decade by decade naming specific market episodes. **NONE of it is recorded here.** No return level, spread, alpha, R² or t-statistic from a return regression appears in this note, and no month, year, crash, boom or crisis is named. What is recorded instead: the estimator and its two expectation results; the threshold rule; the data filters; the SIGN and the claimed monotonicity of the cross-sectional relation; the significance pattern of the two-way sorts, stated as 'survives' without magnitudes; the estimator's AR(1) persistence coefficient and the two partition-correlation RANGES, which are properties of the measurement rather than of a strategy's returns and are what decide whether the object is estimable on this panel at all; and the Monte Carlo's bias corner in units of observation counts. The sample ends 2010, six years before this lab's 2018–2023 validation window, so `validation_overlap` is false and nothing here can encode what happened in it. Nothing in this note is post-2023."
access_note: "`www.nber.org/papers/w<number>.pdf` worked on the first request with no headers, as this folder has repeatedly recorded. Nothing new to add to the channel list. One negative result from the same session, recorded in the companion notes' access sections: the multi-market REFUTATION of this paper's cross-sectional claim (Long, Zhu, Chen, Jiang, *Pacific-Basin Finance Journal* 56, 2019, DOI 10.1016/j.pacfin.2019.06.001, 29 Crossref citations) is **closed with no deposit anywhere** — OpenAlex reports `oa_status: closed` and `any_repository_has_fulltext: false`, and its only non-publisher location is a RePEc stub pointing at ScienceDirect. Its abstract is admissible metadata and is reported as such in `Robustness evidence`; its content is NOT in this folder and must not be cited as if it were."
---

## Why this source was admitted

Because it **is** the [2026-12-02] primary aim. That entry named, as the one object left
standing after the tail-dependence vein closed, "the aggregate / common tail-risk STATE
estimated from the cross-section of daily returns — a Hill-type power-law exponent fitted
each month to the pooled cross-section of all names' daily returns, with firm-level loadings
on it priced in the cross-section (the Kelly–Jiang object)". This is that paper, read in
full.

Against the aim's four admission criteria: **(i) estimated from returns alone — yes**, and
emphatically so; the entire selling point of the measure is that it needs no option, no
variance swap and no fundamental input, which is why the companion note's authors reach for
it when they want 48 countries. **(ii) prices cross-sectional loadings as a characteristic —
yes, in section 3.3**, which is a monthly quintile sort on an estimated loading; the paper's
*headline*, however, is a market-timing result, and that half is out of scope here and is
not recorded. **(iii) engages the replication record — no**, and this is the source's one
clean failure against the aim: it predates Hou–Xue–Zhang and Jensen–Kelly–Pedersen and cites
neither, and there is no McLean–Pontiff decay discussion. The criterion is met at the
*cluster* level instead, by the companion note's out-of-sample international test and by the
refutation whose abstract is reported below. **(iv) more than one national market — no**, one
market; carried by the companion note's 48.

The pre-download detector was run over all 345 prior notes, per standing practice:
`Hill estimator` returned 1 hit (a passing mention in the 2026-12-02 firm-level note's own
detector log), `Kelly & Jiang` 0, `Kelly and Jiang` 1, `tail exponent` 0, `Gabaix` 0,
`systematic tail` 2 (both the already-opened tail-beta notes), `power law` 2 (one a
multiple-testing note, one the Gaussian tail-independence note). The three 2026-12-02 notes
*distinguish themselves from* this object in their own text — one reports what a
tail-dependence score shares with "the Kelly–Jiang tail-risk beta" — and none files it. The
object is genuinely unfiled.

## Mechanism

**What the object is.** A single scalar per month, `λ_t`, the common component of the left
tail of the return distribution shared by every name in the panel. The economic story is a
rare-disaster / tail-aversion one: the stochastic discount factor is increasing in tail risk,
so when `λ_t` rises, assets whose prices fall most on that news are discounted more steeply
and must carry higher expected returns afterwards. Two things have to be true for that to
produce a cross-sectional premium, and the paper states both as the hypotheses it tests:
`λ_t` must be **persistent** (so today's reading says something about tomorrow's tail), and
firm-level tails must **co-move** (so that a single common factor is the right object rather
than ~1,000 separate idiosyncratic tails).

**The tail model.** For returns below a threshold, the conditional distribution is taken to
be exactly power-law:

    P(r_{i,t+1} < R | r_{i,t+1} < u_t ; F_t) = (R / u_t)^{-a_i/λ_t},        R < u_t < 0

The exponent splits into a **name-specific level** `a_i` and a **common time-varying
component** `λ_t`. Falling `a_i/λ_t` means a fatter tail, so **higher `λ_t` is more tail
risk**. The licence for treating a power law as exact rather than asymptotic is the
Pickands–Balkema–de Haan limit theorem: for a wide class of heavy-tailed distributions the
conditional exceedance distribution converges to a generalised power law as the threshold
approaches the support boundary, and the extreme-value literature's standard practice is to
operationalise that limit as an equality.

**Why a cross-section and not a time series.** A tail is, by definition, estimated from the
few most extreme observations, so a time-series tail index needs decades to say anything
about *this* month. Pooling the cross-section buys hundreds or thousands of informative
observations per month instead, which is what makes a *monthly* tail state estimable at all.
The price of that trade is the whole of this note's `Implementability here` section: the
estimate inherits whatever heterogeneity the cross-section carries.

**Why the measure does not simply track volatility.** The threshold `u_t` is not fixed in
return units; it is a fixed **quantile** of the cross-sectional return distribution,
re-estimated every month. When volatility rises the cross-section fans out, the threshold
moves out with it, and the same fraction of observations is used. So the estimator responds
to a change in the *shape* of the tail and not to a change in its *scale*. The paper is
explicit that a fixed percentile is used "for exactly this reason". A direct corollary worth
carrying, because the companion note makes the same point independently: a given value of
`λ_t` corresponds to wildly different absolute loss thresholds at different times, so
`λ_t` is **not** a de-risking signal and a high reading does not mean large losses are
imminent in level terms.

## Construction recipe

**Step 1 — the threshold, per month.** Pool every name's daily returns within calendar month
`t` into one sample. Set

    û_t(q) = inf { R_(i),t : (q/100) ≤ (i)/n }

the `q`-th percentile of that pooled sample, where `(i)` indexes the order statistics. The
paper uses **q = 5** and nothing else. Arithmetic returns are used; the paper reports log
returns give nearly identical results, and notes that at the daily frequency
`ln(1+x) ≈ x` is accurate even for extreme observations.

**Step 2 — the estimator, per month.** Over the `K_t` pooled daily returns that fall below
`û_t`:

    λ̂_t = (1 / K_t) · Σ_{k=1..K_t} ln( R_{k,t} / û_t )

This is Hill's (1975) estimator written for the pooled cross-section. Non-exceedances are
discarded on purpose: they are not in the tail domain and need not obey a power law. The
quantity being averaged is the **log exceedance ratio**, which for a power-law tail is
exponentially distributed with scale `a_i/λ_t`.

**What the estimator is in expectation — the two results that matter.** Under equal ex-ante
exceedance probabilities,

    E_{t-1}[ λ̂_t | λ_t ] = λ_t / ā ,     with  1/ā ≡ (1/n) Σ_i (1/a_i)

i.e. the **harmonic** cross-sectional average of the name-level exponents times the common
component. The bias term is a constant, so `λ̂_t` is *perfectly correlated with* `λ_t` in
expectation — which is all a predictive regression or a loading estimate needs. Under
**heterogeneous** exceedance probabilities `p_i` (which is the realistic case, because a
higher-volatility name is more likely to breach a common threshold), the result becomes

    E_{t-1}[ λ̂_t | λ_t ] = λ_t · Σ_i ( ω_i / a_i ) ,     ω_i = p_i / Σ_j p_j

an **exceedance-probability-weighted** — effectively volatility-weighted — average exponent.
The paper says this plainly and says the consistency argument goes through unchanged. It is
nonetheless the single most consequential sentence in the paper for this lab, for the reason
given in `Implementability here`.

**Step 3 — optional de-factoring.** Dependence from a common factor structure can be removed
first: regress returns on the Fama–French three factors and estimate the tail from the
residuals. The paper implements this as a robustness variant, not as the baseline.

**Step 3′ — what NOT to do, stated by the authors.** Do **not** volatility-standardise
returns before estimating. Their argument is a measurement one and is worth carrying as a
general rule: dividing by an estimated volatility is extremely sensitive to error in the
divisor; too low an estimate inflates ordinary returns into apparent tail observations, and
because a genuine tail event mechanically inflates that name's measured volatility, scaling
*over*-shrinks precisely the observations that carry the tail information. Their conclusion
is that "avoiding preliminary data transformations may prove a less costly choice than
attempting to volatility standardize returns". The time-varying threshold is already doing
the volatility adjustment, at the panel level, for free.

**Step 4 — the cross-sectional loading.** Each month, for each name, estimate

    E_t[ r_{i,t+1} ] = μ_i + β_i · λ_t

by OLS on **monthly** data over the **most recent 120 months**, requiring **at least 36 of
those 120 months non-missing**. Note what is being regressed: next month's return on the
*current* tail state — a **predictive** loading, not a contemporaneous covariance. A high
`β_i` is a name whose price is most depressed by a rise in tail risk and which therefore
carries high expected returns going forward; a low or negative `β_i` is a tail hedge, priced
up and earning less.

**Step 5 — the book.** Sort into **quintiles** on `β̂_i`, reconstituting **monthly**. The
paper tracks twelve-month post-formation returns (and separately one-month) on both
value- and equal-weighted quintiles. Estimation and performance windows do not overlap by
construction, because the loading uses only data through formation.

**Direction.** Highest-loading quintile earns more than lowest, both raw and after the three-
and four-factor models, in both weighting schemes, with the paper reporting a *stable
monotonic* pattern across the five quintiles.

## Robustness evidence (qualitative only)

**The commonality premise is tested, on two independent partitions.** Split the panel into
five Fama–French industry groups and estimate a separate cross-sectional tail series inside
each: the pairwise time-series correlations among industry tail series run from about **0.57
to 0.87**. Repeat with equally-spaced size quintiles: **0.38 to 0.86**. All of them are
significant at better than 0.001. Tails estimated from entirely disjoint subsets of the same
market move together — which is the empirical content of the single-common-factor
specification, and is also the reason a sub-panel estimate is informative at all.

**Persistence.** The monthly AR(1) coefficient of the tail series is **0.927**, estimated
from month-by-month, **non-overlapping** data. The paper argues this is if anything
*downward* biased, because estimation noise mean-reverts faster than the latent tail process.
Carried here as a measurement property: the state variable is slow, so loadings on it and
books sorted on those loadings should also be slow.

**The measure is validated against instruments this lab does not have.** The series is
significantly correlated with tail-risk measures extracted from S&P 500 index options, and
positively with the CBOE equity put/call ratio. That is real external validation of a
returns-only measure — and it is validation *this lab cannot reproduce*, so it is evidence
about the object rather than a check that can be re-run here.

**The cross-sectional result survives three competing explanations.** Independent two-way
sorts against **firm size**, **idiosyncratic volatility** (standard deviation of daily FF3
residuals in the prior month; the paper notes raw returns or other window lengths give the
same picture) and **downside beta** (Ang–Chen–Xing, estimated on negative-market months over
the prior 120 months). The high-minus-low tail-loading spread is reported as present inside
every quartile of each of the three, with the smallest-size quartile the one visible
exception on the value-weighted side. This is the only evidence in the paper that the loading
is not a repackaging of a second-moment characteristic, and it is the hinge on which any
candidate here turns.

**The estimator's behaviour under violated assumptions is simulated, and the bias corner is
named.** Three Monte Carlo experiments, all with the lowest 5% of the simulated cross-section
used for estimation:

- *Dependence*: Student-`t` factor plus Student-`t` idiosyncratic, under independence
  (`b = 0`), equi-dependence (`b = 1`, implying pairwise correlation 0.5) and heterogeneous
  loadings (`b_i ~ N(1,1)`, so some names are near-uncorrelated or negatively correlated).
  Mean estimates under dependence sit very close to the independent case. The paper's
  intuition is worth keeping: under equi-dependence the common term merely shifts the
  distribution horizontally, and finding the 5% threshold re-centres it, so estimation
  reverts to the independent problem; under heterogeneous loadings the data acquire a mixing
  character and the consistency theorems start to bite.
- *Volatility heterogeneity*: moderate (`b_i ~ U[0.5,1.5]`, up to a 3× volatility ratio) is
  near-harmless; severe (`b_i ~ U[0.1,1.9]`, up to 19×) still performs reasonably. Damage
  grows as tails get **thinner**, because when tails are fat the extremity of events
  dominates differences in scale.
- *Tail-exponent heterogeneity*: moderate is essentially unperturbed; severe shows the
  largest deterioration of the three, worst where tails are fattest, and all heterogeneity
  scenarios stay within one standard error of the homogeneous case.

**The sentence that governs implementability here** closes that appendix: "the scenarios that
produce bias are those that use far fewer observations (only 500) than what we obtain from
the CRSP cross section" — and the footnote says `n` is the *pre-truncation* count, so the
estimator was using roughly `0.05 × 500 ≈ 25` exceedances in the cases that broke. A tail
state estimated from a few dozen exceedances is in the paper's own bias corner; one estimated
from a thousand is not.

**Replication status, stated honestly and unfavourably.** The paper predates the replication
literature the rubric asks about. Three later data points, all already in or adjacent to this
folder:

1. The 2026-12-02 copula horse-race source reports the Kelly–Jiang tail-risk beta among the
   characteristics it double-sorts against, and finds its own lower-tail-dependence measure
   only **weakly** positively related to it — i.e. the KJ loading is a distinct object from
   the copula tail-dependence family, which cuts both ways.
2. The companion note filed tonight is an out-of-sample international test of the **state
   variable** and finds it behaves as claimed in a 48-country panel, including at the
   cross-sectional level across countries — but with a monotonicity failure recorded there.
3. **A multi-market refutation of the cross-sectional claim specifically exists and this
   folder could not obtain it.** Long, Zhu, Chen and Jiang (*Pacific-Basin Finance Journal*
   56, 2019, pp. 162–178, DOI 10.1016/j.pacfin.2019.06.001, 29 Crossref citations checked
   2026-12-03) build three tail-risk proxies for 39 markets over 1980–2015, one of them
   following Kelly and Jiang (2014); its abstract and subject terms name a "tail risk puzzle"
   and an idiosyncratic-volatility interpretation. **The article is closed with no deposit
   anywhere** (OpenAlex: `closed`, `any_repository_has_fulltext: false`; no author
   institutional copy; no working-paper version found). Secondary descriptions of its findings
   were encountered in search results and are **deliberately not recorded as findings here**,
   because this folder's rule is that every claim traces to a source that was read. What is
   recorded is that **the refutation exists, is cited 29 times, and is unread** — which is
   itself the right discount on the cross-sectional half of this note, and the strongest
   single argument for running the free screens below before spending a trial.

## Implementability here

**The state variable is fully computable on this panel, and cheaply.** It needs daily closes
and nothing else: no options, no variance swaps, no fundamentals, no market caps, no sector
labels. One pooled percentile and one mean of logs per month. On ~1,000 eligible names ×
~21 trading days that is ~21,000 observations per month, so at `q = 5` roughly **1,000
exceedances per monthly estimate** — two orders of magnitude above the ~25 that produced bias
in the paper's own simulations. By the standards of this lab's runtime budget it is free:
vectorised, O(observations), well under a second per split, with no per-name optimisation and
no refit loop. It is causal by construction (month `t`'s estimate uses month `t`'s data only)
and emits nothing, so the causality check is not at risk from this half.

**The first real problem is that the pooled estimate is volatility-weighted across blocs.**
The exceedance-probability weighting result above says the pooled `λ̂_t` is an average of
name-level exponents weighted by each name's probability of breaching a *common* threshold.
This panel is nine national indices in three blocs (US; five European; JP+HK), and in any
given month the most volatile bloc contributes disproportionately many of the exceedances.
So a single pooled `λ̂_t` on this panel is **not a region-neutral object** — it is closer to
"the tail of whichever bloc is currently moving most", and this lab's standing finding is
that region tilts are the dominant confound on exactly this panel. The alternative — a
per-bloc or per-index `λ̂_t`, which is what the companion note's authors do per country — runs
straight into the other horn: an index of 20–50 names over ~21 days gives ~420–1,050
pre-truncation observations and therefore **~21–53 exceedances per month**, which is precisely
the paper's bias corner. **This is a free measurement and it should be run before any
candidate exists** (filed as `#564`): compute the pooled series and three per-bloc series on
the train window, report the exceedance count per estimate, and report the correlations
among them. The paper's own industry/size partition correlations (0.38–0.87 on a much wider
market) are the benchmark the per-bloc series have to look like. If the bloc series are
essentially the same series, the pooled one is usable and the region objection dissolves; if
they are not, the object is a regional-volatility index wearing a tail-risk label.

**The second problem is the 120-month loading window, and here the lab already has the
measurement.** `learnings.md` [2026-10-26/27] is unambiguous: price-history depth is the
largest single confound on this panel, it uses no return information, and it measures the
data vendor rather than the market — a pure depth sort earns up to **+0.075** net train skill
at no turnover penalty, and it is confined to 2009–2017, i.e. to exactly when eight non-US
indices join an S&P-500-only panel with much shallower pre-2009 coverage. A loading estimated
over 120 monthly observations, even with the paper's lenient 36-of-120 rule, **is a
depth-correlated characteristic on this panel**, and the sort is the dangerous part: the same
entry records that a bare *qualification filter* is nearly free (**+0.002** at 60 months,
**−0.005** at 120) while a *sort* correlated with depth pays handsomely for nothing. The
operative consequence is not optional and is already the lab's standing rule: any book built
on this loading carries the **(calendar peer group × depth tercile) entry quota**, and its
skill is reported against that quota and against the region-matched null, never raw. This is
research `#559` applied verbatim to a new object, which is the general screen that entry
asked for.

**A shorter window is a deviation, not a fix.** The paper gives no guidance on window length
— 120 months with a 36-month minimum is one choice, not a swept parameter — so shortening to
60 months to halve the depth exposure is an unvalidated construction change that also widens
the loading's own standard error on a monthly regression with one regressor. If it is done,
it is a deviation to declare, and the honest comparison is both windows under the same quota.

**The third problem is the objective, and it is the strongest argument against the whole
family.** The mechanism is a *risk premium*: high-loading names earn more because they are
more exposed to a priced risk. This lab has measured that this panel's risk-return line passes
through the origin — `learnings.md` [2026-10-17/18], "the whole risk axis is worth nothing
under this protocol", with a 37% volatility cut and a 24-point drawdown cut buying −0.015 of
Sharpe — and that Sharpe is flat in beta [2026-10-09/10]. Those entries kill *de-risking*;
the symmetric reading kills *risk-seeking* too, because a tilt that raises return and
volatility in proportion moves the book along the same line and changes no Sharpe. **A
tail-loading tilt is therefore only interesting if the loading is not a beta or volatility
proxy**, and the only evidence that it is not comes from the paper's two-way sorts on a
different panel. So the pre-trial screen is the lab's standing triple — the top quintile's
excess in **bps**, its **beta**, and its **turnover** together, never a rank IC alone — plus
rank correlations of the loading against 252-day beta, Garman–Klass volatility and
price-history depth. If the loading is strongly correlated with beta on this panel, the
candidate is the low-volatility anomaly in costume with the sign flipped, and it should not be
written. Filed as `#565`.

**What is favourable.** Turnover, which is where this lab's binding constraint actually is
[2026-10-25/26]. The state variable has a monthly AR(1) near 0.93 and the loading is a
10-year regression coefficient, so the sort is extremely slow-moving; a monthly-reconstituted
quintile book on it should have low turnover before any band or retention operator is added,
and the paper's own twelve-month post-formation horizon suggests the signal does not need
monthly reconstitution at all. That combination — a slow, cheap, genuinely non-price-trend
characteristic — is rare in this folder.

**What is not implementable at all.** The option-based validation of the measure (no options
data); the sales-growth tail series (Compustat); the market-capitalisation weighting used in
the companion note's aggregation (no market caps on this panel); value-weighted quintile
returns for the same reason — only the equal-weighted side of the paper's result has a local
analogue, and the paper reports the equal-weighted spread as the smaller of the two.

**Long-only.** The result is a quintile *spread*. A long-only book gets the top quintile
against the equal-weight eligible pool, which is the folder's standing attainable-underweight
problem. The one favourable detail is that the paper reports the five-quintile pattern as
**stable and monotonic** in both average returns and alphas, so the top quintile is not
merely the end of a hockey stick — which is exactly where the companion note's country-level
version fails, and the contrast is the most useful thing the two notes say together.

## Related

- `2026-12-03-international-tail-risk-and-the-country-cross-section.md` — tonight's companion:
  the same estimator computed country by country across 48 markets, with a global aggregate,
  an out-of-sample test of the state variable's behaviour, and a country-level cross-sectional
  sort whose **monotonicity test fails in both directions**. It supplies criterion (iv) for
  this cluster and it is the source for the claim that the estimator still functions on
  cross-sections as thin as a few dozen names.
- `2026-12-03-estimating-a-tail-exponent-bias-and-the-standard-error.md` — tonight's third
  note: what it costs to estimate a tail exponent from `n` extreme observations, why the OLS
  log-log rank route needs a `−1/2` shift, and why the standard error is not the one the
  regression prints. It is the precision arithmetic behind the thin-bloc problem above.
- `2026-12-02-lower-tail-dependence-copula-construction-and-the-horse-race.md` — reports what
  a copula tail-dependence score shares with *this* paper's tail-risk beta (weakly positive),
  which is the only direct measurement of the two objects' overlap in this folder.
- `2026-12-02-tail-beta-evt-estimation-and-the-absent-premium.md` and
  `2026-11-29-downside-beta-around-the-world-and-the-us-exception.md` — the two refutations of
  a *pairwise* tail- or sign-conditioned second-moment premium. This object is not that one
  (it is a loading on an aggregate state, not a sensitivity to the market's own tail), but the
  two refutations are the right prior to bring to it.
- `experiments/learnings.md` [2026-10-26/27] (price-history depth), [2026-10-17/18] (the risk
  axis), [2026-10-09/10] (Sharpe flat in beta, and the bps/beta/turnover screen),
  [2026-10-25/26] (turnover is the binding constraint) — the four lab findings that between
  them decide whether anything here is worth a trial.
