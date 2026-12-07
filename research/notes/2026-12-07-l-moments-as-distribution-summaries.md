---
title: "L-moments as distribution summaries — the definitional source, its modern inference treatment, and the one finance application"
authors: Hosking (1990, definitional, NOT read); Alvarez, Chiann, Morettin (read in full); Hosking (lmom reference manual, read in full); Fallahgoul, Mancini, Stoyanov (abstract only)
year: 1990 / 2025 / 2026 / 2025
venue: "Journal of the Royal Statistical Society Series B 52(1), 105–124 (Tier 1 statistics) · Journal of Econometrics 252 (2025), art. 106101 (Tier 1 econometrics) · lmom R package v3.3 reference manual, author's own reference implementation · Journal of Financial Econometrics 23(2) (2025) (Tier 2)"
url: https://doi.org/10.1111/j.2517-6161.1990.tb01775.x (JSTOR 2345653) · https://doi.org/10.1016/j.jeconom.2025.106101, read from https://arxiv.org/pdf/2210.04146v2 · https://archive.linux.duke.edu/cran/web/packages/lmom/lmom.pdf · https://doi.org/10.1093/jjfinec/nbae027, abstract from https://www.sfi.ch/en/publications/n-18-65
citations: "Hosking 1990: 2514 (Crossref is-referenced-by-count, checked 2026-12-07). Alvarez–Chiann–Morettin: 4 (Crossref on 10.1016/j.jeconom.2025.106101, checked 2026-12-07; low because recent). Fallahgoul–Mancini–Stoyanov: 4 (Crossref on 10.1093/jjfinec/nbae027, checked 2026-12-07)"
sample_period: "no market data in the definitional or inference sources (theory plus Monte Carlo); the finance application uses equity returns over a period the abstract does not state"
markets: n/a (statistics); US industry portfolios in the finance application, per its abstract
tier: A
validation_overlap: false
published_post_2018: true
---

**Read, and not read.** Hosking (1990), the definitional source, was **not obtained**: JSTOR is
closed to an automated client and the IBM research-report mirror
(`dominoweb.draco.res.ibm.com/reports/rc14492.pdf`) failed twice with
`ws_closed_mid_exchange` — a transport failure, not an origin refusal, worth one retry in a later
session. Its content is reached here through two sources that restate it formally and were read in
full: **Alvarez–Chiann–Morettin** (216 KB of extracted text from arXiv v2; the published *Journal
of Econometrics* title is *"Inference on model parameters with many L-moments"* and differs from
the preprint's *"Inference in parametric models with many L-moments"*, the title-drift trap
`research/README.md` records), and **Hosking's own `lmom` package manual** (96 KB), which
`research/README.md` licenses as "a complete and unambiguous primary for the construction recipe".
The one finance application was **not read**: the OUP PDF endpoint returned HTTP 403 and the SSRN
green location is dark; its verbatim abstract came from the authors' own SFI working-paper record
and is quoted as such. Per the [2026-10-15] rule, the budget went to a different source for the
same mechanism rather than to a third channel.

## Mechanism

Again not a return-predicting mechanism — a **class of distribution summaries** that occupies the
same role as the moments without being moments, and whose existence conditions, robustness and
bounds are all different. The folder has forty-plus notes on moments of a return distribution and
five on one rank-dependent functional of it (`#578`); it had **zero** on this class.

For a scalar `Y` with distribution `F` and finite first moment, the `r`-th **L-moment** is

&nbsp;&nbsp;&nbsp;&nbsp;`λ_r = ∫₀¹ Q_Y(u) · P*_{r−1}(u) du`,

where `Q_Y` is the quantile function and `P*_r(u) = Σ_{k=0}^{r} (−1)^{r−k} C(r,k) C(r+k,k) uᵏ` are
the **shifted Legendre polynomials** (`P*_r(u) = P_r(2u − 1)`). Expanding the polynomial gives the
equivalent and more interpretable form

&nbsp;&nbsp;&nbsp;&nbsp;`λ_r = r⁻¹ Σ_{k=0}^{r−1} (−1)ᵏ C(r−1,k) · E[Ỹ_{(r−k):r}]`,

