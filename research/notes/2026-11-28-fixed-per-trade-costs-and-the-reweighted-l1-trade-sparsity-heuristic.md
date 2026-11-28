---
title: "Portfolio optimization with linear and fixed transaction costs — the fixed charge per non-zero TRADE as the price of support churn, its convex envelope (a linear rate inflated by fee/max-trade), the reweighted-ℓ1 heuristic that drives small trades to zero, and the suboptimality gap quoted in units of the fee itself"
authors: Lobo, Fazel, Boyd
year: 2007 (published online 2 December 2006)
venue: "Annals of Operations Research 152(1), 341–365 — peer-reviewed. An operations-research venue, not one of the rubric's tier-1 finance journals; graded tier 2 on venue, lifted by citation count and by the method's subsequent standard-reference status."
url: https://doi.org/10.1007/s10479-006-0145-1
citations: 400 (Semantic Scholar by DOI, checked 2026-11-28, resolved on the first call)
sample_period: "1998–1999. Mean and covariance estimated from one year of daily closing prices, 9 January 1998 – 8 January 1999, then scaled to a 20-day holding period. The data serve only to populate a numerical illustration; the authors state their 'only goal here is to demonstrate the optimization method' and call every cost and constraint parameter 'arbitrarily' selected."
markets: "100 US large-cap stocks (the first 100 S&P 500 members alphabetically by ticker with a full year of data) plus one riskless asset; a 10-stock subset is used where exhaustive search is needed."
tier: "A. Peer-reviewed, 400 citations, and the formulations plus both algorithms are stated completely enough to re-implement from the paper alone. The core claims are mathematical (a convex envelope, a reweighting iteration, a bound) and are therefore self-verifying rather than dependent on replication. Costs are the paper's entire subject. Held at A rather than qualified because the one thing it lacks — an empirical return claim — is something it never asserts; its numerical section reports optimization gaps, not performance."
validation_overlap: false
published_post_2018: false
read: "Full text of the author-hosted PDF, `web.stanford.edu/~boyd/papers/pdf/portfolio.pdf`, HTTP 200 on the first request (597 KB, 25 pages → 77.7 KB of text via `pdftotext -layout`; 494 instances of ' the ', zero `()`-dropout, no ASCII shift). Sections 1–5 and Appendices A–B intact; every numbered equation cited below was read in place."
anti_lookahead_note: "The paper's numerical section plots expected return against standard deviation and against the fixed-fee level for an arbitrary parameter set, and reports optimization suboptimality — not strategy performance. Nothing in it is a dated return claim, so there was nothing of that kind to withhold; the frontmatter's sample_period is the only date recorded. The three gap magnitudes quoted below are dimensionless multiples of the fee parameter and carry no calendar reference. Nothing in the source is post-2023."
---

## Access

One request on the first channel tried. `web.stanford.edu/~boyd/papers/` is a **flat Apache
directory listing**, exactly the shape the [2026-11-27] aim nominated it as, and it resolves a
landing page per paper (`portfolio.html`) that names the PDF under `pdf/`. Recorded as a
positive: this is now the third confirmation of the flat-faculty-directory rule
(`robjhyndman.com/papers/`, `www.mat.uc.pt/~lnv/papers/`), and the first time the aim's own
*first-named* channel paid out immediately.

Two negative results from the same session, both carried: **`bura.brunel.ac.uk` failed a THIRD
time** with `HTTP 000 size=0` (after the two failures recorded on 2026-11-27), which under the
2026-10-15 three-dark-channels rule retires it — Woodside-Oriakhi, Lucas & Beasley (*Omega* 2013,
`10.1016/j.omega.2012.03.003`, 105 Crossref citations), the aim's second-named primary, is
**named-but-unobtained** and should not be chased with a fourth channel. And
**`www.rpi.edu/~mitchj/papers/` is dead** (`HTTP 000`), the faculty page having migrated to
**`mitchjrpi.github.io/papers/`** — a live author GitHub Pages flat directory, nominated, and the
channel that delivered note `#541`.

## Mechanism

This is not a return mechanism. It is **the price of support churn, written into the model as a
cost term rather than inferred from one** — the object the [2026-11-27] aim named as the binding
question after it established that cost is driven by support churn and not by `K`.

The economics is a single asymmetry. A **linear** (proportional) trading cost charges you for
*how much* you trade; a **fixed** cost charges you for *whether* you trade a name at all. Write
the current holdings as `w`, the dollar trade vector as `x` (positive buy, negative sell), the
post-trade book as `w + x`, and the separable cost as `φ(x) = Σᵢ φᵢ(xᵢ)`. The paper's
fixed-plus-linear form, its equation (8), is

    φᵢ(xᵢ) = 0                        if xᵢ = 0
           = βᵢ⁺ + αᵢ⁺ xᵢ              if xᵢ > 0
           = βᵢ⁻ − αᵢ⁻ xᵢ              if xᵢ < 0

