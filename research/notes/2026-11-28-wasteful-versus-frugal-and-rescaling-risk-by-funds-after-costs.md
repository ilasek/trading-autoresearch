---
title: "Rebalancing with convex transaction costs — the WASTEFUL optimum that discards wealth to lower measured risk, the rescaling of the risk term by funds remaining after costs, the fractional program it creates and its exact convex equivalent, and the proof that a frugal optimum always exists"
authors: Mitchell, Braun
year: 2013 (manuscript dated 14 September 2011)
venue: "Optimization Methods and Software 28(3), 523–542 — peer-reviewed. An optimization venue, not a finance journal; graded tier 2 on venue and not lifted by citation count, which is modest."
url: https://doi.org/10.1080/10556788.2012.717940
citations: 26 (Semantic Scholar by DOI, checked 2026-11-28); 21 (Crossref `is-referenced-by-count`, same date). Both resolved on the first call.
sample_period: "None. The paper is analytical: its results are six theorems and a two-asset worked counterexample with assumed parameters (expected end-of-period values, a diagonal covariance, a flat 2% cost rate). No market data is used anywhere, so there is no sample, no back-test and no performance claim of any kind."
markets: "None — not an empirical paper. The worked example uses two abstract assets, A and B."
tier: "B. Peer-reviewed and the central results are theorems with proofs given in full, which is the strongest form of evidence for a claim of this type and cannot decay. Held below A on three counts the rubric cares about: the citation count is modest (26); there is no empirical content at all, so nothing about magnitudes on real data is established; and the paper is a single-contribution methods note whose scope is one modelling defect and its repair. The absence of a return claim is not a gap here — the paper makes none — but it does mean the note's value to this lab is corrective rather than generative."
validation_overlap: false
published_post_2018: false
read: "Full text of the author-hosted PDF, `mitchjrpi.github.io/papers/trans_marketimpact_rescale.pdf`, HTTP 200 on the first request (276 KB, 24 pages → 72.2 KB of text via `pdftotext -layout`; 421 instances of ' the ', zero `()`-dropout, no ASCII shift). The abstract, §§1–4 including all six theorem statements and their proofs, and the market-impact and piecewise-linear subsections were read in place. The published Optimization Methods and Software version was not fetched (Taylor & Francis closed for this DOI); section and equation numbering below is the author manuscript's."
anti_lookahead_note: "There is nothing to withhold: the paper contains no market data, no sample window, no back-test and no performance figure. The numbers quoted below (the two-asset example's 6.4% discarded wealth and its three objective values) are outputs of a closed-form example with author-assumed inputs and carry no calendar reference whatsoever. Nothing in the source is post-2023."
---

## Access

One request. The channel is **`mitchjrpi.github.io/papers/`**, an **author GitHub Pages flat
directory**, reached after the faculty page named in the paper's own header
(`www.rpi.edu/~mitchj`) returned `HTTP 000` — the host has migrated. Nominated, and it is the
third distinct instance of the flat-paper-directory rule paying out in one session alongside
`web.stanford.edu/~boyd/papers/`. The general lesson, now well supported: **when a paper's
printed faculty URL is dead, try the same academic's GitHub Pages before any search engine** —
`<user>.github.io/papers/` is where migrated directories land, and search surfaced it on the
first query.

## Mechanism

This is not a return mechanism. It is a **modelling defect and its repair**, and the defect is
present in the formulation this folder admitted tonight as `#539`. It is the reason the three
notes had to be read together.

**The setup.** Minimize risk subject to a return floor, with proportional costs charged on the
rebalance from an existing book `x̄` to a new book `x`. Costs must be paid out of the book, so the
budget is `eᵗx + c(x − x̄) = 1`. That equality is **nonlinear and non-convex**, so the standard
move — the one `#539` makes explicitly, and which Mitchell and Braun cite Lobo et al. by number
for — is to **relax it to an inequality**:

    minimize    ½ xᵗQx
    subject to  µᵗx ≥ E₀
                eᵗx + c(x − x̄) ≤ 1          ← relaxed to ≤ for convexity
                Ax ≤ 0

**The defect.** With a *return* objective the relaxation is harmless: more wealth invested is more
return, so the constraint binds on its own. With a **risk** objective it is not, because
**discarding wealth reduces measured risk.** The optimizer discovers it can leave slack in the
budget constraint — throwing money away — and thereby buy a lower variance. The authors name the
two cases:

> **Definition.** A feasible allocation `x` is **wasteful** if `eᵗx + c(x − x̄) < 1`. Otherwise it
> is **frugal**.

Their §2.1 counterexample is two assets, a diagonal covariance `Q = diag(1, 0.3)`, flat 2% costs,
wealth initially split evenly, and a return floor `E₀ = 1.1`. The relaxed model's optimum
**discards approximately 6.4% of wealth** — it sells 0.2215 of asset A while buying only 0.1498 of
asset B, pocketing the difference as slack rather than investing it. Objective values: 0.1154 with
no costs, **0.1021 for the wasteful optimum**, 0.1129 for the best frugal solution. The wasteful
"optimum" is thus *better* on the stated objective than the frugal solution, which is the point —
it is not a solver failure but the correct answer to a mis-specified problem. The authors call it
"clearly not an attractive practical strategy".

A second, related pathology from the same relaxation: if buy and sell variables are introduced
separately (the standard device for making a piecewise-linear cost convex, and again what `#539`
does) **without a complementarity restriction between them**, the optimum may both buy and sell
the same name in one rebalance — paying the spread twice on a round trip to nowhere. The same
example exhibits it.

**The repair, and it is conceptually simple.** Measure risk **per dollar actually invested**, not
per dollar nominally held. Rescale the risk term by the funds remaining after costs are paid.
Discarding wealth then no longer lowers the objective, because the objective is now a ratio in
which the discarded wealth appears in the denominator. The cost of this is that the objective
becomes a **ratio of convex functions** — a fractional program — and the contribution of the paper
is that this costs essentially nothing computationally.

**The authors' own argument for why the rescaling is not merely a patch**, which is the deepest
sentence in the paper and the one most relevant to this lab:

> Transaction costs are **deterministic**, given the choice of portfolio. Returns and covariances
> are **stochastic**. "These different elements should be handled differently, and this suggests
> that transaction costs should be emphasized to a greater extent" than the relaxed model gives
> them.

A cost is a known quantity; an expected return is an estimate. Treating them as commensurable
terms in one objective implicitly trusts the estimate as much as the arithmetic. The rescaling
gives the known quantity its proper weight.

## Construction recipe

**The transformation** (Charnes–Cooper, extended by Schaible to ratios of convex functions).
Introduce

    t := 1 / (eᵗx),        x̂ := t x

Because the cost function `c(·)` is non-negative, `t ≥ 1` always. Multiply the constraints through
by `t` and add `eᵗx̂ = 1` to encode the definition of `t`. The fractional program becomes the
**convex quadratic program** (their (12)):

    minimize over (x̂, t)   ½ x̂ᵗQ x̂
    subject to              µᵗx̂ − E₀ t ≥ 0
                            eᵗx̂ + ĉ(x̂, t) − t ≤ 0
                            eᵗx̂ = 1
                            Ax̂ ≤ 0

where `ĉ(x̂, t) := t · c( x̂/t − x̄ )`. Recover the answer by **rescaling back**: `x* = x̂*/t*`.

The whole recipe is: *add one scalar variable `t`, multiply the constraints by it, normalize
`eᵗx̂ = 1`, solve, divide by `t*`.* The resulting problem is **of size comparable to the model with
no transaction costs** — one extra variable. That is the paper's practical claim and it is the
reason the repair is free.

**The guarantees**, all proved:

| | Statement |
|---|---|
| **Theorem 4** | If the return constraint has a strictly positive KKT multiplier at the optimum, the cost constraint holds at **equality** — the optimum is frugal automatically. |
| **Theorem 5** | **A frugal optimal solution always exists**, even when the return constraint is inactive, and it is found efficiently (reduce `t` at fixed `x̂`: the objective is unchanged and the return slack only grows). |
| **Theorem 6** | Problem (12) **is convex** — `ĉ(x̂, t)` is proved to have a subgradient everywhere for `t > 0`. |

The authors note that the proofs of Theorems 4 and 5 **do not use the structure of the objective**,
so both results hold with `½x̂ᵗQx̂` replaced by any other risk measure `g(x̂)`. §4.5 confirms the
rescaling carries over to other risk measures, and §4.1–4.2 give the piecewise-linear and
(piecewise-)quadratic cost cases.