i.e. **an expected value of a linear combination of order statistics** of a conceptual sample of
size `r`. `λ₁` is the mean.

Three properties carry the whole argument.

1. **`λ₂` is a dispersion measure and it is not the variance.**
   `λ₂ = ½·E[Ỹ_{2:2} − Ỹ_{1:2}] = ½·E|Ỹ₁ − Ỹ₂|` for independent copies `Ỹ₁, Ỹ₂` — the **Gini mean
   difference**. Set against `V[Y] = ½·E[(Ỹ₁ − Ỹ₂)²]`, the two differ in exactly one respect:
   **the variance weights large pairwise differences more**, the L-scale weights them linearly.
   This is the entire robustness story in one line, and it generalises: because the `λ_r` are
   **linear in the data** while the conventional `r`-th moment is of degree `r`, every L-moment is
   a bounded-influence functional where its moment counterpart is not.
2. **Existence.** All L-moments exist as soon as `F` has a **finite first moment**. The conventional
   `r`-th moment requires a finite `r`-th moment. For heavy-tailed daily returns this is not a
   technicality — a sample fourth moment can be estimating a quantity that does not exist, and the
   corresponding L-moment ratio always exists.
3. **Characterisation, and this is Hosking's theorem as both other sources cite it.** The sequence
   of L-moments **characterises** any distribution with a finite first moment. So nothing is given
   up by working in L-moments: the class is as informative as the moment class and strictly wider
   in the distributions it covers.

