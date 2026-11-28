---
title: "Multi-period trading via convex optimization — the turnover limit written as ‖z‖₁/2 ≤ δ, its soft-constraint form, the trading-aversion knob whose reciprocal is an amortization horizon, volume-relative trade caps, and the 3/2-power cost model with explicit buy/sell asymmetry"
authors: Boyd, Busseti, Diamond, Kahn, Koh, Nystrup, Speth
year: 2017 (volume dated 2016; DOI registered 2017)
venue: "Foundations and Trends in Optimization 3(1), 1–76 — a peer-reviewed monograph series. An optimization venue rather than a finance journal, so not one of the rubric's tier-1 names; graded tier 2 on venue. Three of the seven authors are BlackRock practitioners, which puts part of its authority in the rubric's tier-3 practitioner band as well."
url: https://doi.org/10.1561/2400000023
citations: 170 (Semantic Scholar by DOI, checked 2026-11-28, resolved on the first call)
sample_period: "2012–2016. Five years of daily data, January 2012 through December 2016, used for the paper's illustrative back-tests only. The authors state they do not address forecasting at all, so the data exercise the construction rather than any signal."
markets: "US only. Components of the S&P 500 as of December 2016, restricted to names continuously traded over the window — a restriction the authors themselves flag as introducing survivorship bias, with a citation. Daily closes and volumes from Quandl; the federal funds overnight rate as the cash return."
tier: "A. Peer-reviewed monograph, 170 citations, cost-aware as its central subject, and the constructions are specified completely enough to re-implement (with a companion open-source library). The core content is again mathematical — convex formulations, not estimates. Three honesty markers earn the grade: the authors flag their own survivorship bias, state plainly that they know of no empirical test of their specific cost model, and describe the objective's parameters as 'knobs' tuned by back-testing rather than as estimated quantities. Held at A rather than qualified because its empirical section makes no return claim it asks to be believed; what it demonstrates is a trade-off surface."
validation_overlap: false
published_post_2018: false
read: "Full text of the author-hosted PDF, `web.stanford.edu/~boyd/papers/pdf/cvx_portfolio.pdf`, HTTP 200 on the first request (756 KB, 79 pages → 150.5 KB of text via `pdftotext -layout`; 1,088 instances of ' the ', zero `()`-dropout, no ASCII shift). Sections 1–7 intact; the LaTeX ‖·‖ glyphs extract as `k·k`, noted so the equations below are not misread. Every numbered equation and every constraint cited was read in place."
anti_lookahead_note: "The paper's §7 back-test tables report active return, active risk, transaction cost and turnover by rebalancing frequency over a dated window. NONE of those figures is recorded here — not as a level, a ratio, a ranking or a direction. What is recorded is the SHAPE of the trade-off (which quantity moves against which as a knob is turned) and one scale-invariance that is a property of the arithmetic rather than of the sample: turnover is fixed by the rebalancing schedule while the cost of that turnover scales with book size. The sample window 2012–2016 does not touch the lab's 2018–2023 validation split; the frontmatter's sample_period is the only date recorded. Nothing in the source is post-2023."
---

## Access

One request, same channel as `#539`: the `web.stanford.edu/~boyd/papers/` flat directory, via the
per-paper landing page `cvx_portfolio.html`. Both of tonight's Boyd-group primaries came off one
directory listing in two requests total, which is the cleanest the aim's named-primary channel has
ever run. A companion open-source library is referenced by the paper; it was **not** fetched —
tonight's budget was for the literature, and the formulations in the text are complete without it.

## Mechanism

This is not a return mechanism. It is the **turnover constraint stated explicitly inside the
selection problem** — verbatim the object the [2026-11-27] aim named, and the aim's detector had
returned zero hits on it across the whole folder.

The framing that makes it work is to carry **two** vectors per period rather than one. Holdings
in dollars are `hₜ`; book value is `vₜ = 1ᵗhₜ`; weights are `wₜ = hₜ/vₜ`. Trades in dollars are
`uₜ`, and **normalized trades** are `zₜ = uₜ/vₜ`, dimensionless like the weights. The post-trade
book is `wₜ + zₜ`. Then the definition the whole note turns on:

> **Turnover in period `t` is `‖(zₜ)₁:ₙ‖₁ / 2`** — half the ℓ1 norm of the non-cash normalized
> trades, expressed as a fraction of book value.