with `αᵢ±` the per-side proportional rates and `βᵢ±` the per-side **fixed** fees. The `β` term is
the formal object the lab has been reasoning about informally: it is a charge that fires on a
**change of support** and is indifferent to trade size. Two consequences follow immediately and
are the whole content of the paper.

**First, `β > 0` destroys convexity.** `φᵢ` jumps at zero, so the self-financing budget constraint
`1ᵗx + φ(x) ≤ 0` no longer defines a convex set and the problem leaves the reach of convex
optimization. The authors note that exact (global) solution by enumerating sign patterns costs
`2ⁿ` convex problems and is practical only for **about fifteen or fewer assets** — which is the
tractability wall, and it is the same wall the mixed-integer cardinality literature hits.

**Second, the fix is to replace the indicator with its convex envelope, and the envelope is
*interpretable*.** Given trade bounds `−lᵢ ≤ xᵢ ≤ uᵢ`, the largest convex function below `φᵢ` on
that interval is their equation (17):

    φᵢᶜᵉ(xᵢ) = (βᵢ/uᵢ + αᵢ) xᵢ        for xᵢ ≥ 0
             = −(βᵢ/lᵢ + αᵢ) xᵢ       for xᵢ ≤ 0

**A fixed per-trade fee relaxes exactly to a linear per-side rate inflated by (fee ÷ largest
permitted trade).** That is the single most portable line in the paper, and the authors name the
relaxation for what it is: the **ℓ1 relaxation**, the same device as LASSO and basis pursuit.
Because `φᶜᵉ ≤ φ`, the relaxed problem's optimum is a **valid upper bound** on the true optimum,
computable by one convex solve.

## Construction recipe

**The base problem** (their (5)), which is the single-period, ends-in-a-weight-vector form:

    maximize    āᵗ(w + x)
    subject to  1ᵗx + φ(x) ≤ 0            (self-financing, costs paid from the book)
                w + x ∈ S                 (feasible-portfolio set)

with `ā` the expected-return vector and `Σ` the covariance. The budget is written as an
**inequality** deliberately: with `āᵢ > 0` and `φ ≥ 0` the equality and inequality forms have the
same optimum, and the inequality form is convex where the equality form is not. *This choice is
exactly what note `#541` shows to be unsafe once a risk term is present — read the two together.*

**The dual form** (their (6)), which is the one to use when the target book is already chosen and
only the route to it is in question — i.e. the lab's actual rebalance problem:

    minimize    φ(x)
    subject to  āᵗ(w + x) ≥ r_min
                w + x ∈ S

**The feasible set `S`, assembled from pieces that are all linear and so all cheap.** Long-only is
`wᵢ + xᵢ ≥ −sᵢ` with `sᵢ = 0` (their (12)). A per-name cap is `wᵢ + xᵢ ≤ γᵢ·1ᵗ(w + x)`. The
piece worth lifting on its own is their **top-`r` concentration constraint** (their (10)): "no
more than a fraction `γ` of wealth in *any* `r` names" is
`Σᵢ₌₁ʳ (w + x)₍ᵢ₎ ≤ γ·1ᵗ(w + x)`, where `(·)₍ᵢ₎` is the `i`-th *largest* component. Written
naively this is `C(n, r)` inequalities; the paper gives an **exact reformulation in 1 + 2n linear
inequalities** (their (11)) with auxiliary `y ∈ Rⁿ`, `t ∈ R`:

    γ·1ᵗ(w + x) ≥ r·t + 1ᵗy
    t + yᵢ ≥ wᵢ + xᵢ,    i = 1..n
    yᵢ ≥ 0,              i = 1..n

A variance cap is the convex quadratic `(w + x)ᵗΣ(w + x) ≤ σ²max`. Shortfall-probability
constraints are also admitted as convex (second-order-cone) constraints.

**The heuristic that actually produces a sparse trade list** (their §2.4) — four lines, and the
thing to implement:

1. Solve the relaxed problem with `φᶜᵉ`. Call the solution `x⁰`. Its objective is an **upper
   bound** on the global optimum.
2. At iteration `k`, reweight: `φᵢᵏ(xᵢ) = ( βᵢ / (|xᵢᵏ⁻¹| + δ) + αᵢ ) · |xᵢ|`, and solve the
   resulting convex problem.
