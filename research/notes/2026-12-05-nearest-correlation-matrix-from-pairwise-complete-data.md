---
title: "Computing the nearest correlation matrix — a problem from finance" — read because its MOTIVATING example is this lab's panel, and because the cheap practitioner fix is feasible but not the nearest matrix
authors: Higham
year: 2002
venue: IMA Journal of Numerical Analysis 22(3), 329–343 (a tier-1 numerical-analysis journal; this folder's venue ladder is finance-specific, so it is graded on citations, theorem content and verifiability instead)
url: https://doi.org/10.1093/imanum/22.3.329 — typeset published version read in full from the author's own Manchester numerical-analysis report directory, https://www.maths.manchester.ac.uk/~higham/narep/narep369.pdf (176 KB; `pdftotext -layout` → 43 KB of text, 243 instances of `" the "`, `( )`-dropout check zero, carries the journal's own volume/page header)
citations: 746 (Crossref `is-referenced-by-count`, checked 2026-12-05)
sample_period: none — the paper contains no return sample and no performance measurement. Its real-data example is one 1399 × 1399 approximate correlation matrix supplied by a finance practitioner, with no dates given
markets: not applicable; the matrix is described only as being "between stocks"
tier: A
validation_overlap: false
published_post_2018: false
---

## Mechanism

**Read the paper's own motivating paragraph before anything else, because it is a
description of this lab's panel written in 2002:**

> *"In stock research sample correlation matrices constructed from vectors of stock returns
> are used for predictive purposes. Unfortunately, on any day when an observation is made
> data are rarely available for all the stocks of interest. One way to deal with this problem
> is to compute the sample correlations of pairs of stocks using data drawn only from the days
> on which both stocks have data available. The resulting matrix of correlations will be only
> an approximate correlation matrix, because it has been built from inconsistent data sets."*

That "one way to deal with this problem" is **pairwise-complete deletion**, and it is what a
dataframe correlation call does by default. The consequence is that the resulting symmetric
matrix is **not a correlation matrix**: it can have negative eigenvalues, so it is not the
covariance structure of any random vector, and anything downstream that assumes
positive-semidefiniteness — a Cholesky factor, a whitening transform, a distance metric built
from `√(2(1−ρ))`, a mean-variance or shortfall optimiser, a precision matrix — is either
undefined or silently solving a different problem. The paper's two further observations about
the finance case are equally on point: the matrices are *"dense with dimensions in the
thousands"*, and *"relatively few vectors of observations are available, so that the
approximate correlation matrix has low rank."*

The question the paper answers is: given an arbitrary symmetric `A`, find the **nearest**
correlation matrix — nearest symmetric positive-semidefinite matrix with unit diagonal — in a
weighted Frobenius norm, and compute it.

**Why this belongs in the unequal-history cluster.** The Stambaugh note filed alongside this
one derives a combined-sample MLE that **is** positive definite, and warns in the same breath
that the two natural shortcut estimators (paste the full-sample block into the truncated-sample
matrix; the same on correlations) *"need not be positive definite"*. Higham is the other end of
that sentence: the repair operator for the matrix you get when you take the shortcut, with a
statement of exactly how much you are perturbing the data to get it.

## Construction recipe

Two convex sets: `S` = symmetric positive-semidefinite matrices, `U` = symmetric matrices with
unit diagonal. A correlation matrix is a point of `S ∩ U`. Minimise `‖A − X‖` over that
intersection. Two weighted Frobenius norms are considered: `‖A‖_W = ‖W^{1/2} A W^{1/2}‖_F` with
`W` symmetric positive definite, and `‖A‖_H = ‖H ∘ A‖_F` with `H` a symmetric matrix of
positive elementwise weights. The point of the weights is confidence: *"if `aᵢⱼ` is known
accurately (relatively to the other elements) then we can assign a large weight `hᵢⱼ`, so as to
force `xᵢⱼ` to be close to `aᵢⱼ`"*.

**The two projections (W-norm).**

- Onto `U`: for diagonal `W`, simply overwrite the diagonal with ones — `P_U(A)` keeps the
  off-diagonals and sets `pᵢᵢ = 1`. (In general, `P_U(A) = A − W⁻¹ diag(θᵢ) W⁻¹` with `θ`
  solving `(W⁻¹ ∘ W⁻¹)θ = diag(A − I)`.)
- Onto `S`: **eigenvalue clipping**, in the `W` metric — with `A = QDQᵀ` and
  `A₊ = Q diag(max(λᵢ,0)) Qᵀ`, the projection is
  `P_S(A) = W^{−1/2} (W^{1/2} A W^{1/2})₊ W^{−1/2}`, and `diag(P_S(A)) ⩾ diag(A)`.

**Algorithm 3.3 — modified alternating projections.** Plain `A ← P_U(P_S(A))` is *not* safe:
the sets are convex but not subspaces, so von Neumann's convergence result does not apply and
*"the iteration can converge to non-optimal points"*. The fix is Dykstra's correction:

    ΔS₀ = 0 ,  Y₀ = A
    for k = 1, 2, …
        R_k  = Y_{k−1} − ΔS_{k−1}      # Dykstra's correction
        X_k  = P_S(R_k)
        ΔS_k = X_k − R_k
        Y_k  = P_U(X_k)

`X_k` and `Y_k` both converge to the nearest correlation matrix (Boyle–Dykstra; Han).
Convergence is **linear at best** — the paper names this as the algorithm's *"main weakness"*.
Stopping test: the max of the relative changes in `X_k`, `Y_k` and `‖Y_k − X_k‖`, each in the
∞-norm, below a tolerance; in practice any one of the three suffices.

**The rank result, which is what makes it affordable.** Theorem 2.5 / Corollary 3.5: if `A` has
diagonal elements at least 1, `W` is diagonal, and `A` has `t` non-positive eigenvalues, then
the nearest correlation matrix has **at least `t` zero eigenvalues**, and `X_k` does too at
every iteration. So on a low-rank pairwise-deletion matrix you only ever need the **top end of
the spectrum**: in the paper's real-data run, `n = 1399` with 1245 non-positive eigenvalues,
hence rank at most 154, and computing only the largest `154 + 10` eigenpairs per iteration (a
partial symmetric eigensolver rather than a full `eig`) left the iteration count unchanged and
cut the time by a factor of about 4.5.

**Why not just call a convex solver.** The semidefinite-programming formulation has
`n⁴/2 + 3n²/2 + n + 1` constraints, and *"merely specifying the constraints (taking full
advantage of their sparsity) requires a prohibitive amount of memory"*; the second-order-cone
reformulation still has `O(n²)` variables and standard software needs `O(n⁴)` operations per
iteration. Alternating projections is the practical route, not a shortcut.