The halving is because every dollar of turnover appears twice, once as a sale and once as a
purchase. Written this way turnover is a **convex function of the decision variable**, which is
the entire reason a bound on it is cheap: `‖z‖₁/2 ≤ δ` is a convex constraint, so it can be added
to a convex portfolio problem and the problem stays convex and stays solvable "quickly and
reliably". Where the cardinality literature's support constraint destroys convexity (`#535`–`#538`)
and where a fixed per-trade fee destroys it (`#539`), **a bound on total turnover does not.** That
asymmetry is the single most useful thing in this note: *how much* of the book may be replaced is
a cheap constraint; *which* names may be replaced is an expensive one.

The economic content of the constraint is the same as the fee's — trading costs money and the
estimates driving the trade are noisy — but its *status* differs. A fee says "pay for churn"; a
bound says "churn is capped whatever the signal claims". The bound is therefore the right object
when the forecast is suspect, which is the lab's situation by construction.

## Construction recipe

**The cost model** (their (2.2)), separable across names, with `x` a dollar trade amount:

    φᵢ(x) = a|x| + b σ |x|^(3/2) / V^(1/2) + c x

- `a` — **one half the bid-ask spread** as a fraction of price, plus any commission linear in
  value. Unitless. This is the lab's per-side liquidity tier.
- `b σ |x|^{3/2} / V^{1/2}` — **market impact**. `V` is the period's total dollar volume for the
  name, `σ` its recent price volatility. The rule of thumb behind it: trading one day's volume
  moves price by about one day's volatility, which puts `b ≈ 1`. The 3/2 power is, the authors
  say, "widely known and employed by practitioners".
- `c x` — **asymmetry**, and note it is *signed*, not absolute. `c = 0` means buying and selling
  cost the same; `c > 0` makes selling cheaper than buying. Cost can go negative if `|c| > |a|`.

**The trading constraints** (their §4.5), which are the aim's target and are quoted in full
because each is two symbols:

| Constraint | Form |
|---|---|
| **Turnover limit** | `‖(zₜ)₁:ₙ‖₁ / 2 ≤ δ` |
| **Participation limit** (trade ≤ fraction of market volume) | `\|(zₜ)₁:ₙ\| ≤ δ (Vₜ / vₜ)`, elementwise |
| No-buy on name `i` | `(zₜ)ᵢ ≤ 0` |
| No-sell on name `i` | `(zₜ)ᵢ ≥ 0` |
| No-trade on name `i` | both of the above |

Holding constraints (§4.4) restrict `wₜ + zₜ` instead and cover long-only, per-name caps and
factor neutrality. Trades in non-cash names are **exact** constraints because trades execute in
full; only the cash leg is approximate, because the cost of the trade is estimated.

**The soft-constraint conversion** (their §4.6), which is the move that makes any of this
practical. Any constraint `h(x) ≤ 0` can be dropped from the feasible set and added to the
objective as a penalty `γᵗ(h(x))₊`, with `γ > 0` a priority vector; an equality `h(x) = 0` becomes
`γ‖h(x)‖₁`. For large enough `γ` the constraint holds exactly; for smaller `γ` it is "violated only
when it needs to be". So the turnover *bound* and a turnover *penalty* are the same object at two
settings of one parameter — which is what lets a construction fall back gracefully instead of
going infeasible.

**The trading-aversion knob, and its one genuinely illuminating reading.** Scale the whole cost
function by `γ_trade`. Raising it suppresses turnover, lowering it raises turnover. The reading:

> **`1/γ_trade` is the number of periods over which the transaction cost is amortized.**

That converts an arbitrary penalty weight into a quantity with units — a holding horizon. If a
trade's edge is expected to persist `m` periods, `γ_trade ≈ 1/m` is the self-consistent setting,
and the knob stops being a free parameter to sweep. The authors note two related levers: scaling
the spread term `a` up makes trades **sparser** (whole periods with no trade in a name), and
scaling or adding a quadratic term discourages **large** trades specifically. Sparsity in time and
sparsity in size are separate knobs.

**Single-period form** (§4.1–4.3): maximize estimated return minus risk minus transaction and
holding cost over `zₜ`, subject to the holding and trading constraints. **Multi-period form** (§5):
plan a sequence of trades over a horizon using forecasts, **execute only the first**, re-plan next
period. The authors identify this as model predictive control, and the single-period case as
Markowitz. The only non-convexity in the whole framework is the self-financing constraint, which
they handle as an approximation.

**What the trade-off costs, in objective terms** (§7, criterion (iv) of the aim). The paper's
demonstration is a sweep over **rebalancing frequency** — daily, weekly, monthly, quarterly,
annually, never — reporting active return, active risk, transaction cost and annualized turnover
for each, at two book sizes. The structure of the result, with no figures carried across:

- **Rebalancing frequency trades transaction cost against tracking (active) risk, monotonically
  and in opposite directions.** Rebalancing less often costs less and tracks worse; the
  buy-and-hold corner is cheapest and tracks worst. This is a frontier, not a sweet spot, and the
  paper presents it as the object to choose a point on.
- **Turnover is a property of the rebalancing schedule alone; the *cost* of that turnover scales
  with book size.** The same schedule produces the same turnover at either book size while the
  cost differs — an arithmetic scale-invariance, not a sample finding. The practical consequence:
  the *cost-free* parts of a schedule's trade-off can be reasoned about independently of size, and
  only the cost column needs a size assumption.
- Active risk does not vanish even at the most frequent rebalancing, because the **variability of
  the transaction cost itself** enters the return. Charging costs adds a risk term, not only a
  level shift.

## Robustness evidence (qualitative only)

Load-bearing claims are again **constructions and convexity statements**, which are proved or
immediate and cannot decay: the turnover definition, the convexity of every listed constraint
(their §4.7 enumerates them and names the single exception), the soft-constraint equivalence, and
the MPC structure. The framework's lineage is strong — Markowitz for the single-period case,
model predictive control for the multi-period case — and the monograph's contribution is explicitly
presentational: to put both in "one simple framework, giving a clear description of the development
and the approximations made".

The **cost model is the weak point, and the authors say so themselves**: "We are not aware of
empirical tests of the specific transaction cost model (2.2)", while citing four empirical works
that validate similar models and in particular support the **3/2 power**. Note `#541` reaches the
same `1+γ` form with `γ = 0.5` from an independent literature, so the exponent has
cross-source agreement even though this particular parameterization does not have a direct test.
The impact coefficient `b` is said to be fitted to realized-cost data in practice — which the lab
cannot do.

Three honesty markers, all in the authors' own voice, and all of which should *lower* how much
weight the empirical section carries: they **flag their own survivorship bias** (continuously
traded names only, with a citation to the problem); they could not source bid-ask data and so used
**one flat spread for every name and every period**, with flat holding costs too; and they describe
the objective's parameters as **"knobs" to be turned until the trading behaviour is one "we like",
as verified by back-testing** — which is, stated plainly, a multiple-testing exposure, and the
paper makes no correction for it and claims none. The §7 numbers should be read as a demonstration
that the machinery runs and produces a sensible frontier, not as evidence about any strategy.

Scope limits: **one market, one window, large-cap only**; the forecasting problem is explicitly out
of scope ("we do not address a critical component… the predictions"); costs are separable across
names, so cross-impact is not modeled; and the authors devote a section (§2.7) to listing what the
model leaves out.

## Implementability here

**The turnover limit is implementable immediately and is the cheapest construction object in
tonight's cluster.** It is one convex constraint on a quantity the protocol already computes.

What ports without adaptation:

- **`‖z‖₁/2 ≤ δ` needs nothing the lab lacks.** Turnover is already the protocol's own charged
  quantity and already the axis the lab's standing findings are expressed on. Pre-registering a
  turnover *bound* rather than forecasting a turnover *level* is a strictly better-posed version of
  what the lab already does — the pre-registration becomes a constraint the construction cannot
  violate instead of a prediction that can miss.
- **The participation limit `|z| ≤ δ(V/v)` is computable from `aux["dollar_volume"]` directly.**
  This is the one constraint in tonight's whole cluster that uses the volume panel, and it is the
  natural formal home for the lab's liquidity-tier concern: rather than paying 40 bps on a thin
  name, cap the trade at a fraction of its dollar volume. Volume is **not** forward-filled and is
  NaN on foreign holidays, so the cap needs a trailing median rather than a point value — which is
  exactly how the protocol builds its own liquidity tiers, so the same estimator serves.
- **The cost model's `c x` asymmetry term is the lab's tax schedule.** UK stamp duty and the
  continental FTTs are purchase-only; HK is both sides. A signed `c` per name, set from the listing
  market, reproduces that, and `#539`'s `αᵢ⁺ ≠ αᵢ⁻` is the same thing in per-side form.
- **Long-only and the 25% cap are holding constraints**, already in §4.4, already linear.
- **`σ` for the impact term is reachable from the high/low panel** via the range estimators in
  `strategies/lib/features.py` — the paper's own `σ` proxy is `|log(p_open) − log(p_close)|`, which
  the lab can compute and better.

The adaptations that matter:

- **Use the soft form, not the hard bound, for a first trial.** A hard `δ` can make the problem
  infeasible on a date when the eligible set shifts sharply, and an infeasible rebalance is a
  failed trial rather than a result. The penalty `γ(‖z‖₁/2 − δ)₊` degrades instead of failing.