3. Stop when two successive iterates (approximately) agree; return `x*`.
4. Optionally run one final solve with the sparsity pattern **frozen** and the exact costs
   applied to it (`φᵢ = 0` for the zeroed names, `βᵢ + αᵢ|xᵢ|` for the rest).

The interpretation is that each iteration **amortizes the fixed fee over the previous iteration's
trade size**, so a name that traded a little last iteration faces a steeper rate this iteration
and is pushed to exactly zero. This is iteratively reweighted ℓ1. `δ` is a soft zero-threshold;
a hard threshold is applied at the end. Convergence in **about four iterations or fewer** across
a wide range of problems, and **robust to `δ` over several orders of magnitude** between the value
that distorts the answer and the value that causes numerical trouble. Appendix B proves
convergence and identifies the iteration as finding a local minimum of a log-like concave
function.

**Reported cost of the constraint, in objective terms, and in units of the fee itself** — this is
criterion (iv) of the aim, and the paper's answer is unusually quotable because it is
dimensionless:

| Quantity | Suboptimality, in units of the fixed fee `β` |
|---|---|
| Convex-envelope upper bound, vs. true optimum | order of **`β` for one asset** |
| Reweighted heuristic, vs. true optimum | order of **`β`/10** |
| Ignoring fixed costs altogether | order of **`β × n`** (fee × number of assets) |

So the heuristic recovers the churn-aware solution to within a tenth of one name's fee, at about
one-thousandth the computational effort of exhaustive search, while **churn-blindness costs on the
order of `n` fees** — roughly a factor of `10n` worse than using the heuristic. The bound and the
heuristic can be embedded in branch-and-bound if a certificate is wanted.

## Robustness evidence (qualitative only)

The load-bearing claims are **theorems and constructions, not estimates**: the envelope in (17) is
the convex envelope by definition, the `1 + 2n` reformulation of the top-`r` constraint is proved
in Appendix A, and the heuristic's convergence is proved in Appendix B. These do not require
replication in the sense the rubric means, and they cannot decay.

The *empirical* claims — the three gap magnitudes — are the paper's own numerical experience, and
the authors are explicit about their status. On the 10-asset problem the exact optimum is
available by combinatorial search and the heuristic "nearly coincides" with it; on the 100-asset
problem the exact frontier is not computable, and the argument that the heuristic is near-optimal
rests on the **upper bound and the heuristic being close to each other**, which bounds the
remaining gap without evaluating it. That is an honest construction and the right one, but it
means the 100-name gap is bounded rather than measured. The authors describe the reported
examples as "representative of our computational experience" — i.e. typical-case, not worst-case,
and they say directly that "it seems difficult to provide general estimates of the tightness of
the bound". A worst-case analysis is offered only for a tiny analytic special case, where the
envelope relaxation's suboptimality is `O(β²)` against `O(β)` for naive rescaling.

The reweighting heuristic was **developed simultaneously and independently** by Schattman (2000),
whose numerical results the authors say confirm its performance — a weak form of independent
corroboration. The same reweighting device is standard in statistics and signal processing, which
is corroboration of the *mechanism* rather than of this application.

Scope limits worth stating: the model is **single-period**, the costs are **separable across
names** (the authors flag Grinold's non-separable quadratic model as an alternative they do not
cover), and the illustration is one market and one year. None of that bears on the mathematics.

## Implementability here

**This is directly implementable, and it is the cheaper half of tonight's cluster.**

What fits without adaptation:

- **The cost model matches this lab's schedule term for term.** The protocol charges a per-side
  liquidity-tier rate (the `αᵢ±`) *plus* listing-market transaction taxes that are **asymmetric by
  side** — UK stamp duty and the French/Italian/Spanish FTTs on purchases only, HK stamp duty both
  sides. The paper's `αᵢ⁺ ≠ αᵢ⁻` is exactly that asymmetry, and it is already in equation (7); no
  extension is needed.
- **Long-only is `sᵢ = 0`**, a constraint the model already carries.
- **The ≤25%-per-position cap is their per-name linear constraint**, and the **top-`r`
  concentration constraint (11) is a strictly stronger de-concentration device the lab does not
  currently have** — it caps the weight of the *worst-case* `r`-name subset in `1 + 2n` linear
  inequalities. That is a construction object for `#513`'s filter-then-deconcentrate step, and it
  is the only piece of tonight's cluster that is about *holdings* rather than *trades*.
- **Inputs are a mean vector and a covariance.** Both are computable from the daily closes the
  lab already receives. No fundamentals, no intraday.

