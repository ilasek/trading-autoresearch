---
title: "Realized semibetas — an exact four-way decomposition of market beta by the SIGNS of the two returns, of which only the two negative-market components are priced, and only one of the four is the long leg"
authors: Bollerslev, Patton, Quaedvlieg
year: 2022 (volume dated 2022; available online June 2021)
venue: "Journal of Financial Economics 144(1), 227–246 — a rubric tier-1 name."
url: https://doi.org/10.1016/j.jfineco.2021.05.056
citations: 83 (Crossref `is-referenced-by-count`, checked 2026-11-29) / 55 (Semantic Scholar by DOI, same date). Both resolved on the first call.
sample_period: "Two samples. (1) The monthly-semibeta sample, which is the one this lab could reproduce: CRSP daily returns, January 1963 – December 2019, CRSP share codes 10 and 11, prices below five dollars dropped, 273,823 firm-month observations. (2) The intraday sample used for the portfolio evidence: TAQ 15-minute returns on S&P 500 constituents, 1993–2019."
markets: "US only. There is no international evidence in this paper; see `2026-11-29-downside-beta-around-the-world-and-the-us-exception.md` for what happens to the parent object outside the US."
tier: "A on venue, citation count, length of sample and methodology honesty — the authors model transaction costs explicitly in their own §5.3, restrict the portfolio evidence to S&P 500 constituents specifically to exclude micro-caps, and report that the daily-rebalanced version is destroyed by costs. Qualified in two places that matter here and are stated in `## Implementability here`: single market, and the portfolio-level evidence rests on intraday sampling this lab does not have."
validation_overlap: true
published_post_2018: true
read: "Full text of the published article from the second author's Duke flat directory, `public.econ.duke.edu/~ap172/BPQ_semibeta_2022_JFE.pdf`, HTTP 200 first request (1.74 MB; `pdftotext -layout` → 183.6 KB of text; 1,014 instances of ' the ', zero `( )`-dropout hits, no ASCII shift). Definitions (2)–(3), the Fama–MacBeth tables, §4 on sampling frequency, §5's portfolio construction and §5.3 on transaction costs were each read in place. The appendix PDF was not fetched."
anti_lookahead_note: "The paper reports risk-premium estimates, factor alphas and Sharpe ratios over dated windows (1963–2019 and 1993–2019). NONE of those magnitudes is recorded here — not as a level, a spread, a ratio or a ranking. What is recorded is: the algebraic decomposition, which is an identity; the SIGN and the statistical-significance pattern across the four components; the autocorrelation of the signal, which is a persistence property of the construction; and the direction in which costs and rebalancing frequency move the result. The sample touches 2018–2019, so `validation_overlap` is true and the strategy agent should treat the reported pattern as partly fitted inside its own validation split. Nothing in this note is post-2023."
---

## Access

One request, one channel. `public.econ.duke.edu/~ap172/` is a frameset, so the paper list is not on
the index page: the nav frame is `list3.html` and the publications page it links is
`research_v2.html`, an 868 KB listing from which every PDF link reads directly. This is the fourth
confirmation of the folder's flat-faculty-directory rule, and the folder has already used this exact
host twice (`2026-11-06-investability-frictions-and-the-microcap-screen.md`,
`2026-09-06-monotonicity-tests-for-portfolio-sorts.md`) — **record it as a standing channel, and
record that the route in is `list3.html` → `research_v2.html`, not the index.**

## Mechanism

Market beta is a single number because it is built on a single sum. Write a period `t` (think: a
month) as `m` sub-periods `k` (think: trading days). Let `r` be the asset's sub-period return and
`f` the market's. Split each into its positive and negative parts, `r⁺ = max(r,0)`,
`r⁻ = min(r,0)`, and likewise for the market. Then the four products `r⁻f⁻`, `r⁺f⁺`, `r⁺f⁻`,
`r⁻f⁺` exhaust every sub-period, and each defines a **semibeta** by dividing its sum by the market's
realized variance over the same period:

```
β^N  = Σ_k r⁻_k f⁻_k / Σ_k f_k²      (concordant, both negative)
β^P  = Σ_k r⁺_k f⁺_k / Σ_k f_k²      (concordant, both positive)
β^M- = − Σ_k r⁺_k f⁻_k / Σ_k f_k²    (discordant: asset UP, market DOWN)
β^M+ = − Σ_k r⁻_k f⁺_k / Σ_k f_k²    (discordant: asset DOWN, market UP)
```

The two mixed terms carry an explicit minus sign so that all four quantities are positive. They then
form an **exact identity**, not an approximation and not a regression:

> `β = β^N + β^P − β^M+ − β^M-`