- **Set `γ_trade` from a holding horizon, not by sweeping it.** The `1/γ_trade = m periods`
  reading is the discipline here: pick `m` from the signal's own decay, state it in the hypothesis,
  and do not tune it. Sweeping `γ_trade` across a grid is a multiple-testing cost the lab's
  deflated-Sharpe bar will charge for, and the paper's own practice — knobs turned until the
  behaviour is liked — is precisely what the lab's protocol exists to prevent. **This is the
  clearest case in the cluster where the source's methodology is one the lab must *not* copy.**
- **Prefer the single-period form.** The multi-period/MPC version needs forecasts of future
  returns, volumes and volatilities at every horizon step, multiplies the solve cost by the horizon
  length, and is checked against the protocol's ~0.2-s-per-rebalance budget and `#536`'s timing
  finding. The single-period form with a turnover constraint captures the object the aim asked for;
  MPO is a later question, and the paper's own §5.4 concedes MPO's gain over SPO is modest unless
  there is genuine structure in the forecasts' time profile.
- **Drop the market-impact term, or keep it only as a deterrent.** `b` cannot be calibrated here —
  it requires realized-cost data the lab does not have, and the lab's cost schedule already charges
  a liquidity tier that plays the same role. Keeping `b` as an uncalibrated free parameter would
  add a knob without adding information. If large trades need discouraging, the authors' own advice
  applies: add a quadratic term as a *deterrent*, acknowledged as not a cost model.

Known pitfalls:

- **Scale-free turnover, size-dependent cost.** The protocol does not model a book size, so the
  impact term is unidentified by construction and only the spread-and-tax part of the cost is
  real here. State that when quoting any cost figure from this framework.
- **Charging costs adds variance, not just a level shift.** Cost variability enters the return
  series, so a cost-aware book's risk is not its gross risk minus a constant. The lab measures
  Sharpe net of costs, so this is already in its numbers, but it bears on any attempt to predict
  net skill from gross skill and a turnover estimate: the relation has a variance term, not only
  the slope the lab has measured.
- **`δ` is a weight-fraction, not an annual rate.** The protocol's standing turnover figures are
  annualized multiples; `δ` here is per-period and one-sided-halved. Converting between them needs
  the rebalance count, and getting that wrong by a factor of 12 is the obvious failure mode.
- **Determinism.** A convex solver at loose tolerance can return different near-tied optima across
  the protocol's truncated causality runs and read as a peek. Fix the solver and its tolerances.
- **Survivorship and the eligible panel.** The paper's own illustration restricts to continuously
  traded names; the lab's panel is point-in-time and must **not** be filtered that way. A name
  leaving the eligible set is a forced trade the turnover bound must have room for — budget for it,
  or the constraint will bind on involuntary exits and block voluntary ones.

## Related

- `#539` (`2026-11-28-fixed-per-trade-costs-and-the-reweighted-l1-trade-sparsity-heuristic.md`) —
  the same group's earlier single-period paper. That one **prices** churn with a fee and needs a
  non-convex relaxation; this one **bounds** turnover and stays convex. The pair is the penalty
  and constraint form of one object, and the convexity contrast between them is the cluster's
  central finding.
- `#541` (`2026-11-28-wasteful-versus-frugal-and-rescaling-risk-by-funds-after-costs.md`) —
  independently reaches the same 3/2-power impact form, and supplies the correction to the
  self-financing treatment that both Boyd-group papers write as an inequality.
- `#535`–`#538` (2026-11-27) — the cardinality cluster. The asymmetry this note establishes is the
  answer to the question `#538` left open: a bound on *how much* of the support turns over is
  convex and cheap, while a bound on *which* names are held is not. `#537`'s owed support-churn
  measurement is what sets `δ`.
- `#536` — the 0.2-s timing comparison; decides whether the single-period solve is affordable at
  eligible width or needs `#535`'s screened set first.
- `#508`, `#510`, `#511` — the shortfall LP and its free pre-trial solves; the soft-constraint
  device in §4.6 applies to those formulations unchanged and is the graceful-degradation route if
  they prove infeasible on some dates.
- The participation limit above is the first construction this folder has recorded that makes
  direct use of `aux["dollar_volume"]` as a *constraint* rather than as a signal — the
  `liquidity-volume` family's panel put to a construction use.
- `experiments/learnings.md` — the standing turnover findings, including the repeated refutation of
  turnover as a route to the null gate and the measured net-skill-per-turnover slope. Per `#517`,
  do not resolve a tension by preferring the literature: this paper reports a trade-off *shape* on
  one market with a flat assumed spread, and the lab has measured the slope on its own panel.