The adaptation that matters, and it is a reframing rather than a port. The lab does **not** face a
fixed brokerage fee per name — its cost schedule is proportional. But the `β` term is the right
*model* for something the lab does face: the discrete decision to **add or drop a name from the
held set**. Under protocol v3 positions are held as shares and drift between emitted rows, so a
name entering or leaving the support incurs a full round of spread and tax on its whole position,
while a name that merely drifts incurs only the trade that undoes the drift. **Entering and
exiting are the expensive events; staying is cheap.** That is precisely a fixed charge on support
change, and it is why the [2026-11-27] aim identified support churn rather than `K` as the cost
driver. Calibrate `β` from the lab's own cost schedule as the round-trip charge on a typical
position, not from a brokerage fee.

Two concrete, cheap uses:

1. **The envelope is a one-line screen with no solver at all.** Inflating the per-side rate by
   `β/u` and re-running an existing weighting rule gives the upper bound on what any
   churn-aware construction could achieve. If that bound does not clear the lab's skill bar, the
   whole vein is closed without a trial — and this costs a cost-table edit, not an experiment.
2. **The reweighted heuristic is four convex solves.** Against the protocol's ~0.2-s-per-rebalance
   budget and the `#536` timing finding (a continuous ridge-QP is affordable at ~50 names and not
   at eligible width), the honest reading is: **run it on the screened candidate set, not on the
   full eligible panel.** This is the same screen-then-optimise shape as `#535`, and it composes
   with it directly — `#535` chooses the candidate set, this chooses the trades within it.

Known pitfalls, in order of how likely they are to bite:

- **The budget inequality is a trap when a risk term is present.** Writing `1ᵗx + φ(x) ≤ 0` as an
  inequality is what makes the problem convex, and with a pure return objective it is harmless.
  Note `#541` shows by explicit counterexample that with a *variance* objective the optimizer will
  leave slack in that constraint on purpose — **discarding wealth to lower measured risk**. The
  paper's own formulation is the one `#541` names. Do not implement (5) with a variance objective
  without `#541`'s rescaling.
- **The `β × n` figure is the price of churn-blindness, not a promise about this panel.** It is
  measured on an arbitrary parameter set in one illustrative market. The lab has its own measured
  net-skill-versus-turnover slope and should calibrate against that, not against this.
- **`δ` needs a hard threshold at the end**, and trades left at order `δ` can violate the budget
  by a non-negligible amount. The paper's fix is to zero the names that are zero in two
  successive iterations and let `δ → 0`.
- **The relaxation needs trade bounds `lᵢ`, `uᵢ`** to form the envelope at all — `β/uᵢ` is
  meaningless without `uᵢ`. Under the lab's panel these come from the per-name weight cap and, if
  wanted, from a volume-based participation limit (see `#540`).
- **Determinism and the causality check.** The iteration is deterministic given `δ`, the bounds
  and the solver, but a solver whose tolerance lets it return either of two near-tied sparsity
  patterns will move holdings between the protocol's truncated runs and read as a peek. Fix the
  solver, fix its tolerances, and prefer the frozen-pattern final solve, which removes the
  ambiguity.
- **Single-period.** The model optimizes this rebalance in isolation and has no notion of a trade
  being worth making because of what it enables next period. `#540` is the multi-period treatment
  of the same objects.

## Related

- `#540` (`2026-11-28-the-turnover-limit-as-an-explicit-convex-constraint.md`) — the same authors'
  later framework, where the churn price becomes an explicit **hard bound** `‖z‖₁/2 ≤ δ` rather
  than a fee, and where the single-period problem becomes multi-period. The two notes are the
  **penalty** and **constraint** forms of one object.
- `#541` (`2026-11-28-wasteful-versus-frugal-and-rescaling-risk-by-funds-after-costs.md`) — the
  direct critique of **this paper's equation (5)**, by name. Read it before implementing anything
  here with a risk term in the objective.
- `#535`–`#538` (2026-11-27) — the cardinality cluster. This note is the **trade-side** complement:
  `#535` chooses the support, this prices changing it. `#537`'s support-churn reading rule is the
  finding that made this the binding aim, and `#537`'s owed churn-rate measurement is what
  calibrates `β`.
- `#536` — the strict-gap diagnostic and the 0.2-s timing comparison; both bear directly on
  whether the four-solve heuristic is affordable, and at what width.
- `#513` — filter-then-deconcentrate, whose de-concentration step is the natural home for the
  top-`r` constraint (11).
- `experiments/learnings.md` — the lab's own standing turnover findings (the net-skill-per-turnover
  slope, the cost-bill decomposition, and the repeated refutation of turnover as a route to the
  null gate) are the calibration this note must be read against. Per `#517`, a literature-versus-lab
  tension is **not** to be resolved by preferring the literature; this paper's gap magnitudes are
  from an arbitrary parameter set and carry no authority over the lab's measurements.