where `β` on the left is the ordinary realized beta over the same period. Nothing is estimated that
is not already inside the realized beta; the decomposition only refuses to add the four pieces up.

**Why the pieces should be priced differently, and why the CAPM cannot see it.** The traditional
CAPM assigns one premium to the sum. The *downside*-CAPM literature (Bawa–Lindenberg;
Ang–Chen–Xing) goes one step: it groups the two negative-market components (`N` and `M-`) into a
downside beta and the two positive-market components into an upside beta, and gives each a premium.
The semibeta claim is that **this second grouping is also wrong**, because `N` and `M-` describe
opposite things. `β^N` is the asset falling with a falling market: it *adds* to an investor's
downside variation, so under mean-semivariance or disappointment-aversion preferences it should
carry a positive premium. `β^M-` is the asset *rising* while the market falls: it is a hedge
against exactly the state the investor dislikes, so it should be paid for, i.e. carry a negative
premium. Averaging them into one downside beta nets a premium against its own opposite.

**The empirical pattern, in signs only.** `β^N` carries a significantly **positive** risk premium.
`β^M-` carries a significantly **negative** one. The two components attached to positive market
returns, `β^P` and `β^M+`, are **not** priced. Those four facts are the whole result.

**The nesting test, which is the reason this is a distinct object rather than a relabelling of a
filed one.** Put all six quantities — the four semibetas and the up/downside betas — in the same
cross-sectional regression. A joint test that the four semibeta premiums are zero (leaving only up
and downside beta) is rejected; the reverse joint test, that the up and downside beta premiums are
zero (leaving only the semibetas), is **not** rejected. In the authors' own words the semibetas
subsume the information in downside beta. The folder's filed note
`2026-09-17-downside-beta-and-the-volatility-confound.md` is therefore about a *coarsening* of this
object, not about this object.

**The one theoretical restriction a session must pre-register.** The paper states it explicitly: if
the market and the asset were **jointly Normal, the four semibetas would carry no information
beyond the conventional beta.** The signal exists only to the extent that the joint distribution is
asymmetric in its dependence. That is not a caveat — it is the mechanism. It also means the effect
should be *absent by construction* on any pair whose joint behaviour is close to Gaussian, which is
a free refusal test (below).

**Where the asymmetry between the two priced premiums comes from.** The authors reparameterize the
regression so that a single coefficient tests whether the premium on `β^N` equals minus the premium
on `β^M-` — i.e. whether the two are mirror images, as a pure preference story would imply. They
are not. The wedge is **larger among high-idiosyncratic-volatility stocks and among
high-turnover stocks**, and is insignificant in the low-IVOL and low-turnover halves. The reading
the authors give is arbitrage risk: a long position and a short position in the same dependence
structure are not priced symmetrically when the names are hard to value or costly to arbitrage.
**For this lab that is a localisation warning rather than a mechanism** — see below.

## Construction recipe

Enough to implement without the paper:

1. **Formation window and frequency.** One month of sub-period returns. In the monthly version, the
   sub-period is a **day**, so `m ≈ 21` daily returns. (The paper's second version makes the
   sub-period a 15-minute bar and the period a day; that is the intraday variant.)
2. **Market factor `f`.** The paper uses a value-weighted aggregate market return. The semibetas
   are defined relative to whatever series is called the market, so this is a design choice, not a
   given.
3. **Returns.** Excess returns; the authors use continuously-compounded returns when cumulating
   portfolio returns, and note it is for compounding convenience rather than for the signal.
4. **Compute the four sums** above over the window, each divided by the same `Σ f²`. Flip the sign
   on the two mixed terms so all four are positive.
5. **Signal.** Long the high-`β^N` end and short the high-`β^M-` end. The paper's combined book is
   an **equal-weighted combination of "bet on `β^N`" and "bet against `β^M-`"** — two separate
   quintile spreads averaged, not a single composite score.
6. **Portfolio form in the paper.** Value-weighted top quintile against value-weighted bottom
   quintile, universe restricted to **S&P 500 constituents** — the authors say this is deliberate,
   "thus explicitly excluding small, and potentially difficult to short micro-cap stocks."
7. **Rebalance cadence, and this is the part that decides the result.** Daily rebalancing is what
   the headline portfolio statistics use. Once a round-trip cost is charged (they fix 0.5%
   round-trip for all S&P 500 names, citing Novy-Marx–Velikov for the level as an upper bound), the
   daily-rebalanced book's alphas turn **significantly negative**. The fix the paper adopts is
   monthly rebalancing plus **partial adjustment** of the weights in the sense of
   Gârleanu–Pedersen: `ω_t = λ ω_{t−1} + (1−λ) ω_t^target`, with **λ = 0.95** set by fiat and not
   optimised ("the best choice of λ must therefore also be determined on a case-by-case basis",
   which they decline to do). With that, the cost-bearing book's alphas are positive and
   significant again.