**Market impact** (§4.3), reached independently of `#540` and agreeing with it:

    c(x − x̄) = Σᵢ κᵢ |xᵢ − x̄ᵢ|^(1+γ),      usually γ = 0.5

i.e. the **3/2 power**, with per-name `κᵢ` and the generalization to separate `κᵢ⁺`, `κᵢ⁻` for buy
and sell explicitly allowed. The constraint is rendered as second-order cone constraints by the
standard epigraph trick — for `γ = 0.5`, `(xᵢ − x̄ᵢ)^1.5 ≤ wᵢ` becomes
`(xᵢ − x̄ᵢ)² ≤ u wᵢ`, `u² ≤ (xᵢ − x̄ᵢ)`, `u ≥ 0` — and the paper gives the analogous SOC system for
the rescaled variables.

**What the constraint costs, in objective terms** (criterion (iv)). Two statements, both
qualitative and both dateless:

- **Raising the cost rate shifts the whole efficient frontier right** — more risk for the same
  return per dollar invested. The authors' phrasing: "Increased transaction costs reduce
  investment choice." Costs do not merely subtract a level; they shrink the attainable set.
- **The gap between the wasteful and the frugal optimum is the price of the mis-specification**,
  and in the worked example it is a meaningful fraction of the no-cost objective. The frugal
  solution sits much closer to the no-cost optimum than the wasteful one does — in that example it
  is a pure rescaling of the no-cost optimum.

And the tractability price of the *alternative* route, which is the aim's question answered
negatively and is worth recording as a boundary:

> If costs include a **fixed charge per transaction**, the modelling options are to **bound the
> number of transactions** or to **penalize** it. Either gives a **mixed-integer nonlinear
> program**, and "the presence of the integrality restriction makes the formulation far harder to
> solve than the one presented in this paper."

So: a bound on *how many* names may be traded is mixed-integer and hard; the convex-cost
formulation with rescaling is one extra variable and easy. That is the same convexity frontier
`#540` draws from the other side.

## Robustness evidence (qualitative only)

The evidence is **six proved theorems and one closed-form counterexample**, which is the
appropriate and strongest form of support for a claim that a formulation is defective and that a
transformation repairs it. None of it can decay, none of it is sample-dependent, and the
counterexample is checkable by hand in a few minutes — the single most verifiable claim admitted
this session. The transformation itself rests on Charnes–Cooper (1962) and Schaible's extension to
convex ratios, both long-established.

The paper situates itself carefully against neighbours, which is a methodology-honesty marker: it
distinguishes its treatment from Adcock–Meade (cost term added to the quadratic objective, risk
measured *before* costs are paid, flat cost rate), from Best–Hlouskova (costs netted off expected
returns, which implicitly assumes costs are paid at period end and earns a return on money spent
on costs — the authors note the constraint needs modifying if costs are paid up front), and from
Konno–Wijayanayasake and Yoshimoto. The authors' own earlier paper (Braun and Mitchell) handled
the same problem via a quadratic program with complementarity constraints and an SDP relaxation,
and they state plainly that the combinatorial structure there makes it hard to solve — i.e. they
report their own prior approach as the worse one.

What the paper does **not** establish, and this is the whole of its limitation: **no magnitude on
real data.** How large the wasteful-versus-frugal gap is on an actual panel, at actual cost rates,
with an actual covariance estimate, is simply not addressed. The 6.4% figure is one contrived
two-asset example chosen to make the defect visible, and the authors present it as an existence
demonstration rather than as typical. The modest citation count (26) means this has not been
independently stress-tested either. **Treat the defect as proven and its size here as unknown** —
which is exactly the shape `#517` prescribes for a literature claim the lab can measure itself.

## Implementability here

**This note's value is corrective, and it is a free measurement rather than a trial.**

The direct and immediate use: **this is a bug class to check for, not a strategy to test.** Any
construction the lab builds from `#539` or `#508`/`#510`/`#511` — anything that minimizes a risk
or tracking-error objective while charging costs from the book through an **inequality** budget
constraint — can silently produce a wasteful solution. The diagnostic is one line and costs no
trial:

> After solving, check whether the budget constraint binds: is `eᵗx + c(x − x̄)` equal to 1, or is
> there slack? Slack means wealth is being deliberately discarded and the weights are not what
> the objective claims.