## Robustness evidence (qualitative only)

- Everything load-bearing is a **theorem with a proof in the paper** (the two projection
  formulae, the sign result `θᵢ ⩽ 0`, the rank corollary, and the convergence guarantee by
  citation to Boyle–Dykstra and Han), so it is verifiable rather than replicable. The
  `P_S` closed form for the `W`-norm is flagged by the author as *"appears to be new"*.
- Independently corroborated by use: 746 Crossref citations, and the problem is now standard
  enough that the algorithm is a named routine in numerical libraries.
- **Stated limitations.** Linear convergence; no closed-form `P_S` is known for the `H`-norm,
  so the **elementwise-confidence weighting cannot be used with this algorithm** — only the
  (diagonal) `W`-norm can. A rank constraint on `X` is listed as future work, not solved here.
- There is no performance claim of any kind in the paper, so there is nothing here to
  discount for lookahead — which is also why the `validation_overlap` flag is false by
  construction rather than by checking dates.

## Implementability here

- **First, the free diagnostic, and it needs no trial and no holdout.** On one
  train-or-validation rebalance date, take the trailing-window returns of the eligible names,
  compute the pairwise-complete correlation matrix, and report (a) its smallest eigenvalue and
  (b) the count of non-positive eigenvalues. If that count is large — and the paper's real
  example says that at `n ≈ 1400` with a short window it will be — then **every existing or
  proposed construction in this lab that factorises, inverts or metrises a correlation matrix
  on the raw panel is operating on a non-correlation matrix**, and the fix is upstream of any
  signal question. This is the cheapest item this note produces and it is a precondition, not
  a hypothesis.
- **Then the trilemma, which is the honest form of the advice.** Given an unequal-history
  panel there are three options and no free one: (1) **common window** — truncate to names with
  full history, which is the choice the Stambaugh note gives a theorem against and which the
  listing-age note says is not return-neutral; (2) **pairwise deletion plus repair** — the
  nearest correlation matrix, correct but expensive; (3) **pairwise deletion plus a single clip
  and diagonal rescale** — cheap, yields a *valid* correlation matrix, but **not the nearest
  one**, so the perturbation to the data is larger than necessary and unquantified. Option (3)
  is defensible; silently doing (3) and describing it as (2) is not.
- **Runtime, against this protocol's budget.** The protocol calls `generate_weights` about
  seven times per trial and wants a call under ~60 s. Algorithm 3.3 needs tens of iterations
  (67 in the paper's `n = 1399` run) each costing one partial symmetric eigendecomposition. The
  paper's wall-clock figures are 2002 hardware and are not the point; the **structure** is:
  cost is `iterations × eigendecomposition`, and a full repair at panel width **at every
  rebalance date** is very unlikely to fit. Three adaptations that do fit: repair a much
  smaller matrix (the candidate's selected subset, e.g. a top-`K` book, where `n` is tens);
  repair on a coarse grid (monthly, not daily) and hold the result between rebalances; or use
  option (3) and say so. Measure before writing a model around it — the manual's own rule.
- **The `H`-norm temptation and why it is closed.** The natural idea here is to weight each
  entry by the number of overlapping observations for that pair, so pairs with little overlap
  are allowed to move more. That is exactly what the `H`-norm is for, and the paper states no
  closed-form projection onto `S` is known for it. So the overlap-count weighting is **not
  available** through this algorithm, and a note that claimed otherwise would be wrong.
- **One thing this does not do.** It is a nearness problem, not an estimator: it makes the
  matrix admissible, it does not make it a better estimate of the true correlation. The
  estimation gain from unequal histories is the other two notes' object. Using Higham on a
  pairwise-deletion matrix does not recover what the combined-sample MLE would have given.

## Related

- `notes/2026-12-05-investments-whose-histories-differ-in-length.md` — the source of the
  problem, and the one estimator in the cluster whose output is positive definite by
  construction, so that no repair is needed.
- `notes/2026-12-05-gmm-with-unequal-length-samples.md` — the assumption-light version of that
  estimator.
- `notes/2026-09-27-marchenko-pastur-noise-null-for-correlation-spectra.md` — the folder's one
  prior appearance of eigenvalue clipping, used there to **denoise** a full-rank spectrum
  against a random-matrix null. Distinct object: that asks which eigenvalues are signal, this
  asks for the nearest admissible matrix. The two can conflict — denoising moves eigenvalues
  the nearness problem would leave alone — and nothing in either source adjudicates that.
- `notes/2026-09-07-hierarchical-risk-parity-clustering-allocation.md` and
  `notes/2026-11-17-clustering-as-a-design-question-not-a-correlation-question.md` — the
  constructions on the lab's shelf that consume a correlation matrix and therefore inherit the
  diagnostic above.