8. **A second, free reason to smooth the weights.** Partial adjustment improves the book *even
   with no costs charged at all*. The authors' reading is that it "reduces the 'noise' in the
   semibeta estimates, thereby strengthening the signal." That is the paper telling you, in its own
   robustness section, that a one-month semibeta is noise-dominated.
9. **Persistence.** Monthly semibetas have first-order autocorrelation **around 0.7** and
   autocorrelation still **above 0.4 at the twelfth lag**. The intraday (daily-horizon) semibetas
   are *more* persistent, around 0.9. So the signal itself is slow even though the estimate is
   noisy — a rare and useful combination, and it is what makes a smoothed version coherent rather
   than a fudge.

## Robustness evidence (qualitative only)

- **Survives the obvious confounds.** The monthly cross-sectional regressions include, together:
  conventional beta, size, book-to-market, momentum, short-term reversal, realized variance,
  **idiosyncratic volatility**, Amihud illiquidity and `R²`. `β^N` and `β^M-` keep their signs and
  significance with all of those present. The IVOL and realized-variance controls are the ones that
  matter for this lab, because they are what distinguishes this from the volatility-level sort the
  lab has closed in five reproductions.
- **Subsumes its own parent.** The nesting test above. Downside beta's premium is insignificant
  once the semibetas are in the regression.
- **Distinct from the third and fourth moments.** Coskewness and cokurtosis measures, computed from
  the same data, do not displace the semibeta premiums when included alongside.
- **Not a micro-cap artefact.** The portfolio evidence is deliberately run on S&P 500 constituents
  only, and the regression sample drops sub-five-dollar prices. This is the aim's criterion (v)
  satisfied directly, and it is unusual: most of what this folder grades on this axis fails it.
- **Costs are modelled, and the honest result is reported.** The daily-rebalanced book does not
  survive them. The paper says so in its own text rather than in an appendix.
- **Replication status: thin and not yet consistent.** No multi-market study. Single-country
  out-of-sample tests exist for Australia (*Applied Economics* 2024, `10.1080/00036846.2024.2337809`,
  **1** Crossref citation as of 2026-11-29 — tier C on citation count alone), Korea, and Mexico
  (*JIMF*, built against local, world and FX factors, reporting that **only two** of the semibetas
  price). The Australian paper's own abstract claims sign findings that do not line up with the US
  pattern. **None of these three was obtained or read tonight** and none should be treated as a
  replication until one is; they are recorded as pointers, with the tension flagged rather than
  smoothed.
- **The parent object's international record is actively bad.** This is the material discount and it
  has its own note: `2026-11-29-downside-beta-around-the-world-and-the-us-exception.md`.

## Implementability here

**What fits, and it is more than usual.**

- The monthly construction needs **daily closes and nothing else** — no fundamentals, no intraday,
  no options. The four sums are three lines of pandas on a signed split of a return panel.
- Monthly rebalancing with a ~0.7-autocorrelated signal is at the cheap end of v3's cost schedule,
  and the paper hands over a ready-made turnover damper (λ = 0.95 weight EWMA) that it reports
  helps even before costs.
- The panel is nine large-cap national indices. The paper's own portfolio evidence is **S&P 500
  constituents only**, so for once the lab's universe is the *same kind of universe* the source
  used, not a thinner relative of it.
- Only the **long leg** is needed for a long-only book, and the paper's decomposition says which
  leg that is: high `β^N`. The "bet against `β^M-`" half of its combined strategy is a short, and
  under long-only it collapses to an **underweight**, i.e. to excluding high-`β^M-` names from the
  book rather than shorting them. The filed long-only-constraint cluster
  (`2026-11-03-attainable-underweight-and-the-long-only-constraint.md` and siblings) is the right
  frame for how much of that half survives.

**Four pitfalls, in descending order of how likely they are to decide the trial.**

1. **The coarse-sampling drift bias, which is a confound with an already-closed object.** This is
   the single most important thing in tonight's cluster and it comes from the companion
   Econometrica paper: at a coarse sampling interval the concordant semicovariances carry a
   second-order bias proportional to the **average trailing Sharpe ratio** of the asset and the
   market, entering `P` with one sign and `N` with the other. A daily-frequency `β^N` is therefore
   mechanically tilted toward names that **drifted down** over the formation month — and a sort on
   it may be a repackaged **one-month reversal**, which this lab has closed. BPQ control for the
   raw past-month return (`REV`) and `β^N` survives; they do **not** control for the past month's
   return *divided by its volatility*, which is what the bias is proportional to. Full statement
   and the free screen are in
   `2026-11-29-realized-semicovariances-and-the-coarse-sampling-drift-bias.md`.