Under protocol v3 a wasteful solution would show up as an **unexplained cash position** — the book
holding cash it was not told to hold, because dumping wealth into cash lowered measured variance.
Since v3 pays the T-bill rate on uninvested cash and measures Sharpe in excess of it, cash parked
this way earns the benchmark rate and contributes no excess return while damping variance. **A
construction could therefore score as low-risk while being partly a cash fund, and the lab's
existing screens would not obviously flag it.** That is the concrete hazard, and checking for it is
free.

What ports:

- **The rescaling itself is one extra scalar variable.** If the lab builds any cost-charging
  optimizer, use form (12) rather than the relaxed inequality form. It is convex (Theorem 6),
  comparable in size, and comes with the frugality guarantee (Theorem 5). There is no reason to
  implement the defective version once this is known.
- **Theorems 4–5 hold for any risk measure**, so this applies to the shortfall-LP line
  (`#508`/`#510`/`#511`) and to tracking-error objectives (`#507`'s enhanced-indexation cluster),
  not only to variance.
- **The complementarity warning is a cheap assertion to add**: no name should be both bought and
  sold in one rebalance. If a construction's trade vector ever shows that, the formulation is
  wrong. This is checkable on stored weights with no solver at all.
- **Inputs are a covariance and a mean**, both from daily closes. No fundamentals.
- **The 3/2 impact form with asymmetric `κ⁺`, `κ⁻`** is the same object as `#540`'s, so the lab's
  purchase-only stamp duties and FTTs fit either parameterization.

Known pitfalls:

- **The rescaled objective is risk *per dollar invested*, which changes what the number means.**
  Comparing a rescaled objective value against a previously recorded un-rescaled one is comparing
  two different quantities. Any re-measurement must re-run both sides.
- **`t` must be bounded away from zero** for the convexity proof (which assumes `t > 0`); `t ≥ 1`
  holds automatically since costs are non-negative, but a solver allowed to wander near `t = 0`
  will misbehave. Constrain it.
- **This does not make the lab's problem convex if a cardinality constraint is also present.** The
  rescaling fixes the *wastefulness* defect; it says nothing about support selection, and the
  paper is explicit that bounding the number of transactions remains mixed-integer and "far
  harder". Combining `#535`'s `K`-name support with this rescaling is **not** a convex problem.
- **Low citation count.** 26 is thin. The theorems stand on their own proofs, but the claim that
  this defect *matters in practice* has not been independently examined, and the lab should not
  import a belief about its size.
- **The paper offers no empirical magnitude, so do not quote 6.4% as an expectation.** It is one
  two-asset example with assumed inputs, constructed to exhibit the phenomenon.

## Related

- `#539` (`2026-11-28-fixed-per-trade-costs-and-the-reweighted-l1-trade-sparsity-heuristic.md`) —
  **the formulation this note corrects, by name.** Mitchell and Braun cite Lobo et al. explicitly
  and show that for their example the Lobo-style model's optimum discards assets. Read `#539`'s
  equation (5) and this note's Definition together; `#539`'s implementability section carries the
  cross-warning.
- `#540` (`2026-11-28-the-turnover-limit-as-an-explicit-convex-constraint.md`) — reaches the same
  3/2-power impact form independently (cross-source agreement on the exponent), and writes the
  self-financing constraint as the same inequality, so the same caution applies to it. Its
  soft-constraint device is the graceful alternative where (12) would be infeasible. Together the
  three notes draw one **convexity frontier**: turnover *volume* bounds are convex and cheap
  (`#540`); cost *rescaling* is convex and cheap (this note); support *cardinality* and transaction
  *counts* are mixed-integer and expensive (`#539`, `#535`–`#538`).
- `#535`–`#538` (2026-11-27) — the cardinality cluster, and specifically `#538`(a)'s cost refusal.
  This note sharpens why that refusal is not transferable: it came from a long–short book at ±10
  bounds with a 50-bps charge, and the *formulation* there may itself have been the relaxed,
  waste-permitting kind. `#537`'s owed support-churn measurement remains the thing that decides it.
- `#508`, `#510`, `#511` — the shortfall LP and its free pre-trial solves. Theorems 4–5 apply to
  them unchanged because the proofs do not use the objective's structure; the frugality check
  belongs in those solves.
- `#517` — the instruction not to resolve a literature-versus-lab tension by preferring the
  literature. It applies in an unusual direction here: the *defect* is proved and should be
  believed, while its *magnitude* is unmeasured and must not be imported.