**Shape is read off the ratios.** `t₃ = ℓ₃/ℓ₂` is **L-skewness** and `t₄ = ℓ₄/ℓ₂` is
**L-kurtosis** (the `lmom` manual's own ordering is `ℓ₁, ℓ₂, t₃, t₄, …`). For a non-degenerate
variable with finite mean the ratios lie in `(−1, 1)`, so unlike `SK1` they are **not
sample-size-bounded and not unbounded** — they are bounded by the same constant at every `N`, and a
cross-sectional comparison of them is a comparison of like with like.

## Construction recipe

**Population side.** Only needed if a parametric family is being fitted. The `lmom` package carries
closed-form `λ_r(θ)` and inverse `θ(λ)` maps for thirteen distributions (exponential, gamma, GEV,
generalised logistic, generalised Pareto, generalised normal, Gumbel, kappa, 3-parameter lognormal,
normal, Pearson III, Wakeby, Weibull), plus `lmrp`/`lmrq` for any distribution by numerical
integration of the general expression.

**Sample side — this is all a characteristic needs.** Sort the window's returns to get order
statistics `Y_{1:T} ≤ … ≤ Y_{T:T}`. The plug-in estimator `λ̂_r = ∫₀¹ Q̂_Y(u) P*_{r−1}(u) du` over
the empirical quantile process is **biased**; under independence the standard estimator is the
unbiased U-statistic analogue

&nbsp;&nbsp;&nbsp;&nbsp;`λ̃_r = r⁻¹ Σ_{k=0}^{r−1} (−1)ᵏ C(r−1,k) C(T,r)⁻¹ Σ_{i₁≤…≤i_r} Y_{i_{r−k}:T}`,

and **it does not have to be computed by enumerating subsamples** — Hosking (1990) gives a direct
formula, implemented as the algorithm in Hosking (1996, p. 14) and exposed as `samlmu(x, nmom)` in
the package. The package ships `samlmu.s`, a pure-R twin of the Fortran routine, written
specifically "so that users can conveniently see how the calculations are done" — i.e. the
reference implementation for a reimplementation in NumPy is published and readable.

**Trimmed L-moments** (Elamir–Seheult 2003; Hosking 2007, eq. 15, with the recursions in eqs.
12–13, computed *from* the untrimmed sample L-moments) give zero weight to the most extreme order
statistics of the conceptual sample and are therefore **defined even for distributions with no
finite mean**. `samlmu(x, trim=d)` does symmetric trimming of degree `d`, or a length-2 vector for
asymmetric trimming. One warning the manual states explicitly and which is easy to get wrong:
*"the term 'trimmed' is used in a different sense from its usual meaning in robust statistics. In
particular, the first trimmed L-moment is in general not equal to any trimmed mean of the data
sample."*

**Fitting, if a parametric shape is wanted.** The classical "method of L-moments" solves
`H^d(θ) = Ĥ^d` with the number of L-moments `R` set equal to the number of parameters `d` — an
order condition, nothing more. Alvarez–Chiann–Morettin's contribution is the **generalised** version,
`θ̂ ∈ argmin (H^R(θ) − Ĥ^R)' W^R (H^R(θ) − Ĥ^R)` with `R` allowed to grow with `T` and `W^R` a
weighting matrix: under iid data and optimal weights it attains the Cramér–Rao bound asymptotically
while beating maximum likelihood in mean-squared error in small samples, and they supply automatic
rules (a higher-order-MSE minimisation in the Donald–Newey style, and an `ℓ₁`-regularised variant)
for choosing `R` instead of leaving it ad hoc. They also supply a test of overidentifying
restrictions, which is the by-product most likely to matter here.

**The finance application, abstract only, quoted verbatim from the authors' own working-paper
record** (SFI N°18-65, *"Portfolio Choice When Stock Returns May Disappoint: An Empirical Analysis
Based on L-Moments"*): *"We develop a novel estimation method based on L-moments of stock returns.
L-moments have the same interpretation of conventional moments but are linear in the data and
therefore robust to outliers. The estimation method provides a series expansion that quickly
converges to the return distribution. We apply the method to assess empirically the equity
portfolio choice of investors with generalized disappointment aversion (GDA) preferences. Using the
novel method, GDA investors achieve, out-of-sample, substantial utility gains. Unlike alternative
methods, our method generates low-volatility portfolio returns, copes well with estimation risk,
and exploits the information content of L-moments beyond order four."* Nothing beyond the abstract
is recorded, and in particular no performance claim from it is carried forward.

## Robustness evidence (qualitative only)

The definitional results are **theorems**, not estimated effects — existence under a finite first
mean, the characterisation property, the `(−1, 1)` bound on the ratios, the Gini-mean-difference
identity — and they are restated independently in a Tier-1 econometrics journal and in the
author's own package documentation thirty-six years after the original. That is the strongest form
of "replication" available for a definition, and it is why this note is Tier A on the
construction despite the original being unread.

The estimation claims are supported by Monte Carlo rather than by field evidence. The small-sample
advantage of L-moment matching over maximum likelihood is long-standing (the arXiv source traces it
to Hosking's own 1985 and 1990 work) and the direction is not universal: Alvarez et al. record
root-mean-squared-error **losses** relative to MLE of up to 30% for parameter estimands in the GEV
family, and over 10% in their own exercise when the target is a **tail quantile**. So the honest
summary is: L-moments win on robustness and on existence always, on small-sample parameter
estimation usually, and **lose when the estimand is itself an extreme quantile**.

Known gaps, stated plainly. There is **no cross-sectional asset-pricing evidence in this cluster at
all** — no source read tonight sorts stocks on `t₃` or `t₄` and reports a portfolio. The one finance
source is a portfolio-choice exercise on industry portfolios under a specific non-expected-utility
preference, it is recent and lightly cited, and its body was not obtained. Treat the pricing
question as **open and untested**, not as supported.

## Implementability here

**Protocol v3, the ~1,400-name point-in-time panel.** `ℓ₁, ℓ₂, t₃, t₄` on a trailing window of a
name's own daily closes are computable from `prices` alone. The direct formula is `O(T log T)` per
name per date (dominated by the sort), with no fit, no hyperparameter and nothing to leak — a
trailing order statistic is as causal as a trailing mean. On a ~1,000-name eligible cross-section
this is one vectorised sort per rebalance date and is far inside the per-call time budget. Two
implementation notes: the unbiased estimator needs the **direct** formula, not the `C(T,r)`
enumeration in the definition; and NaNs from foreign holidays must be dropped per name before
sorting, which makes `T` name-specific, which in turn means **`ℓ₂` and the ratios must be compared
across names only after checking that the per-name observation counts are comparable** — an unequal
`T` is a real confound here and the folder already holds the general result
(`notes/2026-12-05-investments-whose-histories-differ-in-length.md`).

**What the lab should actually do with this, in order.**

1. **The free screen, and it is the same one as in the sibling note.** On one train date, compute
   the eligible panel's `skew252` (sample third moment) and `t₃` (L-skewness, same 252-day window)
   and take the cross-sectional rank correlation. L-skewness is bounded in `(−1,1)` at every `N`
   and is linear in the data; the sample third moment is neither. **High correlation closes the
   vein for free and transfers the lab's existing `skew252` null to it. Low correlation means the
   lab has a characteristic it has never computed.** Same for `ℓ₂` against 252-day volatility, and
   that second pair is the more interesting of the two, because `ℓ₂` is a **drop-in robust
   replacement for the volatility input of every de-risking, risk-parity and vol-targeting
   construction already on the shelf** — a vein the lab has closed on measurement, not on
   estimator choice.
2. **Only if a correlation comes back low, and even then as a scout.** The honest statement is
   that no source read tonight predicts a sign for a `t₃` or `t₄` sort, so a challenger would be
   unsigned, and `program.md`'s scout track is the right home. A pre-registered direction is not
   available from this literature and must not be invented after looking.
3. **Do not fit a parametric family.** The generalised method of L-moments is a fine estimator and
   it is the wrong tool here: it buys parametric efficiency the lab has no use for, it introduces
   `R` and `W^R` as choices, and the folder's own result is that this panel's problems are
   measurement and cost, not parameter precision. The sample L-moments are the product; the fitting
   machinery is not.

**Pitfalls.**

- **`ℓ₂` is not a variance and must not be substituted into a formula that wants one.**
  `λ₂ = ½E|Y₁−Y₂|` has the units of a return, not of a return squared, and for a Gaussian it equals
  `σ/√π`. Any risk-parity or vol-target arithmetic needs the scaling stated, not assumed.
- **Trimmed L-moments are a second specification axis** (`trim` and its asymmetric form). Pick
  `trim=0` and justify any other choice in advance; this folder has measured what scanning a
  construction knob costs.
- **The `(−1,1)` bound makes `t₃` look tame and does not make it informative.** A bounded statistic
  with small cross-sectional spread on a large-cap panel can be a rank with almost no resolution.
  Check the cross-sectional dispersion of `t₃` before anything else — it is free and it can kill
  the idea on its own.
- **The one place L-moments are known to lose is tail-quantile estimation**, which is also the
  folder's closed tail-risk neighbourhood. That coincidence is convenient: it means the admissible
  use here is the **central shape**, which is also what the sibling pricing note finds is the only
  part of a return distribution that is priced.

## Related

- `notes/2026-12-07-robust-quantile-based-skewness-and-kurtosis.md` — the quantile-functional answer
  to the same question. The two classes are complements: Bowley/Moors are *ratios of a handful of
  quantiles* and ignore everything between them; L-moments are *integrals against a polynomial
  weight* and use the whole ordered sample. Both are robust; only the L class characterises the
  distribution.
- `notes/2026-12-07-which-parts-of-a-return-distribution-are-priced.md` — the cross-sectional
  evidence, and it is a null on higher moments.
- `notes/2026-12-06-prospect-theory-value-of-the-past-return-distribution.md` and
  `notes/2026-12-06-prospect-theory-anomalies-and-the-three-characteristic-model.md` — the
  cumulative-prospect-theory value is itself an integral of the quantile function against a
  *probability-weighting derivative* instead of a Legendre polynomial. **`#578` and the L-moments
  are members of one family**, which is worth saying because it means the two are likely correlated
  and the lab should check that before treating them as separate bets.
- `notes/2026-12-05-investments-whose-histories-differ-in-length.md` — the unequal-`T` problem that
  bites any per-name order-statistic computation on a point-in-time panel.
- `notes/2026-08-18-risk-parity-equal-risk-contribution.md` — where `ℓ₂` would substitute, and the
  only prior appearance of a Gini-type functional anywhere in this folder (as a concentration
  diagnostic, not as a dispersion estimator).