2. **Non-synchronous closes across this panel's time zones.** The semibetas are built from the
   *pairing of signs* of the asset's and the market's returns on the **same dated bar**. On a panel
   spanning Tokyo, Hong Kong, Europe and the US, a same-dated close pair is up to ~15 hours apart,
   so for non-US names the sign pairing is partly a pairing of *different* information sets. That
   mismeasurement does not average out: it moves mass between `N`/`P` (concordant) and `M-`/`M+`
   (discordant) in a **region-dependent** way, which is the worst possible structure for a
   cross-sectional sort whose whole content is the concordant-versus-discordant split. v3's fill
   rule fixes the *execution* side of the time-zone problem and does nothing for the *signal* side.
   Two cheap mitigations, neither measured here: compute the semibetas against a market proxy
   lagged or led to match the name's own session, or compute them per region against a regional
   market proxy.
3. **There is no market return in the contract — it has to be chosen.** The panel gives prices,
   `aux` and `eligible`, with no region labels and no index series. Candidate proxies, each with a
   different meaning: (a) a broad-market **ETF** from the 42 (ETF ids are explicitly allowed past
   the hindsight guard); (b) the **equal-weighted eligible-pool return**, which has the specific
   virtue of being the exact series the v3 gate grades skill against, so the semibetas would be
   defined relative to the benchmark rather than relative to an unrelated index; (c) a regional
   proxy built from regional ETFs, which is the only route to the local-index convention that
   `2026-11-29-downside-beta-around-the-world-and-the-us-exception.md` uses. The choice is not
   cosmetic: `Σf²` is the denominator of all four semibetas.
4. **The arbitrage-risk localisation, read against this panel.** The *asymmetry* between the `β^N`
   and `β^M-` premiums is concentrated in high-IVOL and high-turnover names. This panel is
   large-cap national-index members, where IVOL and turnover dispersion are compressed relative to
   a full CRSP cross-section. The *level* result (`β^N` priced positive) is reported on the full
   sample and demonstrated on S&P 500 names, so it is not refused on this ground — but a candidate
   that leans on the `β^N`-versus-`β^M-` **wedge** is leaning on the part of the finding that the
   paper itself localises to the names this panel excludes by construction.

**One free refusal test, derivable from the paper's own theory and costing no trial.** Under joint
Normality the semibetas add no information to beta. So before building anything, measure on the
train split how far the eligible panel's joint asset-market behaviour departs from Gaussian
dependence — the cheapest version is the cross-sectional average correlation between `β` and each
of `β^N`, `β^P`, `β^M-`, `β^M+`, which under joint Normality collapse to fixed functions of `β`
alone. If the four semibetas are nearly affine in `β` on this panel, there is no independent signal
to sort on and the vein is closed before a trial is spent. The paper reports that in its sample
these correlations are "far below unity"; the same numbers on this panel are an argsort and a
`corr`.

## Related

- `2026-11-29-realized-semicovariances-and-the-coarse-sampling-drift-bias.md` — the companion
  estimator paper, the asymptotics, and the confound in pitfall 1.
- `2026-11-29-downside-beta-around-the-world-and-the-us-exception.md` — the parent object's
  multi-market record, and the reason this cluster's tier is qualified.
- `2026-09-17-downside-beta-and-the-volatility-confound.md` — the coarsening this object subsumes.
- `2026-09-17-coskewness-and-the-third-moment-estimation-window.md` — the third-moment objects
  that do not displace the semibeta premiums.
- `2026-10-06-betaless-variance-decomposition-and-average-correlation.md`,
  `2026-09-24-betting-against-correlation-decomposing-beta.md` — the folder's existing
  beta-decomposition notes, both of which split beta by *magnitude* rather than by *sign*.
- `2026-08-17-short-term-reversal-as-liquidity-provision.md` — the closed object that pitfall 1
  says a daily-frequency `β^N` may be wearing as a costume.
- `2026-11-03-attainable-underweight-and-the-long-only-constraint.md` — what happens to the
  "bet against `β^M-`" half under long-only.
- `experiments/learnings.md`, the 2026-08-31 verdict that in `range-variance` "the level *is* the
  survivorship artifact; remove the level and nothing is left" — the semibetas are the first object
  in this family that is neither a level nor a width functional, and the IVOL/RV controls above are
  the reason to think the closure does not reach it.
