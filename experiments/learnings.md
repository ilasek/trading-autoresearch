# Distilled Learnings

Read this before proposing any hypothesis. Add to it when a pattern repeats
across experiments; prune entries that later evidence contradicts.

> **Protocol v3 since 2026-10-08.** Only the entries under "Protocol v3 learnings" at the foot of
> this file were measured under v3; everything above it was not. Entries above
> the v2 section were measured under protocol v1, on today's ~140 surviving constituents; the
> v2 section was measured on the point-in-time panel but with v2's execution model (fills at
> the signal's own close, free drift, one flat cost, no cash rate), which v3 replaced
> because it flattered exactly the short-horizon books v2 found (see
> `reports/protocol-v3-methodology.md`). Treat every entry as a hypothesis to re-measure
> under v3, not as a result.

## Data & methodology caveats (permanent)

- **Survivorship bias**: the universe is today's constituents. Single-stock alpha
  (especially momentum/quality tilts on stocks) will look better than it was.
  ETF-level strategies are the most trustworthy results in this repo.
- **Free daily data**: Yahoo-adjusted closes; no intraday, no fundamentals, no
  point-in-time constituents. Costs are modeled at 15 bps/side — strategies whose
  edge dies below ~30 bps round-trip are not robust here.
- **Every trial raises the bar**: the deflated-Sharpe benchmark grows with the
  trial count in `experiments/trials.jsonl`. Sweeping parameters wastes shared budget —
  test ideas, not knobs.
- **The stored price LEVEL and volume LEVEL are not causal** (measured 2026-10-21/22, filed as an
  engine issue; full entry at the foot of this file). Yahoo's bars are dividend- and split-adjusted
  **as of the fetch date**, so `adj_i(t) = raw_i(t) * D_i(t)` with `D_i(t)` the product of every
  distribution factor *after* `t`. That factor cancels in every ratio of two prices inside the
  visible window and is swamped in every trend, and it **dominates the level**: the log price level
  scores a within-region rank IC of **-0.0878 (t -12.59)** and a top-100 train skill of **+0.163**,
  both records here, and `causality_check` cannot see it because hiding the tail of the frame does
  not change stored numbers. **A candidate may use ratios, returns and trends of the stored panels;
  it may not use their levels, and may not orthogonalise against a level.** `dollar_volume =
  close x volume` keeps the dividend half of the factor (the split half cancels), which accounts for
  Amihud's whole measured IC.

- **A flagged remote branch is two different problems, and one diff tells them apart**
  (distilled 2026-11-15 after the eighth session the step-0 banner has cost or nearly
  cost: 2026-08-31, 09-02, 09-04, 10-22, 10-22/23, 10-24, 11-03/04, 11-15). Every nightly
  container is created on a fresh per-run branch, so `git branch -r --no-merged
  origin/main` accumulates pointers forever and flags **both** real strands and already-landed
  commits that were re-applied under a new hash. Two commands separate them before any
  prose is written: `git diff origin/main <branch> --numstat` — **0 insertions means the
  branch holds nothing `main` lacks** (a pointer; merge it to clear the flag and move on) —
  and `git diff --name-only origin/main...<branch> -- experiments/trials.jsonl
  experiments/leaderboard.json strategies/` — **empty means the deflated-Sharpe bar is not
  understated**, which is the only thing the 2026-08-12..15 precedent was about. Do *not*
  infer either from a prior session's assurance that a fast-forward happened:
  `origin/main-a5dglb` was content-complete on `main` for three nights while still
  flagging. And do not infer "harmless" from "no trials": the 2026-11-15 strand was
  `reports/2026-W46.md`, a one-week hole in the report series that no journal entry had
  caught. Step 0 still halts the session either way — resolving a fork is not the same act
  as running past it, and one lost night is cheaper than a mis-scored gate for every later
  trial.

  *Refined 2026-11-23 (ninth session): the decisive test is the post-merge tree diff, and
  neither diff of the branch is clean enough to trust on its own.* Tonight's branch
  `origin/claude/determined-darwin-gova1x` showed **+341 lines across two files** under the
  **three-dot** `origin/main...<branch>`, which reads as a real strand; both files were in
  fact already on `main`, byte-identical, landed under a different hash (`148d004`).
  Three-dot diffs are taken against the *merge base*, so they cannot see what `main`
  acquired after the fork and report every re-applied commit as new work. But the two-dot
  form recommended above is not a clean "0 insertions" test either: here it printed
  **19 insertions in `experiments/leaderboard.json`** purely because the branch is *behind*
  `main` and still carries the older board — a branch that lacks four of `main`'s trials
  will always show insertions on any file `main` has since rewritten. Read the insertion
  column **per path, restricted to the paths the branch creates**, or skip both and use the
  test that is unambiguous: **`git diff --numstat origin/main..HEAD` after the merge —
  empty means the branch was an orphan pointer and nothing was ever lost.** That is one
  command, it has no merge-base subtlety, and it is what settled tonight in seconds. Also
  note the **parent-on-main test does not discriminate**: the 2026-11-15 entry used it to
  call Branch A "a true sibling strand, not a stale pointer", and tonight's branch passes
  that same test while holding nothing new. Running tally: of the last five halts, **three
  were pointer-only** with zero content lost (2026-10-22, 2026-11-15 Branch B,
  2026-11-23). The halt rule keys on ancestry of a ref, not presence of content; only a
  human can retune it, and the ask is recorded in tonight's journal entry.

## Strategy learnings (append below)

- **De-risking overlays on momentum reliably backfire out-of-sample.** Three distinct
  attempts to fix the champion's 2008-09 momentum-crash drawdown — inverse-vol basket
  weighting + vol targeting, per-asset 200dma trend filtering on an ETF sleeve, and a
  binary SPY-trend regime switch — all cut the *train-period* drawdown substantially
  but lost more validation Sharpe than they saved (0.71, 0.51, 0.51 vs champion's
  0.86), mostly via diluted upside or whipsaw turnover. Any future crash-mitigation
  idea should be judged on its own out-of-sample turnover/whipsaw cost, not just its
  in-sample crash-period behavior.
- **Standalone diversified ETF sleeves cap out well below the champion.** Static
  equal-weight (0.49 Sharpe) and true inverse-vol risk parity (0.35 Sharpe) on the
  same ~10-asset global sleeve both underperform — risk-weighting even did *worse*
  than capital-weighting here, because it overweights low-return bond legs. This is
  now a fairly well-established floor: pure asset-class diversification without a
  return/momentum signal is not competitive on this universe.
- **Blending beats switching.** The one near-miss so far: holding the ETF sleeve
  *alongside* momentum (80/20 capital blend, always on) came within 0.015 Sharpe of
  the champion while also improving both train and validation max drawdown — better
  than any gate/switch/reweight attempt. Combination-family ideas that keep both
  legs always-on and let low correlation do the work look more promising than
  regime-timing the allocation.
- **Low-vol stock tilt is refuted, standalone and as a within-momentum filter.**
  Bottom-quintile trailing-vol stocks alone (val Sharpe 0.69) and lowest-vol names
  *within* the top-momentum quintile (val Sharpe 0.64, worse than either alone) both
  underperform the champion. The double-sort mechanism actively hurts: filtering a
  high-momentum pool by low vol discards the pool's strongest compounders (the
  highest-conviction, often higher-vol names) in favor of the weakest names that
  barely qualified. Treat the whole low-vol family as closed on this universe absent
  a genuinely different vol construction (e.g. sector-neutralized, not raw trailing).
- **Inverse-vol / risk-weighting between sleeves of unequal diversification always
  favors the more-diversified (lower-return) leg.** Confirmed twice now:
  `risk_parity_multi_asset` (inverse-vol across a 10-ETF sleeve underweighted the
  return-carrying equity/EM/commodity legs, 0.35 Sharpe) and `mom_etf_volweighted_blend`
  (inverse-vol weighting between the 15-stock momentum basket and the 10-ETF sleeve
  handed the ETF sleeve the majority of capital on average — not just during
  turbulence — cutting the fixed-80/20 blend's 0.85 Sharpe down to 0.76). A
  concentrated basket is structurally higher-vol than a diversified one almost
  regardless of its return quality, so naive inverse-vol comparison between sleeves
  of different concentration is not a sound weighting mechanism here. Fixed-ratio
  blending remains the better mechanism than any vol-based reweighting tried so far.
- **Buffered momentum (hysteresis band on basket membership) is the strongest lead
  in the repo, superseding the momentum+reversal blend below.** Replacing the
  champion's hard top-15 monthly cutoff with an asymmetric buffer (hold while
  ranked in the top 25, enter only in the top 15 — standard practice for cutting
  momentum-strategy turnover) beat the champion outright on *both* axes at once:
  validation Sharpe 0.90 vs 0.865, and turnover 4.4x vs the champion's own 5.8x
  (`mom_12m_buffered`, trial #17). It was still REJECTed only on the deflated-Sharpe
  bar (0.9019 < 0.95), but by a smaller margin than any prior challenger. Two
  follow-ups the same night both did *worse* than this standalone version: adding
  the short-term-reversal leg back (`mom_str_reversal_buffered`, 0.88 val Sharpe)
  and blending in the diversified ETF sleeve (`mom_buffered_etf_blend`, 0.88 val
  Sharpe) — both diluted capital away from the buffered leg for a smaller gain than
  it cost. This reframes the earlier momentum+reversal blend finding below: most of
  its apparent edge over plain momentum likely came from indirectly absorbing some
  of momentum's own turnover-inefficiency, not from real diversification benefit —
  once that inefficiency is fixed directly via buffering, the reversal leg actively
  subtracts value. Future sessions should treat unblended buffered momentum as the
  candidate to beat, not a base to blend further; any new idea should be judged
  against its 0.90 validation Sharpe, not the champion's 0.865.
- **[Superseded by the finding above, kept for context] Momentum + short-term
  reversal blend** — two independent constructions (two-basket 80/20 blend and a
  composite z-score) both landed at validation Sharpe ~0.87, the first candidates
  to beat the champion's raw validation Sharpe, both REJECTed only on the DSR bar.
  Do not pursue further variants of this specific blend — the buffered-momentum
  finding above suggests its edge was mostly a turnover-inefficiency artifact.
- **The DSR multiple-testing bar effectively requires one large single-step jump,
  not several trials of incremental gains.** Across trials #14-18, validation Sharpe
  climbed from 0.865 (champion) to 0.87, 0.87, 0.88, 0.90, 0.88 while DSR probability
  moved only 0.9043 → 0.9004 → 0.9004 → 0.9019 → 0.8905 — each additional trial's
  own bar-raising effect roughly cancels a modest Sharpe improvement. A candidate
  needs to clear the champion by significantly more than ~0.035 Sharpe (the biggest
  gap achieved so far) to have a real shot at PROMOTE at the current trial count;
  don't expect a string of small refinements to eventually cross 0.95.
- **Capital dilution has a roughly constant Sharpe cost regardless of the base
  leg's quality.** Blending 20% capital into the ~0.5-Sharpe diversified ETF sleeve
  cost about the same ballpark of Sharpe whether the other 80% was plain momentum
  (`mom_etf_blend`: 0.865 → 0.85) or buffered momentum (`mom_buffered_etf_blend`:
  0.90 → 0.88) — the dilution tax doesn't shrink as the diluted leg improves, so
  blending becomes relatively less attractive the better the core signal gets.
- **Within-basket weighting scheme, not just membership/buffering, is a major
  untapped lever — and the direction matters.** Three trials in one session,
  each isolating a single change on top of `mom_12m_buffered`'s identical
  basket membership, climbed validation Sharpe 0.90 → 0.93 → 0.98 → 1.03:
  equal-weight → linear rank-weight → z-score-magnitude-weight → z-score-
  magnitude-weight on a 6-1/12-1 composite signal. Each step tilts *more*
  capital toward the strongest-momentum names in the held basket — the
  mirror image of the refuted low-vol/inverse-vol findings above, which
  tilted capital *away* from them. DSR probability climbed alongside it
  (0.9019 → 0.9083 → 0.9252 → 0.9333, the best-ever DSR in the repo) but the
  per-trial DSR gain shrank on the last step even as the Sharpe gain didn't,
  and validation maxDD widened in lockstep with each step (-30.2% → -32.4% →
  -36.0%, closing in on the -45% gate) — a real risk cost, not a free lunch.
  A follow-up square-root dampening of the weight spread (same basket, same
  ranking, only less concentrated) tested whether trading some Sharpe for
  lower variance would raise DSR further — it did not: Sharpe fell to 0.98
  and DSR *dropped* to 0.9155, worse than the undamped version. This settles
  that the magnitude-weighting gain is closer to real signal than to a
  variance/convexity artifact of concentration, at least in the direction
  and strengths tested. `mom_multihorizon_zscore_buffered` (val Sharpe 1.03,
  DSR 0.9333, trial #21, unpromoted) is the strongest challenger ever
  recorded here. Future sessions should not further escalate concentration
  on this same signal (a fourth horizon, a steeper transform) without a new
  rationale — that's now a well-explored, partially-refuted direction
  (escalation works, dampening doesn't) — but a structurally different idea
  building on undamped magnitude-weighting, or simply patience for the DSR
  bar to become clearable, are both reasonable next steps.
- **[PARTLY RETRACTED 2026-08-19 — see the risk-contribution entry near the end
  of this file. The two experiments below moved *weight* diversification and
  left *risk* diversification untouched, which is why they were no-ops; the
  axis was not closed, it was mis-measured.]** **The best challenger's rising
  validation maxDD is not a diversification
  problem — it survives both sector-neutral scoring and much wider basket
  breadth unchanged, closing that whole axis.** Following up on the
  drawdown-widening concern above, one session tested two structurally
  distinct diversification fixes on `mom_multihorizon_zscore_buffered`
  (val Sharpe 1.03, maxDD -36.0%) without touching its weighting mechanism:
  neutralizing the composite z-score within coarse sector/asset-class groups
  cost far more Sharpe (1.03 → 0.87) than the drawdown it saved (-36.0% →
  -32.3%) and even raised turnover (7.0x → 7.8x); separately, widening the
  basket from hold-25/enter-15 to hold-35/enter-20 left maxDD essentially
  unchanged (-35.6%) while matching Sharpe (1.03) and cutting turnover
  (7.0x → 6.5x). Both results point the same direction: the basket's
  drawdown growth is not caused by too few names or excess sector
  concentration — global top-momentum names already span sectors reasonably
  well, and adding more of them doesn't dilute the risk either. The driver
  is more likely inherent to the magnitude-weighting mechanism itself (or
  the underlying momentum signal's tail behavior in a crash), not basket
  composition. Basket breadth (35/20) itself is still a free upgrade over
  the narrower 25/15 version — same Sharpe, lower turnover.
- **[Pruned 2026-08-20 to its transferable content; the specific numbers below were
  superseded by the trim-axis entry further down, which found this mechanism was
  mis-specified.] Cadence is a property of an overlay to check before judging it.** A
  vol-spike exposure trigger evaluated only at the monthly rebalance looked like a
  near-no-op (19 firings in 513 months); the *identical* trigger re-evaluated daily,
  with composition/selection/weighting still monthly and only the exposure scalar
  reacting faster, moved both Sharpe and drawdown. **General lesson for any future
  overlay or regime idea: check whether the trigger needs to react faster than the
  strategy's own rebalance cadence before concluding the mechanism does not work — a
  monthly-only check can make a sound crash-detection signal look dead purely from
  reaction lag, which is a different failure mode from the whipsaw that sank the
  earlier trend-based overlays.** Its complement is recorded further down under the
  refuted drawdown brake: a release rule slower than the recovery costs more than the
  trigger ever saves. One follow-up refuted at the time and not worth revisiting:
  redirecting trimmed capital into a fixed TLT/GLD hedge rather than cash gained
  nothing, because those legs were not reliably diversifying in the exact windows the
  trigger fires on.
- **The daily vol-spike trim's benefit is specific to the magnitude-weighted
  basket, not a general property of concentrated momentum baskets.** Applying
  the identical daily-reacting trim mechanism to the plain equal-weight
  buffered 12-1 basket (`mom_12m_daily_volspike_trim`) was a near no-op —
  Sharpe, maxDD, and turnover all landed within rounding of the untrimmed
  `mom_12m_buffered` numbers, because that basket's own realized vol rarely
  crosses the 1.6x spike threshold in the first place. The trim only earns
  its keep on baskets concentrated enough (via magnitude-weighting) to
  actually be vol-spiky. Future de-risking-overlay ideas should keep
  targeting the magnitude-weighted basket specifically.
- **A structurally different price-based signal (52-week-high proximity)
  was tried and refuted, closing that specific avenue.** Swapping the
  composite return-magnitude z-score for a composite z-score of nearness-
  to-52-week-high (same buffer/weighting mechanism otherwise) collapsed
  validation Sharpe to 0.35 and more than doubled turnover (7.0x -> 14.6x).
  The bounded (0,1] ratio clusters many names near 1.0 in bull markets, so
  small price wiggles flip buffer-band membership far more often than an
  unbounded z-scored return does — the mechanism that works well for return
  magnitude does not transfer to this alternative momentum proxy without
  first fixing the turnover blow-up (not attempted; would need a distinct
  rationale, e.g. a much wider band, not a parameter sweep). The "genuinely
  new signal source" direction remains open in principle but this specific
  naive construction is closed. **Update (2026-08-16): the archived sessions
  closed this direction much harder — see the off-branch note below. After
  52-week-high proximity, residual momentum (twice), and information
  discreteness all landed at or below the base construction, treat "find a
  better score" as heavily explored and low-yield; the open axes are
  portfolio construction and rebalance mechanics, not signal definition.**

- **NOTE ON PROVENANCE: several of the strongest results below were first
  found in the four off-branch sessions of 2026-08-12..15 (see the
  `## Protocol issue — 2026-08-16` journal entry, and the `archive/nightly-*`
  annotated tags).** Those sessions' DSR numbers are invalid — each was
  computed against a 31-trial bar its own session could not know was stale.
  Their *mechanisms* are still real findings, but no number from them may be
  quoted as established until re-run through `run_experiment.py` on `main`.
  One such re-run has now been done (overlapping tranches, trial #32, below);
  the rest have not. Also note the standing bias in the other direction:
  `main`'s recorded trial count understates the true number of candidate
  strategies attempted across all sessions (34 recorded vs 53 attempted as
  of tonight), so every DSR scored on `main` is somewhat *generous* relative
  to the real multiple-testing burden. A borderline PROMOTE should be read
  with that in mind.

- **Overlapping formation tranches are the strongest mechanism in the repo,
  and the reason they work is not the one they were found for.** Instead of
  reforming the whole book each month, hold K = 6 overlapping tranches: the
  live book is the average of the six most recent monthly target-weight
  vectors, so only ~1/6 of capital is recommitted per month. Signal, buffer,
  magnitude weighting and daily vol-spike trim all untouched — only *when*
  capital commits changes. Verified on `main` (trial #32): validation Sharpe
  **1.11**, ann_ret 26.9%, maxDD -29.1%, turnover **3.0x** (versus the
  identical non-overlapping basket's 1.066 / -30.3% / 7.3x), DSR **0.9341** —
  the highest deflated-Sharpe probability ever recorded on `main`, and rising
  despite the extra trials in the deflator, which is the signature the gate
  needs. Higher return at less than half the turnover means **cost drag, not
  signal decay, was the binding constraint on this whole line.** The original
  framing — "a cheaper implementation of the same signal" — is now known to be
  wrong, see the next entry.

- **Holding names the current signal has already rejected is the overlap's
  active ingredient, not a tolerated side-effect.** A diagnostic on the
  weight matrix showed 20.6% of average validation book weight (max 55%)
  sits on names outside the current buffered held-set entirely. Pruning that
  stranded capital — masking each live tranche to the current held-set and
  renormalising, so tranche lifetime becomes conditional on the signal still
  endorsing its picks — cost on every axis at once: Sharpe 1.11 → 1.02,
  maxDD -29.1% → -30.9%, turnover 3.0x → 4.6x, and average positions
  collapsed 34.2 → 18.6. Pruning reverts the six tranches onto near-identical
  name sets, destroying the **temporal breadth** that no contemporaneous
  selection rule can reproduce, because every contemporaneous rule picks from
  a single month's ranking. This also explains why six-month-stale signals
  cost zero return: there is no staleness tax, so a pruning rule had nothing
  to win. Closes the tranche-lifetime axis in the conditional direction, and
  closes a loop with two earlier results — nominal breadth widening was a
  no-op on maxDD, and halving per-tranche size gave the drawdown gain back.
  **Breadth only pays when it comes from decorrelated formation dates, not
  from more names chosen at one date.** Do not sweep K; that is knob-tuning.

- **An artifact fix's value is a property of the base, not of the fix.** Every
  magnitude-weighted candidate since trial #20 sized positions off
  `composite - composite[held].min() + FLOOR`, anchoring the whole weight
  vector to the weakest *currently held* name — the one the buffer swaps most
  often — so every swap rescaled every weight even when no name's own signal
  moved. On the non-overlapping basket, replacing it with a fixed floor
  halved re-sizing turnover (4.67x → 2.30x). On the overlapping basket
  (trial #33) the *same two lines* moved re-sizing turnover only 2.36x →
  2.12x, because averaging six formations already damps any one formation's
  spurious rescale ~6:1. What was left was pure de-concentration (mean top
  weight 0.188 → 0.136, HHI 0.0831 → 0.0579 at identical name count), which
  bought the repo's best-ever validation maxDD **-26.9%** for ~0.02 of Sharpe
  (1.11 → 1.09, DSR 0.9341 → 0.9277). Since the gate scores Sharpe and not
  drawdown, trial #32 remains the challenger to beat — but read #32 and #33
  as one strategy at two points on a risk/return dial, not as rivals. General
  lesson: before generalising an artifact-removal result, ask how much of the
  artifact the rest of the construction has already neutralised.

- **Cheap holdings-only diagnostics keep killing ideas before they cost a
  trial — use them.** Computing statistics on the weight matrix (top weight,
  HHI, position counts, entry/exit vs re-sizing turnover decomposition,
  weight sitting outside the current held-set) or on a trigger's firing dates
  scores no returns and is not a backtest, so it does not touch the trial
  count. It has now pre-empted several trials: an inter-signal ensemble
  (rank correlation 0.89 between candidate scores), a convex-transform
  exponent fixed against a concentration target rather than tuned against
  performance, and — tonight — re-specifying the vol-spike trim to measure
  the *actual book-weighted* basket vol instead of the equal-weighted proxy
  the code uses. That last looked like a real mis-specification but the two
  definitions disagree on **1 of 1562 validation days**: the 21d/252d vol
  *ratio* is largely insensitive to weighting within one correlated basket.
  Diagnose first; spend the trial only on what survives.

- **A headline mechanism in this repo was mis-specified, and finding out cost
  four trials: the champion's daily "vol-spike trim" does not measure its own
  basket.** The filter is `prices.iloc[:end_pos][names].dropna(axis=1,
  how="any")`, and since the store starts in 1962 it admits only instruments
  with a complete ~60-year history — a mean of **3 of 34 held names, 11% of book
  weight**, zero in some months. The eleven that can ever qualify (JNJ, PG, XOM,
  CVX, KO, MRK, DIS, IBM, CAT, GE, HON) are old-economy defensives, roughly the
  opposite style to the momentum book. Bracketing it against every deliberate
  specification plus the control: held-basket trigger 1.050, whole-market
  trigger 1.055, **no trim at all 1.062**, whole legacy cohort 1.081, champion's
  accidental `held ∩ cohort` 1.107. Three consequences. (a) The
  correctly-specified basket-own trim is *worse than deleting the overlay*, so
  "the basket's own realized vol" as a mechanism is refuted, not merely
  mis-measured. (b) What is real is a **defensive-cohort stress overlay**: the
  cohort trigger reproduces the champion's maxDD exactly (-29.1% vs the control's
  -30.3%) and the ordering basket < market < none < cohort is monotone in how
  style-orthogonal the trigger is to a momentum book — a momentum basket's vol
  rises in melt-ups as readily as in crashes (the champion's trigger fires 44
  days in 2020, its +132% year, and near-zero in both loss years), so measuring
  the thing you are de-risking is precisely the wrong signal. Worth about +0.019
  Sharpe and -1.2pp drawdown. (c) The remaining **0.026 of the champion's Sharpe
  requires sampling that cohort through basket membership and has no mechanism —
  treat it as sampling luck.** The champion keeps its seat (it won the gate
  honestly, and its holdout — 1.22 Sharpe, -23.3% maxDD — is the repo's best
  number), but its margin over the plain untrimmed six-tranche book is only
  partly explained. Do not build on the trim without re-reading trials #37-#40.
  General lesson: **before crediting a component, check what its code actually
  reads.** This one survived ~20 trials and several write-ups describing it in
  terms its implementation never matched.

- **Drawdown-state braking is refuted, and the failure mode is the mirror of the
  cadence lesson.** A hysteresis brake on the book's own equity (cut to 0.6x
  below -20% from peak, release above -10%) was aimed at the one gap the
  vol-spike trigger structurally cannot see — both loss years, 2018 and 2022, are
  slow grinds without a dispersion spike — and it made **2022 worse, -8.9% ->
  -17.4%**, cost -13.3% in 2019 and -10.7% in 2021, and widened validation maxDD
  to -33.3% while improving train maxDD (-56.5% -> -46.5%), the same
  in-sample-crash-fix signature as the three earlier de-risking overlays. The
  mechanism: it armed in the 2018-10 selloff and, because release requires
  recovery to within 10% of peak, was still de-risked into the start of a +50%
  year. Earlier lesson: a trigger must react faster than the strategy's rebalance
  cadence. **New complement: a release rule slower than the recovery costs more
  than the trigger ever saves.** Drawdown depth is a lagging state variable — by
  the time it is deep enough to be outside routine noise (4 of 55 validation
  episodes reach -20%), it mostly describes what already happened. Closed for any
  threshold; different thresholds are the only knob and would be tuning a refuted
  mechanism.

- **Turnover reduction is now a spent lever on the overlapping-tranche base.**
  At 3.0x annual turnover and 15 bps/side the champion's entire cost drag is
  0.45%/yr ≈ 0.019 Sharpe, so even eliminating trading altogether could not close
  the gap to a materially better strategy. This retires a whole class of ideas
  (no-trade bands, weight-change thresholds, cheaper rebalance mechanics) that
  were worth testing when the same signal ran at 7.3x. It also reframes the
  overlap finding once more: at 7.3x -> 3.0x the saving was ~0.65%/yr, but the
  overlap gained far more than that in return, so cost was never the main story
  there either — temporal breadth was.

- **The validation window is not a homogeneous sample, and every Sharpe quoted
  here inherits that.** The champion's validation P&L by year: 2018 -5.9%, 2019
  +50.3%, 2020 **+132.2%**, 2021 +17.5%, 2022 -8.9%, 2023 +24.5%. One year is
  most of the result. Combined with the post-2026-08-16 protocol (trial
  clustering makes within-family tuning nearly free in deflation terms, so DSR no
  longer brakes a ladder of momentum variants), the practical position is that
  **the only real check left is the holdout**.
  **The "assume it beat 2020" clause is retracted 2026-08-20, having finally been
  measured rather than assumed.** A free decomposition of every recorded trial's
  stored validation return series (`experiments/trial_returns/`, no strategy
  re-run, no new backtest, trial count untouched) puts `corr(validation Sharpe,
  2020 return)` at **+0.892** across all recorded trials and `corr(validation
  Sharpe, mean of the other five years)` at **+0.891** — indistinguishable. And
  the repo's biggest single validation jump, #42 -> #43 (1.120 -> 1.187), has
  **2020 essentially unchanged** (126.9% vs 128.6%): its gain is 2018 (-5.7 ->
  +2.2) and 2023 (28.4 -> 41.0). So the ladder is not a 2020 artifact, and the
  validation/holdout disagreement #43 opened is not explained by 2020 either —
  which makes the ⚠ protocol concern at the end of this file *harder* to dismiss,
  not easier. What the table does show is a sharper pattern: **the years that
  discriminate inside this family are the rotation years, 2018 and 2023**, and
  every construction that slows the core allocation's response to the current
  signal gives ground there specifically. Decompose before attributing any gap in
  this family to one year; the tooling is `experiments/trial_returns/` and it is
  free.

- **Lookback *length* is a second axis of vintage diversity, roughly independent
  of formation *date*, and it is the answer to the standing "what supplies
  decorrelated vintages without being a K sweep" question.** The champion had
  been collapsing its two lookbacks into one score (`z(12-1) + z(6-1)`) before
  selecting anything, which discards the fact that the two windows disagree about
  *which names to hold* and keeps only their agreement about ranking. Giving each
  window its own buffer chain, held-set and magnitude-weighted target and
  averaging the resulting *portfolios* at equal weight moved the whole profile:
  two windows (#41) then four quarterly windows 12-1/9-1/6-1/3-1 (#42) gave
  validation Sharpe 1.107 -> 1.112 -> 1.120, validation maxDD -29.1% -> -28.5% ->
  -27.8%, holdout Sharpe 1.22 -> 1.32 -> 1.38, holdout maxDD -23.3% -> -22.1% ->
  -20.1%, turnover 3.0x -> 3.2x -> 3.1x, positions 34 -> 47 -> 63. Monotone on
  every axis, with the largest moves on the axes the gate does not score. Two
  things this settles. (a) The **concentration price is not a law of
  de-concentration** — every previous step down that dial cost ~0.02 of Sharpe,
  but breadth arriving from a decorrelated vintage costs nothing, which is the
  pruning result one axis over. (b) The pre-trial diagnostic gate worked as
  intended: the two legs rank-correlate 0.66 (0.69 in validation) and their
  portfolios share only 0.60 of weight (0.47 in validation), well clear of the
  0.89 that killed the earlier inter-signal ensemble for free. **Equal weights
  between legs are load-bearing** — "weight the better window more" is the
  estimated-weight mistake three separate literatures warn against. Do not
  compare further brackets: the interval is bounded on both ends (skip-month
  below, post-formation reversal above) and scanning it is the sweep the manual
  forbids. What remains genuinely open, for a session with its own rationale, is
  whether the windows should fill that interval *evenly*.

- **The validation split and the holdout can disagree about the sign of a
  mechanism, and the gate only reads the one that was wrong. Treat a large
  validation jump inside this family as evidence of overfitting until the holdout
  agrees.** Trial #43 switched the six-tranche date overlap off while keeping the
  four-horizon averaging, and produced the biggest validation jump ever recorded
  here — **1.120 -> 1.187**, DSR 0.9747, a clean PROMOTE — while the holdout
  **collapsed 1.38 -> 0.88** (ann_ret 34.9% -> 22.6%, maxDD -20.1% -> -27.4%).
  Costs do not explain it: turnover 2.8x -> 8.0x is worth ~1.5pp/yr at 15 bps
  against a 12.3pp gap in annual return. So the decomposition is answered, just
  not on the gate's axis: **date-vintage and length-vintage diversity are
  complements, not substitutes** — length alone (holdout 0.88) is worse than date
  alone (holdout 1.22), and the two together (holdout 1.38) beat both. The
  general rule to carry: within this heavily-explored family the validation
  window is a *weak* discriminator, and its failure mode is legible — it rewards
  concentrated, fast-rotating books (35 positions at 7.4x turnover beat 63 at
  3.1x) in a six-year sample whose P&L is dominated by 2019-2020. **Corollary for
  session design: once a session has seen a holdout number, every later candidate
  it designs is holdout-informed. Stop the session rather than spend the
  remaining budget.** Corollary for reading tonight's other two promotions: their
  validation margins (0.005, 0.008) were inside the noise both candidates
  pre-registered; what corroborates them is the monotone holdout, not the gate.

- **The horizon-averaging bracket is finished on all three of its axes, and the last
  one closed negative.** #42 pinned the *width* (four windows, ends fixed by the
  skip-month below and post-formation reversal above); trial #44 pinned the
  *interior*. The argument for interior spacing was sound and its premise was
  verified before the trial: two nested formation windows of length L1 < L2 share
  exactly L1/L2 of their data, so redundancy is a **ratio, not a difference**, and
  the uniform 63/126/189/252 bracket has adjacent ratios 2.00/1.50/1.33 — it samples
  the long end roughly twice as densely and leaves the legs non-exchangeable, which
  is precisely the condition under which the equal weights the construction already
  uses are the wrong ones. Geometric spacing between the *same* endpoints
  (252/159/100/63, all ratios 4^(1/3)) fixes that for free — a holdings-only
  diagnostic put the dispersion of adjacent-pair weight overlap down **12x, 0.0711 →
  0.0060**, with breadth untouched (35.1 → 35.6 names), which rules out the
  de-concentration confound that has explained several earlier results. And it bought
  nothing: validation Sharpe 1.187 → 1.166, maxDD -29.0% → -29.7%, turnover 7.4x →
  7.8x, all inside the family's noise and all in the same slightly-worse direction,
  so there is no risk/return-dial reading to rescue it. **The substantive finding is
  the stronger claim about equal weighting:** equal weights between horizon legs are
  not merely load-bearing against the *estimated*-weight mistake, they are also
  insensitive to the one deviation from their optimality condition that can be
  corrected at zero estimated parameters. Which means the #41/#42 gain is **coarse** —
  it comes from having several windows at all, not from where inside the bracket they
  sit. Do not propose a third spacing; there is no third non-arbitrary rule, and it
  would be the sweep the manual forbids.

- **"Sampling luck" is a testable attribution, and the way to test it is to re-draw
  the sample rather than to argue about it.** Trials #37-#40 found the champion's
  daily trim was reading `held ∩ full-history-cohort` rather than its own basket,
  established the mechanism from a monotone ordering in style-orthogonality (held
  basket 1.050 < market 1.055 < no trim 1.062 < whole cohort 1.081 < the accident
  1.107), and wrote off the accident's residual +0.026 as luck in which three
  defensives the momentum screen happened to hold. Trial #45 tested that: champion
  #43 had re-drawn the held-set from a different selection process (no date overlap,
  four independent horizon legs; trigger sample 6.5 names / 20.7% of book weight
  against the 3 / 11% the accident was characterised on), and on the re-draw the
  ordering **reverses** — deliberate whole-cohort 1.201 against the accident's 1.187.
  A systematic edge does not change sign under re-draw; a lucky one does. Two
  consequences. (a) The clause stands, now measured. (b) The repo's one surviving
  overlay is finally **specified** rather than accidental: the equal-weighted realized
  vol of every instrument with a complete price history to the formation date, a
  stated style-orthogonal defensive-cohort stress signal, replacing an artifact of a
  `dropna` filter nobody had read for ~20 trials. Note *how* it earns its keep —
  validation ann_ret **fell** (28.75% → 28.59%) while ann_vol fell more (0.2367 →
  0.2319), because the deliberate trigger fires 99 validation days to the accident's
  65 and the accident is nearly a strict subset. Sharpe rose through the denominator,
  which is what a de-risking overlay is supposed to do and the first time one has been
  observed here doing it on the specification it claims to use. **The trim axis is now
  closed** — six trials, mechanism identified, accident retired, the two constants
  (1.6, 0.6) still inherited and untuned. Further work on it is knob-turning.

- **Generalise the pre-trial diagnostic habit into a rule: measure the mechanism's
  premise first, and pre-register the effect size the measurement implies.** Both of
  tonight's trials were preceded by a holdings-only diagnostic and both diagnostics
  were quantitatively right about what followed — the spacing diagnostic said the
  *level* of redundancy barely moved (-0.011 mean overlap) even as its dispersion
  collapsed, and the trial duly returned a null; the trim diagnostic said the two
  specifications disagree on 40 of 1412 validation days concentrated in 2018/2020/2022,
  and the trial duly returned a small net margin that was the residue of a large
  offsetting trade. In both cases **the trial supplied only the sign.** A third idea —
  replacing the min-shift weight anchor with a fixed floor on the champion's base —
  was killed outright for free: the diagnostic put re-sizing turnover at -22% (between
  the -51% recorded on the single-score non-overlapping base and the -10% on the
  six-tranche base, exactly as the ~1/N damping story predicts for four legs) worth
  ~0.014 Sharpe in saved cost, against a **-27% HHI de-concentration at unchanged
  breadth** (35.1 → 35.1 positions), which this repo has priced at ~0.02 Sharpe every
  time the extra flatness did not come from a decorrelated vintage. Predicted net
  negative, trial not spent. Diagnose first; spend the trial only on the sign, and only
  when the sign matters.

- **[NUMBERS RE-BASELINED 2026-08-26. The champion changed today — the human's
  `## Engine change` journal entry rolled the seat back to #42
  `mom_zscore_overlap6_hzn_avg4`, validation 1.120, K=6. Every concentration and
  risk figure in the entry below, and in every entry between 2026-08-21 and
  2026-08-24 phrased as "on this base", describes the **retired** K=1 champion
  `mom_hzn_avg4_nobuffer`. The mechanisms stand; the levels do not.]** Recomputed
  holdings-only on the reinstated champion (75 sampled validation dates, 252-day
  trailing sample covariance):

      statistic              retired #51   reinstated #42   trial #55 (disjoint)
      positions                 30.3            62.7             80.8
      HHI                      0.0918          0.0612           0.0337
      top weight                0.172           0.156            0.103
      top-name RISK share       0.368           0.323            0.239
      effective WEIGHT bets     13.3*           18.35            31.98
      effective RISK bets        6.0             8.54            13.84

  (*the 13.3/6.0 pair below is quoted for the champion of 2026-08-19.) The
  reinstated book is materially more diversified than six sessions of notes
  describe. The turnover-drag figure for it is already correct in the arithmetic
  correction near the end of this file (3.11x → 0.47%/yr → 0.021 Sharpe).

- **Weight concentration is not risk concentration, and every concentration
  claim in this repo's history was made on the weaker of the two.** The
  risk-contribution vector `x_i · ∂_i σ(x)` — a holdings-only statistic, no
  returns scored — puts the champion's top name at **17.2% of capital but 30.9%
  of variance**, its top five at 48.7% against 63.2%, and its effective bets at
  **13.3 by weight against 6.0 by risk**. The book is less than half as
  diversified as top-weight and HHI had been reporting, because magnitude
  weighting puts the most capital on the names that are simultaneously the most
  volatile and the most correlated with each other. This resolves the standing
  puzzle above: sector-neutral scoring and basket-breadth widening both moved
  weight diversification while leaving risk diversification alone, which is
  exactly why neither moved maxDD. Subsample bagging (trial #47) moved the risk
  axis — top-name risk share 30.9% → 22.5%, effective risk bets 6.0 → 9.9 — and
  validation maxDD moved with it, -28.7% → **-26.9%**, tying the repo's best.
  First time a candidate's drawdown was predicted quantitatively from a
  holdings-only statistic *before* the run. **Compute risk contributions
  alongside HHI for any future concentration or drawdown claim.** The obvious
  fix it invites — capping risk contribution rather than weight — is killed for
  free by screen #1 of `research/SUMMARY.md`: a risk cap needs a covariance
  matrix, the expensive noisily-estimated class refuted twice here and closed
  analytically by the ERC theorem. The diagnostic that reveals the problem does
  not license the fix that would create a worse one.
  **Boundary added 2026-08-20, after the statistic's first miss.** It predicted
  #47's drawdown improvement and #48's non-improvement correctly, then missed #50:
  the risk vector was flat (top-name risk share 0.327 -> 0.317, effective risk bets
  7.7 -> 7.7) while validation maxDD widened -28.7% -> **-33.0%**. The miss has a
  shape. Risk contributions come from a *trailing covariance of a snapshot book*, so
  they are blind to **weight-vector staleness**: when the largest positions are the
  oldest winners, the danger is not that those names co-move, it is that the weight
  vector describes a regime that has ended, and no correlation matrix reports that.
  Keep the diagnostic and the rule — just do not lean on it for a construction whose
  weights carry information from long before the measurement date.

- **A vintage axis is only a vintage axis if its members disagree about
  *membership*; perturbing a threshold re-draws the fringe, perturbing the data
  re-draws the core.** Three candidate averaging axes measured on one night by
  the same holdings-only diagnostic, mean weight overlap against the champion:
  buffer-band vintages (10/18, 15/25, 20/35) **0.963** — killed for free, it
  adds 10.7 names at unchanged HHI and unchanged turnover, i.e. the saturated
  `N` lever, because nested bands off one ranking at one date share their core
  and their average is the middle band plus a low-weight fringe; formation-date
  vintages (K=6) **0.645**; instrument-subsample vintages (three
  leave-one-third-out folds) **0.851** overall but with pairwise fold overlap
  of only **0.43-0.48** and, decisively, **0.140 of L1 disagreement inside the
  champion's own top-10 names against 0.159 across the entire rest of the
  book**. A name absent from a fold cannot be selected in it, so subsampling
  re-draws the held-set where the weight is. Screen any proposed vintage axis
  on core-versus-fringe disagreement before spending a trial — and note the
  measured ordering only says which axes are *live*, not which pay: the 0.645
  axis costs validation Sharpe (below) and the 0.43-0.48 axis costs a little
  too. Live is a precondition, not a prediction.

- **The overlap-versus-no-overlap comparison was confounded, and un-confounding
  it strengthened the finding instead of overturning it — while re-confirming
  the sampling-luck clause a second time, for free.** #42 vs #43 (six-tranche
  date overlap off, four horizon legs fixed) produced the repo's biggest
  validation jump, 1.120 → 1.187, but both sides carried the accidental
  `held ∩ legacy-cohort` trigger, whose sample is a function of book breadth (3
  names / 11% of weight at 62.7 held names, 6.5 / 20.7% at 35.1). The champion's
  whole-cohort trigger is market-level and bit-identical across K, so trial #46
  is the first clean reading: **the gap widens, 0.067 → 0.094** (1.201 vs 1.107).
  #43 stands. The by-product is worth more: laying the four cells out —
  accidental trim K=6 1.120 / K=1 1.187, cohort trim K=6 1.107 / K=1 1.201 — the
  intersection filter is worth **+0.013 on the wide book and −0.014 on the narrow
  one**. #45 re-drew the held-set along the horizon axis and the ordering
  reversed; #46 re-draws it along the K axis and it reverses again, at almost the
  same magnitude, in a trial not designed to ask. **Two independent re-draws, two
  sign flips: the sampling-luck attribution is established, not merely
  surviving.** Note also what the overlap does and does not cost: K=6 wins or
  ties every unscored axis (turnover 3.5x vs 7.9x, maxDD -28.5% vs -28.7%,
  positions 62.7 vs 35.1) and carries DSR 0.9611 on its own; the whole deficit is
  3.4pp of annual return against a cost saving of ~0.66pp/yr, so turnover is
  ruled out as the explanation for the third time on this base.

- **The vintage-averaging family is closed for challengers: three live axes, three
  losses, and the third one removes the excuses the first two had.** The lab's
  strongest historical mechanism is averaging one selection procedure over vintages,
  and it now has a complete negative record *on top of the four-horizon single-vintage
  base*: formation-**date** vintages (#46, -0.094), instrument-**subsample** folds
  (#47, -0.021) and rebalance-**phase** vintages (#48, -0.076). Buffer-band vintages
  were killed free earlier (0.963 overlap). The standing account blamed a different
  nuisance for each of the first two — staleness for the date axis (K=6 holds
  six-month-old formations) and pool restriction for the subsample axis (each fold
  picks its top 15 from ~93 instruments, not 140). **Phase has neither**: every
  vintage sees all 140 instruments, runs the champion's cadence, and no tranche is
  ever over one month old. Its nuisance terms were measured at essentially zero before
  the run (HHI -5% ~ 0.003 Sharpe, top-name risk share 0.327 -> 0.325, effective risk
  bets 7.7 -> 7.8, gross exposure identical) and it still cost 0.076 — the cleanest
  reading available, and the largest loss of the three relative to its own excuses.
  **What all three share is a signature, not an excuse: the deficit lands in the
  rotation years.** By the free year decomposition, 2020 is near-untouched in each
  (#48: 126.4% vs the champion's 130.5%) while 2018, 2019, 2022 and 2023 give ground.
  Averaging blurs the core allocation — #48's core-vs-fringe L1 was 0.118 on the
  champion's top-10 against 0.165 on the whole rest, so the top of the book *is*
  re-drawn — and a blurred core tracks a leadership change more slowly than a single
  fresh formation does. That is one mechanism for three nulls and it does not invoke
  staleness, pool size or concentration. Cost is ruled out in all three (turnover
  changes of -55%, +1.8% and -43% across the night, all with the deficit landing in
  return). **Do not propose a fourth vintage axis without a rationale that addresses
  rotation speed specifically**; the screens (overlap, core-vs-fringe) tell you whether
  an axis is *live*, and three live axes have now all lost, so live has been shown to
  be a precondition with no predictive content whatever.
  *Note on scope: none of this overturns #32's original overlap gain, which was
  measured against a materially worse base and whose pruning diagnostic still stands.
  The claim is about marginal value on top of the current four-horizon book.*

- **[MOSTLY RETRACTED 2026-08-21 — the mechanism this entry described does not exist
  in this engine. Corrected text below; the original claim is preserved in the
  2026-08-20 journal entries for #49/#50.]** The entry asserted that "every
  magnitude-weighted book here sets weights once a month and then leaves them alone,
  so the realised weight vector is the formation-date vector tilted by each name's
  trailing 0-21 day return — a momentum tilt applied by omission, inherited by every
  candidate ever run here", and credited that tilt with ~0.09 Sharpe and ~3.7pp/yr.
  **A holdings-only diagnostic (no returns scored, no trial spent) shows there is no
  such tilt.** `sanitize_weights` reindexes the emitted weight rows onto the price
  calendar and *forward-fills them*, so the held weight vector is constant between
  emitted rows and the engine charges turnover only when the emitted target changes:
  it implements a **daily-rebalanced constant-weight book**, not a buy-and-hold one.
  Measured on the champion over the validation split: the held vector changes on **88
  of 1562 days** (exactly the 88 rows the strategy emits), and across the 83
  inter-rebalance gaps the mean L1 change of the held vector is **0.000000**, against
  the **0.0568** that true price drift over the same gaps would produce. Nothing
  drifts; there was never a tilt to harvest, discard or time.
  **What #49 and #50 actually measured, restated.** #49 did not remove a drift — it
  **re-targeted weekly instead of monthly from a fresher composite**, and cost 0.142
  (turnover 7.9x -> 14.8x, ~0.045 Sharpe of it cost). #50 did not "keep" something the
  champion throws away — reading its code, it **introduces** a compounding
  `prev_weight x price growth` tilt of unbounded age that no other candidate here has,
  and cost 0.276. So the two results still bracket the monthly re-target cadence on
  both sides and that conclusion stands, but as a statement about **how often to
  re-target**, not about harvesting a drift at the right horizon.
  **The claimed boundary on the skip-month lesson is withdrawn, and its sign is now
  evidence the other way.** The retracted text said the trailing-month return is
  reversal in *selection* but continuation in *weighting*, "and the second use is free,
  requiring no trade at all". The champion does not make that second use at all, so it
  was never evidence for it; #50 is the only trial that has ever implemented it, and it
  **lost 0.276**. Treat "ride the trailing month in weighting" as refuted rather than
  established, and treat the skip-month as load-bearing in selection with no known
  second use.
  **The general lesson is the one that already cost this repo four trials on the trim,
  recurring: before crediting a component, check what its code actually reads — and
  that now explicitly includes the engine's own conventions, not just the strategy
  file.** Two headline lessons in six days have described mechanisms their
  implementations did not implement. A cheap way to catch the whole class: any claim
  about what happens *between* rebalances can be checked by diffing the sanitized
  weight matrix, which scores no returns and costs nothing.

- **The membership buffer's stated justification is dead on the K=1 base, what it
  actually buys is risk breadth the gate cannot see, and the core-vs-fringe screen
  does not detect that.** The hold-25/enter-15 band has been inherited unexamined
  since trial #17, where it was justified — locally and by `research/SUMMARY.md`
  candidate #9 — as a **cost-mitigation** device, and where it saved 24% of turnover
  on a single-leg equal-weight base. On the four-horizon base it saves **6%**: 0.47x
  of annual turnover, ~**0.003 Sharpe**, because averaging four legs already absorbs
  the churn a band was invented to suppress. Deleting it (#51, `held = core`, a hard
  top-15 per leg) landed validation **1.229** against a pre-registered 1.215 — so the
  band's marginal value on the gate's axis is about **-0.014**, a null, and the whole
  visible move is the concentration confound the diagnostic priced in advance
  (HHI +25.7% ~ +0.017 Sharpe). What the band really carries is **risk breadth**:
  35.1 -> 30.3 names, top-name risk share 0.320 -> 0.368, effective risk bets
  **7.8 -> 6.0**, and validation maxDD duly widened -28.7% -> -29.6% with holdout
  maxDD -27.4% -> -30.5%. That is the risk-contribution diagnostic's second correct
  pre-registered call since its one miss (#50), whose stated shape — blindness to
  weight-vector staleness — correctly did not apply to a monthly-re-targeted book.
  **The transferable boundary is on the core-vs-fringe screen, and it is the same
  shape as the weight-vs-risk distinction already recorded above.** The screen said
  the band is a *fringe* phenomenon (L1 0.063 on the champion's top-10 against 0.127
  on the rest) and that was read as "expect nothing". It was right about *where* the
  change lands and wrong as a proxy for whether it *matters*: 4.8 low-weight names
  carried 1.8 effective risk bets, far more of this book's diversification than their
  4.8/35 share of its weight. **Core-vs-fringe is a weight statistic; pair it with the
  risk-contribution vector before concluding a fringe change is a small change.**
  Practical standing: the band should not be described as a cost device here, and any
  future proposal to reinstate or widen it should be argued on risk breadth.

- **Magnitude weighting decomposes into concentration and information, and more than half
  of it is information. The de-concentration constant this file quotes is ~2.5x too
  small.** Two trials one night apart deleted the champion's two concentration channels
  separately, both with membership held bit-identical at 30.30 names, so each isolates one
  mechanism exactly. **#52** deleted the within-leg magnitude transform (each leg
  equal-weighting its top-15): HHI -55%, cost **0.206** of validation Sharpe. **#53**
  deleted the cross-leg agreement premium (a name all four legs pick no longer receives 4x
  a name one leg picks): HHI -26%, cost **0.043**. Three results follow.
  (a) **Restate the constant.** This file has priced de-concentration at ~0.02 Sharpe per
  30% of HHI; #53 measures **~0.05**. The readings that used the old figure (#50, #51, the
  free kill of the fixed-anchor idea) were understated in the same direction; none is
  overturned, and #51's is strengthened — its concentration tailwind should have been
  ~+0.042 rather than +0.017, making the buffer's marginal value on the gate's axis more
  negative than recorded, not less.
  (b) **The corollary is the finding.** At #53's rate, #52's -55% of HHI should have cost
  0.090; it cost 0.206, so **~0.116 Sharpe of magnitude weighting is not concentration** —
  the ordering and spacing of scores inside a leg's top-15 carries real cross-sectional
  information. This re-establishes the square-root-dampening conclusion on the current base
  by a different method: dampening moved one dial, this decomposes two. What is still open
  is whether the 0.116 is *ordering* or *spacing*; a rank-weighted leg target sits between
  #52 and the champion and would split it, but it is a decomposition and will not promote.
  (c) **"The base has absorbed it" does not generalise across components.** #52 was
  pre-registered at 1.15 on the analogy to #51, where four-leg averaging had shrunk the
  buffer's cost saving from 24% to 6%. It landed 1.023 — the component is worth 2.5x what
  it was worth on the single-leg base of trials #18-#21, not less. The reason is
  structural: a name's weight is (legs holding it)/4 times its within-leg magnitude weight,
  so with four legs the two channels **compound**, where on the old base only one existed.
  #51's absorption was a property of churn damping and has no analogue in a weighting
  transform. Adding legs can amplify a component instead of damping it.

- **The risk-contribution count beat the Meucci count in a designed referee, and now has a
  quantitative calibration rather than only a sign.** `research/SUMMARY.md` candidate
  #23(a) argued that this file's "effective risk bets" — a Herfindahl over *marginal risk
  contributions of correlated assets* — is not a count of anything uncorrelated, and that
  `N_Ent` over the diversification distribution (change basis, then count), reported
  conditionally for a fully-invested long-only book, is the measure that is. #52 is the
  only construction found so far on which the two disagree maximally: effective risk bets
  5.99 -> **17.68** (+195%) against N_cond 5.63 -> **5.49** (-2.6%). Validation maxDD moved
  -29.6% -> **-24.3%**, the best ever recorded here (beating #47's -26.9%). The
  contribution count was right. N_cond *did* correct downward as predicted, and over the
  promotion ladder its correlation with holdout Sharpe (+0.632) beats the contribution
  count's (+0.450) — but on the one case built to separate them as drawdown predictors it
  failed, and it missed again on #53. **Keep computing effective risk bets; do not replace
  them.** #53 then calibrated the statistic: at +29% of effective risk bets (a seventh of
  #52's move) the predicted maxDD was -28.8% by linear scaling and it landed **-29.1%**
  against the champion's -29.6%. Two pre-registered calls at effect sizes a seventh apart,
  both right. It is roughly linear in the range this repo works in.

- **`gamma*`, the excess growth rate, is a null on this universe, and the reason is
  mechanical.** `research/SUMMARY.md` candidate #23(b) proposed measuring
  `gamma*_pi = 1/2 (sum_i pi_i a_ii - pi' a pi)` as "the price of concentration",
  denominated in log growth and therefore on the gate's own axis; it was last session's
  top idea. Measured over validation on every rung of the promotion ladder (holdings-only:
  sanitized weight matrix, 252-day trailing realized covariance, only the excess-growth
  term ever formed — never a portfolio return series): baseline 3.92%, #32 5.20%, #41
  5.34%, #42 5.42%, #43 5.26%, #45 5.26%, #51 5.51%. It is not monotone, does not break at
  #43 where every other ladder statistic does, and its **highest** value belongs to the
  **narrowest** book in the table. `gamma*` is dominated by `sum_i pi_i a_ii`, the weighted
  average variance of what is held, so on a momentum book that concentrates into
  high-volatility winners it *rises* with concentration — confirmed independently by #52,
  where equal weighting cut it 5.51% -> 4.17% while improving every diversification
  measure. **It is not a de-concentration statistic here.** Do not re-run it.

- **A free kill, recorded so it is not rediscovered as an artifact.** All four horizon legs
  select from `common`, the intersection of the instruments eligible for *every* lookback,
  so a 63-day leg cannot pick a name lacking 273 days of history — structurally the same
  shape as the `dropna` artifact that cost four trials on the trim. Over the 72 validation
  month-ends, mean `|common|` is 139.7 against 139.8 for the 63-day leg alone and 139.9
  instruments priced; it binds in 9 of 72 months and costs at most **1 instrument**. A
  no-op. The general habit stands and keeps paying: check what a component's code reads,
  then measure how much it reads differently, *then* decide whether to spend a trial.

- **Magnitude weighting's information is more ordinal than cardinal on the K=1 base, and the
  split does not transfer across leg counts either.** #52 (equal weight) and #53 (no
  cross-leg agreement premium) left one quantity unresolved: whether the ~0.116 Sharpe of
  the within-leg magnitude transform that is *not* concentration is the score's ordering or
  its spacing. #54 split it with linear rank weighting (ordering kept exactly, spacing
  discarded entirely), membership bit-identical at 30.2977 names across all three books:
  equal 1.023 / rank **1.123** / champion 1.229, at HHI 0.0425 / 0.0582 / 0.0918. Netting
  each step's de-concentration at #53's constant leaves **spacing 0.045 and ordering
  0.055-0.072** — 55-62% ordinal, against the **37.5%** the single-leg base of trials
  #18-#21 recorded (equal 0.90 -> rank 0.93 -> magnitude 0.98). The two ordering readings
  differ by 0.017 because HHI ratios compound rather than add across two steps; the residual
  is stated, not allocated. **The general point extends #52 rather than repeating it: the
  old base was borrowed for the *share* this time, not the level, and the share did not
  transfer either — four-leg averaging changes not only how much a component is worth but
  what it is worth it for.** Offered mechanism, untested: the cross-leg average already
  imposes a coarse cardinal spacing (a name's weight is (legs holding it)/4 times its
  within-leg weight, the channel #53 priced at 0.043), so a second cardinal spacing inside
  each leg is partly redundant where the ordinal information is not. The within-leg
  weighting axis is now fully mapped — equal, rank, magnitude, and the refuted square-root
  dampening — and should not be revisited without a new mechanism. A third pre-registered
  call for the risk-contribution count also landed here (predicted validation maxDD -27.1%
  at +92% of effective risk bets, got **-26.7%**), so the statistic is now confirmed at both
  ends of its observed range and at the midpoint.

- **The steps the gate adjudicates are individually unresolvable, and this is now measured
  rather than suspected. Compute the paired-bootstrap SE of a candidate's expected effect
  before spending the trial — it is the cheapest screen in the repo.** Every recorded
  trial's validation return series is stored on the same 1,562 days, so the standard error
  of a *difference* — the quantity the gate actually decides on, and the one
  `research/SUMMARY.md` #26 flags as absent from its source — can be bootstrapped directly
  (stationary block bootstrap on the **paired** series, so cross-candidate correlation is
  preserved; robust to expected block lengths of 1 to 63 days). Two facts follow.
  (a) **The pairing works and the naive objection dies.** A single strategy's own Sharpe
  carries SE 0.39-0.44 here; a difference between consecutive ladder rungs carries
  **0.026-0.15**, 3x to 17x tighter, because consecutive rungs correlate 0.909-0.997 daily.
  "The steps are inside the noise of one Sharpe" was never the right objection.
  (b) **And the steps are still not resolvable.** On that tightest available error, **none
  of the six promotions in this repo's history reaches |t| = 2** — the largest is the first
  (t = 1.62), four of six are below t = 0.55, and `P(step > 0)` for #41 and #42 is 0.58 and
  0.60, a coin flip. End to end the ladder is +0.364 at t = 2.18, so the *cumulative* climb
  is (just) distinguishable from zero while its *increments* are not. **The operational
  rule:** the family's SE floor is ~0.026-0.07 for a near-identical construction
  (correlation > 0.98) and ~0.13-0.17 for a structurally different one (correlation ~0.9);
  a pre-registered effect inside that floor buys a point estimate the data cannot resolve
  while permanently raising the DSR bar for every later candidate. #54 passes the screen
  retrospectively (effect -0.134 against SE 0.064); **#53 and #47 do not** (t = -0.74 and
  -0.86) — their conclusions stand as point estimates but their error bars must now travel
  with them.

- **`eta(q)`, the serial-correlation correction to annualised Sharpe, is not estimable at
  this sample length — and the question behind it has a small, uniform, order-preserving
  answer.** `research/SUMMARY.md` candidate #26 recommended measuring
  `eta(q) = q / sqrt(q + 2*sum_{k=1..q-1}(q-k)*rho_k)`. Computed over all 251 lags on the 52
  stored series it looks decisive (range 11.35-27.32 against `sqrt(252) = 15.87`) and it is
  **entirely noise**: under the null the denominator's sampling SD is
  `2*sqrt(sum_k (q-k)^2 / T) = 116.5` against its own value of 252, and a Monte Carlo on IID
  normal noise of the same length reproduces the whole observed spread (simulated sd 4.47 vs
  observed 3.78) with an *upward* bias in the mean. The bounded-lag version is estimable and
  says: `rho_1` is positive for every book in the magnitude-weighted era (+0.022 to +0.043,
  null SE 0.025), so **current-family Sharpes are overstated by ~2-4%**, and the correction
  **re-orders nothing** (Spearman 0.986 across all 51 distinct trials). The one place it
  bites is the headline — the baseline's `rho_1` is *negative* (-0.043) while the current
  family's is positive, so the ladder's recorded climb of +0.364 becomes **+0.276** under an
  L=1 correction, i.e. **~a quarter of the repo's total recorded progress is an annualisation
  artifact of serial correlation changing sign along the ladder.** Also: Lo's HAC standard
  error for a single strategy (0.41-0.43) is *tighter* than his IID formula (0.51-0.53) on
  these series, so quote the HAC one. **General lesson, and it is the same shape as the two
  headline mis-specifications this repo has already paid for: before adopting an imported
  statistic, check it is estimable on the sample you have — simulate it under its own null,
  which costs nothing.**

- **⚠ Standing protocol concern, raised 2026-08-17, now a FOUR-point trend, and the
  break has been localised to one commit. For human attention — this is the most
  important thing in this file.** Promotion scores validation Sharpe only, and the
  holdout is evaluated *after* the decision is made, so the gate structurally cannot
  see a validation/holdout disagreement. What was one case is now a run:

  | # | promotion | validation Sharpe | holdout Sharpe | holdout ann_ret | holdout maxDD |
  |---|---|---|---|---|---|
  | — | `mom_12m_baseline` | 0.865 | 1.140 | 28.2% | -24.1% |
  | 32 | `mom_zscore_overlap6_daily_trim` | 1.107 | 1.224 | 32.7% | -23.3% |
  | 41 | `mom_zscore_overlap6_hzn_avg` | 1.112 | 1.320 | 34.1% | -22.1% |
  | 42 | `mom_zscore_overlap6_hzn_avg4` | 1.120 | **1.377** | **34.9%** | **-20.1%** |
  | 43 | `mom_zscore_hzn_avg4_k1` | 1.187 | 0.875 | 22.6% | -27.4% |
  | 45 | `mom_hzn_avg4_k1_cohort_trim` | 1.201 | 0.813 | 20.6% | -27.4% |
  | 51 | `mom_hzn_avg4_nobuffer` | 1.229 | **0.691** | 17.5% | -30.5% |

  **Escalation 2026-08-21 — the decisive addition, and it is not the fourth point but
  what the full ladder shows.** Laid out end to end, the two splits agree for the
  first four promotions and then stop: `corr(validation, holdout)` is **+0.822** over
  the K=6 era (n=4, holdout climbing 1.140 -> 1.377) and **-1.000** over the K=1 era
  (n=3, holdout falling 0.875 -> 0.691). The sign of the relationship flips at **one
  identifiable structural change** — trial #43 switching the six-tranche
  formation-date overlap off — and every promotion since has been an increment on
  that base which bought validation with holdout, four times, monotonically, with
  holdout annual return now exactly **halved** (34.9% -> 17.5%) and holdout drawdown
  half again wider (-20.1% -> -30.5%). This is no longer "a run of disagreements"; it
  is a dated regime change in what the gate's axis is measuring.
  **What it does not license.** The gate is not mis-measuring itself: #46 compared
  K=6 against K=1 cleanly on validation and the gap *widened*. The two splits
  genuinely disagree about the overlap, and the gate reads only the one that has been
  wrong every time since.
  **Concrete recommendation for the human, stated plainly because four points is
  enough to stop hedging.** `mom_zscore_overlap6_hzn_avg4` (#42) is the best
  strategy this lab has produced on every axis the mission names — holdout Sharpe
  1.377, holdout return 34.9%, holdout maxDD -20.1%, turnover 2.8x — and it is worse
  than the incumbent only on the one axis the incumbent was selected for. Its file is
  intact in `strategies/candidates/`. Reinstating it, and scoring something other
  than raw validation Sharpe, both require edits to frozen files that no session may
  make.
  The earlier three-point statement of the same concern follows.

  Three consecutive promotions, validation monotone up and holdout monotone down.
  Each step followed `program.md` exactly; nothing frozen was touched and this is not
  an engine bug. It is the textbook signature of a gate optimising a statistic that
  has stopped tracking the mission it was chosen to proxy ("beat the current champion
  out-of-sample"). Three aggravating factors, all on record: DSR clustering removed
  deflation as a brake on within-family laddering (11 effective trials against 45
  recorded); `main`'s recorded trial count understates the true number of candidates
  attempted; and **every promotion spends one more look at the holdout — four since
  2026-08-17.** `mom_zscore_overlap6_hzn_avg4` (#42 — validation 1.120, holdout 1.38,
  maxDD -20.1%, turnover 2.8x) remains the candidate a human would most plausibly
  reinstate, and its file is intact in `strategies/candidates/`. Until a human rules,
  sessions should prefer diagnostic work to challengers in this family — the two
  levers that would fix it (scoring something other than raw validation Sharpe, or
  rationing holdout looks) both live in frozen files.
  **Update 2026-08-19: unchanged at three points — no promotion tonight, so no
  fourth data point and no fifth holdout look was spent.** Both of tonight's
  trials rejected, which is the one outcome that leaves the holdout untouched;
  the count of holdout looks since 2026-08-17 stands at four. Worth recording
  that trial #47 landed 0.021 short of the champion on the gate's axis while
  beating it by 1.8pp on validation drawdown and tying the repo's best — a
  second concrete instance, alongside #32/#33 and #42, of the gate's single axis
  discarding a candidate a human weighing risk would want to see.
  **Update 2026-08-20: still three points, no promotion, no fifth holdout look — and
  one supporting argument has been withdrawn while the concern itself got stronger.**
  Three trials tonight, three REJECTs, so the holdout stayed shut and the count since
  2026-08-17 remains four. The withdrawn argument is the "one year is most of the
  result" reading: measured on the stored trial returns, validation Sharpe tracks the
  2020 return (+0.892) and the mean of the other five years (+0.891) equally well, and
  #43's record jump had 2020 flat. **The concern therefore cannot be waved away as a
  2020 artifact, and it also cannot be explained by one.** What remains is the bare
  fact in the table above: three consecutive promotions, validation monotone up,
  holdout monotone down, decided by a gate that reads only the first column. Still
  awaiting a human; both levers live in frozen files.
  **Update 2026-08-21: four points, and the session that produced the fourth one is
  the clearest illustration of the problem yet.** Trial #51 deleted a component whose
  documented justification a pre-trial diagnostic had just measured at 0.003 Sharpe.
  It cleared every rule in `program.md` — beat the champion, DSR 0.979, all gates —
  and its measured effects were: destroy 1.8 effective risk bets, widen validation
  drawdown, widen holdout drawdown, halve nothing it was supposed to improve, and
  take over half its validation gain from the single melt-up year (2020: 130.5 ->
  142.9). **A correctly-run session, following the manual exactly and diagnosing
  before spending the trial, promoted a strategy it does not believe in, because the
  gate's axis said yes.** The fifth holdout look since 2026-08-17 has now been spent
  (five total). Sessions should continue to prefer diagnostic work; the standing
  advice is now stronger than "prefer" — **in this family, a candidate that clears
  the gate should be treated as evidence about the gate rather than about the
  strategy** until a human rules.
  **Update 2026-08-22: still four points (two REJECTs tonight, no fifth promotion, no
  sixth holdout look), but the concern acquires the thing it has lacked since it was
  raised — a second, larger, already-computed split that agrees with the holdout and
  disagrees with the gate.** Computed from `experiments/trials.jsonl` alone, no strategy
  re-run and no new trial, the promotion ladder on all three splits:

      #    promotion                          train    validation   holdout
      -    mom_12m_baseline                   0.949      0.865       1.140
      32   mom_zscore_overlap6_daily_trim     0.978      1.107       1.224
      41   mom_zscore_overlap6_hzn_avg        0.962      1.112       1.320
      42   mom_zscore_overlap6_hzn_avg4       0.970      1.120       1.377
      43   mom_zscore_hzn_avg4_k1             0.935      1.187       0.875
      45   mom_hzn_avg4_k1_cohort_trim        0.942      1.201       0.813
      51   mom_hzn_avg4_nobuffer              0.931      1.229       0.691

      corr(train,      holdout)  +0.887  (n=7)    magnitude-weighted era (n=6): +0.908
      corr(validation, holdout)  -0.498                                         -0.969
      corr(train,   validation)  -0.297                                         -0.947

  **Why this is stronger than the small-n caveat usually allows.** (i) The train column is
  *not monotone in time* (up to #32, down after #42) and neither is holdout; they share a
  shape, not a trend, and validation is the only monotone column — a correlation driven by
  ladder order could not reproduce a non-monotone shape. (ii) Train is not a selection
  split: `program.md` scores validation Sharpe and train enters only as
  `min_train_sharpe = 0.0`, a floor no candidate has approached, so it is out-of-sample in
  the sense that matters, at 14,261 days against validation's 1,562. (iii) Tonight's #52
  is a prospective instance: best train Sharpe of the recent era (0.951 > the champion's
  0.931), best-ever validation drawdown (-24.3%), rejected by the gate on validation
  Sharpe.
  **Two honest weakenings, stated rather than chosen between.** `corr(train, validation)`
  is -0.947 in the era, so "train predicts holdout" and "validation anti-predicts holdout"
  are close to the same fact stated twice, not two independent findings. And the train
  split has its own severe problems — survivorship bias is worst there (1962-2017 scored
  on today's constituents) and its drawdowns run near -55%, outside the validation gate's
  own -45% limit.
  **What this licenses and what it does not.** It does *not* license a session selecting
  on train, or on any statistic it just discovered correlates with the holdout — that is
  the same error one split over, it is forbidden by `program.md`, and it is exactly the
  failure mode `research/SUMMARY.md` candidate #22 names (a criterion with too little
  curvature picks the high-variance candidate). What it licenses is a sharper
  recommendation to the human: **if a second scored quantity is ever added, the train
  Sharpe is already computed for every trial at zero marginal cost, and its correlation
  with the holdout is the highest of anything measured in this repo.** The standing
  recommendation is otherwise unchanged — `mom_zscore_overlap6_hzn_avg4` (#42) is the best
  strategy this lab has produced on every axis the mission names, it is also top of the
  train column among K=6 books, and its file is intact in `strategies/candidates/`.
  **Update 2026-08-23 — still four points (one REJECT tonight, no fifth promotion, no sixth
  holdout look), and the concern changes in kind rather than in size.** The paired-bootstrap
  standard error recorded above was applied to the comparison this whole concern turns on:
  `mom_zscore_overlap6_hzn_avg4` (#42) against the current champion is **Δ -0.109, SE 0.138,
  t = -0.79, P(#42 better) = 0.21**. On the gate's own split and its own statistic the two
  are **statistically indistinguishable**, and the holdout puts #42 ahead by **0.686**. So
  the claim to a human is no longer only "the gate reads the split that has been wrong every
  time since #43"; it is the stronger and simpler **"the gate broke a tie, and it broke it
  the wrong way."** The same measurement shows no promotion in this repo's history cleared
  |t| = 2 on its own step. If a second scored quantity is ever added, two are now available
  at zero marginal cost: the train Sharpe, and a paired-bootstrap SE of the
  candidate-versus-champion difference, which would let the gate decline to promote on an
  unresolvable margin rather than being obliged to.

- **The family's resolution floor is now measured two independent ways, they agree, and
  every remaining idea in the family sits below it.** (a) *Closed form.* Memmel's correction
  to Jobson–Korkie (`research/SUMMARY.md` #29) gives the paired SE of a Sharpe difference
  before any candidate exists: **`SE ≈ 0.568·sqrt(1−rho)`** on this 1,562-day window — 0.031
  at `rho` = 0.997, 0.057 at 0.99, 0.084 at 0.978, 0.171 at 0.909. Checked against the
  bootstrap recorded on 2026-08-23 it reproduces it closely everywhere and near-exactly on
  the two comparisons that matter (#42-vs-champion: 0.140 closed-form against 0.138
  bootstrapped). **Use it as the pre-trial screen; it needs no series and no resampling, so
  it applies to an idea before the file is written.** Carry it as a *floor*, never as a
  significance test — it assumes i.i.d. bivariate normal returns and is liberal under fat
  tails and volatility clustering. (b) *CSCV/PBO*, the first run here (`research/SUMMARY.md`
  #30), on the 12-member four-horizon family: **PBO 0.454, mean OOS rank of the in-sample
  winner 0.537**, averaged over `S` = 8..16. Calibrated on its own null and on a real
  alternative — 12 series at the family's own vol and `rho`, 40 replicates per point — a true
  advantage of `delta` = 0 gives PBO 0.506/rank 0.495, `delta` = 0.10 gives 0.317/0.623,
  `delta` = 0.30 gives 0.023/0.899. **The observed reading sits between `delta` = 0 and 0.05,
  and the statistic has no power below ~0.10.** Against that, the family's observed validation
  Sharpe spread is **0.304**. Two unrelated methods, one number: **this family cannot resolve
  a Sharpe difference below about 0.08–0.10, and selecting its validation-best member is a
  coin flip on out-of-sample rank.** This is the same conclusion the paired bootstrap reached
  from promotion steps (no promotion clears `|t| = 2`), reached a third way. *Do not re-run
  CSCV here* — it will not move without candidates less correlated than 0.978. *One artifact
  caught and discarded:* the regression of the winner's OOS Sharpe on its IS Sharpe has slope
  −0.98, which looks damning and is not — the same slope appears in the control with a **real**
  edge (−1.00) and in pure noise (−0.78), because conditioning on `argmax` induces it
  mechanically. Simulate under the null before believing any selection-conditional statistic.

- **Averaging pays only when its components disagree, and at `rho` ≈ 0.98 there is nothing
  left to average — the fourth averaging axis, and the first killed without a trial.**
  Formation-date (#46), instrument-subsample (#47) and rebalance-phase (#48) vintages all
  lost on top of the four-horizon base; buffer-band vintages were killed free at 0.963 weight
  overlap. **Cross-specification model averaging** — combining the *distinct constructions*
  the lab has already run rather than vintages of one procedure — is the natural response to
  the PBO finding above (if selection is uninformative, average instead) and it passes
  `research/SUMMARY.md` #2's design test, since these are estimates of the same quantity, not
  different return streams, so the capital-dilution tax does not apply. It dies on arithmetic.
  The average of stored return series *is* the averaged portfolio's return before the cost
  difference, and the combined book trades less than its legs, so the free number is a lower
  bound; best subset of each size, cherry-picked ex-post over all `C(13,k)` subsets and
  therefore an optimistic upper bound on any honest a-priori choice: **2-way 1.216, 3-way
  1.209, 4-way 1.205, 5-way 1.202, 6-way 1.197, all 13 1.150, against the champion's 1.229** —
  every one below, monotone decreasing in leg count. At `rho` = 0.978 across four legs the
  volatility falls ~1% (~0.012 Sharpe) while the pull toward the family mean costs several
  times that. **General form, and it now covers all four axes: the aggregation gain is bounded
  by the components' disagreement, so a family that has converged cannot be rescued by
  combining its members.** Check the correlation before proposing any combination.

- **The skip-month has a second structural consequence, and it is the opposite of the one
  that was retracted: it makes the monthly re-target sign-neutral.** `research/SUMMARY.md`
  #24 argued that a constant-weight re-target is a **contrarian** overlay partially cancelling
  the continuation bet, and named this the membership band's best remaining justification —
  a third one, distinct from the cost claim retired earlier and the risk-breadth claim that
  replaced it. Its premise is holdings-only measurable and it fails. Over the champion's 72
  monthly formation trades in validation (L1 weight units): total trade 0.6508, of which
  entries 0.1132, exits 0.0895, re-sizing of names held through **0.4481**; within that
  re-sizing the **pure drift-reset component is 0.0584 — 9.0% of all trade** — and a sign test
  of the executed re-sizing against the drift it undoes splits **0.2257 with / 0.2224 against,
  a contrarian share of 0.496**. There is no systematic contrarian trade for a band to
  suppress. The mechanism is not luck: the composite deliberately skips the most recent month,
  which is exactly the month whose drift the re-target undoes, so signal and drift are
  near-orthogonal by construction. **This does not revive the retracted "second use" claim** —
  that was about *riding* the trailing month in weighting, which #50 refuted at a cost of
  0.276. The point here is the reverse: the skip-month stops the re-target taking a position
  on that month in either direction. **The membership band now has no live justification of any
  kind on the K=1 base** — cost measured at 0.003, expectation refuted here, risk breadth the
  only surviving one and it is not on the gate's axis. (The band is *present* in the reinstated
  K=6 champion and its marginal value there has never been measured; #51 deleted it on K=1.)

- **[CORRECTION, arithmetic only] "Turnover reduction is a spent lever" was measured on the
  K=6 base and the current champion is not on it.** That entry prices the drag at "0.45%/yr ≈
  0.019 Sharpe" from 3.0x annual turnover. Recomputed: `mom_zscore_overlap6_hzn_avg4` 3.11x →
  0.47%/yr → **0.021** Sharpe, but the champion `mom_hzn_avg4_nobuffer` runs **8.32x → 1.25%/yr
  → 0.051** Sharpe. The champion trades 2.7x more and pays 2.4x the drag. **The conclusion
  survives and its reason changes**: 0.051 is still inside the 0.057 floor at `rho` > 0.99, so
  eliminating trading entirely would buy an unresolvable margin — but the entry should not be
  quoted as "the drag is negligible" for this book, and 0.019 is the wrong number for it.

- **A session may correctly spend zero trials, and the bar for doing so is now a table rather
  than a judgement.** Every idea constructible in this family on 2026-08-24 was screened
  against the closed-form floor before anything was written, and all of them failed: the
  two-speed fresh-core/overlapped-tail book (−0.09..+0.05 against a 0.11 floor), K=6 on the
  no-buffer base (−0.09 against 0.14), a log-return score transform (<0.045 against 0.057,
  since #54 prices all spacing information at 0.045), cross-specification averaging and the
  band's expectation argument (both killed outright by free measurements), and deleting the
  skip-month (large but negative by construction, and advised against by
  `research/SUMMARY.md` #11). **Two rules generalise from that exercise.** (i) The screen is
  cheapest applied to the *idea*, not the candidate — the closed form needs only a guessed
  correlation. (ii) **A rationale that would recover a mechanism the journal records as
  helping the holdout is holdout-informed and must be declined even when it is otherwise the
  best idea available** — the two-speed book was exactly that, and it is the first time the
  post-#43 corollary has bound a session prospectively rather than retrospectively.

- **The two splits have opposite resolving power, and the lab measured this only on the split
  that has none. This is the strongest and narrowest form of the ⚠ concern above; read it
  before the older statements of that concern, which it partly supersedes.** Three sessions
  error-barred *validation* comparisons and none had ever error-barred a *holdout* one. Applying
  the same Memmel/Jobson–Korkie closed form to every predecessor of the current champion — using
  only holdout Sharpe scalars already recorded in `trials.jsonl`, no 2024+ data loaded, no
  strategy re-run, no holdout look spent — gives:

      predecessor                          rho     d_val   t_val    d_hold   t_hold
      mom_12m_baseline                    0.896   -0.364   -1.98    +0.449    +1.60
      mom_zscore_overlap6_daily_trim #32  0.921   -0.122   -0.76    +0.533    +2.20
      mom_zscore_overlap6_hzn_avg   #41   0.928   -0.117   -0.76    +0.629    +2.71
      mom_zscore_overlap6_hzn_avg4  #42   0.939   -0.109   -0.78    +0.686    +3.22
      mom_zscore_hzn_avg4_k1        #43   0.991   -0.042   -0.77    +0.184    +2.24
      mom_hzn_avg4_k1_cohort_trim   #45   0.997   -0.028   -0.93    +0.122    +2.67

  **On validation not one of the six is distinguishable from the champion** (largest |t| = 1.98,
  four below 0.80). **On holdout five of six beat it at |t| > 2**, monotone in date-overlap
  content. The holdout window is *shorter* (683 days vs 1,562, SE inflated 1.51x), so this is
  the harder comparison, not the easier one. For #42 the gap clears |t| = 2 at any `rho` > 0.842
  against a 0.939 anchor, so it does not hinge on the unobservable holdout correlation. Upgrade
  the 2026-08-23 formulation — "the gate broke a tie and broke it the wrong way" — to: **the gate
  broke a tie on the one split with no resolving power, and the split that resolves disagrees
  five times out of six.** Boundaries: holdout `rho` is anchored on the validation value and the
  break-even is reported rather than relied on; the closed form is a *floor* on the error bar, so
  every |t| is an **upper** bound on the evidence; and the largest `t` values belong to the most
  correlated pairs, which is arithmetic, not corroboration.

- **Attenuation is the base case; inversion is the finding — and the split between them is now
  calibrated at p ≈ 0.01 rather than asserted.** `research/SUMMARY.md` #33 says that under any
  positive shrinkage `E(alpha|alpha_hat) = kappa*alpha_hat`, a candidate scoring lower on holdout
  than on validation is *predicted*, so the level drop this repo cited for six sessions carried no
  evidentiary weight. Correct, and the corollary was never tested: does the **shape** survive its
  own null? Two independent nulls, both run before the claim was believed — the discipline adopted
  after the `eta(q)` and CSCV-argmax episodes. (a) *Exchangeable holdout ranks* — validation is
  monotone by construction because the gate promotes only on a validation gain, while holdout is
  never selected on; exact enumeration over all 7! = 5,040 orderings, counting **any** split into
  an increasing prefix ≥3 and a decreasing suffix ≥3 so the post-hoc split point is paid for:
  **50/5040 = 0.0099**. (b) *Shrinkage plus correlated noise*, increments drawn at the closed-form
  paired SE between consecutive rungs, 200k sims: **P(shape) = 0.0163 / 0.0159 / 0.0140 / 0.0105 /
  0.0110 at `kappa` = 0.0 / 0.3 / 0.6 / 0.9 / 1.0.** Two unrelated nulls at p ≈ 0.01, and
  **P(shape) is nearly flat in `kappa`** — shrinkage moves the level and does essentially nothing
  to the shape, which is #33's claim turned into a number. **General rule, the third instance of
  the same habit paying: when an imported interpretation rule tells you half your evidence is the
  base case, calibrate the other half against that base case rather than simply keeping it.**

- **The bar a future candidate must clear is now a table, and its shape is this family's
  epitaph.** Composing #29's closed form with `research/SUMMARY.md` #32 (`MBF = exp(−Z²/2)`; at
  even prior odds a 5% posterior-null target needs `t` = 2.43), the validation Sharpe gain
  required is:

      rho to champion   0.999  0.997  0.990  0.978  0.950  0.939  0.900
      gain needed       0.044  0.076  0.138  0.205  0.310  0.342  0.438

  A candidate earns a *small* required gain only by being nearly identical to the champion — and a
  nearly identical candidate has no mechanism by which to produce even that. Buying a real
  mechanism means decorrelating, and at `rho` ≈ 0.90 the bar is **+0.438**, i.e. 1.229 → 1.667,
  half again above anything recorded here on any split. This is the same conclusion the
  resolution-floor entry above reaches, stated as the quantity a session actually has to
  pre-register against. **Apply this table, not the bare 0.057 floor, before writing any candidate
  file: state the expected `rho`, read off the required gain, compare to the pre-registered
  effect.** Nothing remaining in the four-horizon family clears it at any `rho`.

- **Breadth bought with leg disagreement is half-price — not free, and not full price — and
  the trial that measured it is the first to put two of this file's own calibrated constants
  in direct conflict.** The four horizon legs had always *nested*: every window ends at the
  skip-month, so the 63-day leg's data is a subset of every other leg's. #44 had moved the
  redundancy's *dispersion* (12x) and found a null; the *level* had never been moved. Trial
  #55 moved it to the extreme — four adjacent **disjoint** quarters over the same 12-month
  span, everything else bit-identical to the champion — and the premise was verified first,
  holdings-only: mean pairwise leg weight overlap **0.475 → 0.141**, the largest leg
  disagreement ever measured here (formation-date vintages 0.645, subsample folds 0.43–0.48,
  buffer bands 0.963). Two constants made opposite predictions. *(a)* "Breadth arriving from a
  decorrelated vintage costs nothing" (#41 → #42: 47 → 63 names at rising Sharpe and improving
  drawdown) predicted ≈ 0. *(b)* De-concentration at ≈ 0.05 Sharpe per 30% of HHI (#53)
  predicted **−0.077** on the measured −46% HHI. Observed **−0.037**, almost exactly halfway.
  **Restate (a) as a discount, not an exemption**: the concentration price is real on this
  axis and runs at roughly half rate when the names arrive from legs that disagree. #41/#42's
  "free" reading was the same effect at a far smaller de-concentration with a gain on the
  other side that happened to cover it.
  Three riders. **Live is now a precondition with no predictive content at five axes, not
  three** — this is the fifth live averaging axis to lose, and it is the extreme point of one,
  so the screens (overlap, core-vs-fringe) should be used only to kill, never to promote. The
  move is **de-risking, not dilution**: ann_ret −4.2pp against ann_vol −2.9pp, validation maxDD
  *improving* −27.8% → −27.4%, turnover 3.11x → 2.5x — another risk/return-dial pair like
  #32/#33, and one a human weighing risk might want to see. And a **pre-registration that was
  wrong in a useful way**: turnover was predicted to *rise* (each leg re-forms from a window
  sharing no data with its neighbours) and it *fell*. Leg disagreement damps book-level churn
  rather than adding to it, the same 1/N damping already measured across tranches, now across
  lengths. **Do not reason about a book's turnover from its legs' turnover.**

- **The horizon axis is closed by a bracket rather than an assertion, and the tool that closed
  it is a piece of paper.** `research/SUMMARY.md` #3 — write any trend/MA-type signal as its
  weight vector over past returns — sat unexercised for seven sessions. At *score* level an
  equal average of nested momentum legs **is** a single momentum score with a declining step
  kernel over the 252 days before the skip-month. Quarter weights, and the kernel's mean lag
  in quarters:

      #44 geometric 252/159/100/63   [0.569 0.254 0.114 0.062]   mean lag 1.670   -0.021 (K=1)
      #42 champion  252/189/126/63   [0.521 0.271 0.146 0.062]   mean lag 1.750    best
      #41 two-leg   252/126          [0.375 0.375 0.125 0.125]   mean lag 2.000   -0.008 (K=6)
      #55 disjoint  four quarters    [0.250 0.250 0.250 0.250]   mean lag 2.500   -0.037 (K=6)

  **The champion's kernel is bracketed on both sides** — flatter costs 0.008 and 0.037, more
  recency-tilted costs 0.021. The triage also **retrodicts #44 before any data**: geometric
  spacing moves the mean lag by 0.08 of a quarter, so a null was predictable on paper. Two
  boundaries: the bracket's arms sit on two different bases (K=6, K=1), so it is directional
  rather than paired, and all three margins are inside the family's resolution floor
  (0.03–0.14) — what is established is the *shape*, not any single gap. **Practical rule: any
  future proposal that is a linear filter over past returns — another spacing, another leg
  count, another nesting rule, an exponential or a "new" trend signal — should be written as
  its kernel and compared to the row above before a file is written.** Near-identical mean lag
  ⇒ re-parameterisation ⇒ no trial. Boundary from the source: linear filters only; it says
  nothing about the buffer, the magnitude transform, the tranche overlap or the trim.

- **[RE-FITTED AND PARTLY CORRECTED 2026-08-27 — read the entry below this one first; the
  mechanism asserted here for the miss is refuted, and #55 turns out not to have been a miss.]
  The risk-contribution statistic has a second miss, its slope does not survive a change of
  base, and this is the third instance of one general failure.** Three correct pre-registered
  drawdown calls (#52, #53, #54) and one recorded miss (#50, blamed on weight-vector
  staleness). Trial #55 misses again and **staleness cannot explain it** — #55 re-targets
  monthly exactly as the champion does. Effective risk bets +62% (8.54 → 13.84) predicts
  validation maxDD ≈ **−26.1%** at the recorded linear calibration (5.3pp per +195%); observed
  **−27.4%** against the champion's −27.8%. Sign right, size overstated ~3x. ~~The shape: every
  calibration point was fitted on the K=1 base at ~6 effective risk bets, and the reinstated
  base starts at 8.5 — a book whose drawdowns are already dominated by a factor common to all
  its vintages cannot diversify them away by holding more names, so the marginal drawdown value
  of a risk bet must fall as the count rises.~~ **Refuted 2026-08-27: the K=6 base has books
  down at 6.43 risk bets (8.5 is only where the champion sits), and restricting the K=1 fit to
  the K=6 span makes it *steeper*, not shallower — the level-of-count story predicts the wrong
  sign.** What survives is the instruction that followed it — the slope *is* base-specific and
  has now been re-fitted — and the general failure, now at three instances: #52 showed "the base
  has absorbed it" does not generalise across *components*, #54 showed the ordinal/cardinal
  share did not transfer across *leg counts*, and #55 shows a *calibration* does not transfer
  across *bases*. **A constant measured on one construction is a property of that construction
  until re-measured.**

- **The risk-contribution statistic is blind to every risk axis that is not cross-sectional and
  contemporaneous, and that one fact supplies its base-specific slope, both of its recorded
  "misses", and — for the first time — an error bar.** Re-fitted holdings-only on the eight K=6
  and eight K=1 books that have candidate files (75 sampled validation dates, 252-day trailing
  sample covariance), against recorded validation maxDD:

      base   n   effR span     slope (pp maxDD per risk bet)     r      residual SD
      K=1    8   5.94-17.61            +0.492                 +0.978     0.427 pp
      K=6    8   6.43-13.64            +0.322                 +0.733     0.784 pp
      K=6    5 (unique weight matrices) +0.214                +0.697         —

  The recorded +0.453 is **reproduced on its own base** (+0.492); on the reinstated base it is
  35–55% too steep. **Quote +0.32 for the K=6 base, not +0.45.**
  **The mechanism, and it is structural rather than statistical.** Risk contributions are
  computed on a **normalised, single-date** weight vector, so the statistic can only see risk
  sharing that is cross-sectional and contemporaneous. It is therefore blind to (a) **exposure
  scalars** — every de-risking overlay, i.e. the exact class of change a drawdown diagnostic is
  most often asked about — and (b) **formation-date diversity**, which this file already
  establishes as the date overlap's active ingredient. Both move maxDD. This is why the K=6
  slope is shallower at the same counts (part of a K=6 book's drawdown risk is already
  diversified along a temporal axis one date's covariance cannot report, so contemporaneous
  risk bets buy less on top), and it subsumes the ad-hoc "weight-vector staleness" story
  invented for #50.
  **The error bar, measured directly.** Five of the eight K=6 books are groups sharing a
  **bit-identical normalised weight matrix** — the trim is a pure exposure scalar and the
  diagnostic renormalises — so the statistic cannot distinguish them even in principle:
  #32/#38/#40 all sit at effR 6.4343 with validation maxDD −29.11 / −30.28 / −29.11 (**spread
  1.17pp**), and #42/#46 both at 8.4248 with −27.80 / −28.51 (spread 0.71pp). The K=6 fit's own
  residual SD is **0.784pp, max |residual| 1.207pp** — the regression's scatter *equals* the
  scatter among books it is blind to. **Operational rule: on this base, do not pre-register a
  drawdown call smaller than ~1.2pp; it is unfalsifiable.**
  **Consequence for the record: #55 was not a miss.** Its 1.32pp error (0.76pp at the
  unique-book slope) is inside that floor. The statistic's hit rate is better than the entry
  above records; what was actually missing was never an error bar at all, and this is the
  fourth time in this repo that a component's error bar, once computed, changed the reading of
  its point estimate.

- **`research/SUMMARY.md` #39's volatility-weighted cost multiplier, measured: the flat cost
  model under-charges this repo by ~1.4x, it is monotone in weighting concentration, and it
  changes no verdict.** Turnover-weighted ratio of traded names' 252-day trailing daily
  volatility to the universe median, over the full validation split (holdings-only):
  **champion 1.431**, range 1.221–1.466 across sixteen books, K=6 mean 1.427, K=1 mean 1.331.
  On the champion that turns 0.93%/yr of modelled drag into 1.34%/yr, i.e. **0.018 Sharpe** of
  cost the engine does not charge — against #39's pre-registered "even a 1.5x multiplier stays
  under ~0.03 Sharpe". Confirmed as stated. Two additions. The multiplier is **monotone in
  weighting concentration** (equal 1.221 < rank 1.293 < magnitude 1.367–1.388), which is #39's
  own mechanism observed directly: magnitude weighting tilts further into the high-volatility
  tail a flat bps charge under-prices. And although K=6 books carry the higher *multiplier*,
  the **Sharpe** correction is 2–2.5x larger on K=1 books because they trade 2.7x more — so the
  recorded #51-vs-#42 validation gap of **+0.109 narrows to +0.084** once both pay their true
  volatility-denominated cost. Still positive, still inside the resolution floor, verdict
  unchanged. **Carry the caution #39 attaches: this is a cost account, never an objective** — a
  book can lower it by holding placid names and lose far more on selection, which is the closed
  low-vol family.

- **The champion's construction is now fully mapped on its own base, which changes what the
  lab should ask a human for.** After #55 every component of the reinstated champion has a
  measured marginal value: signal definition, kernel shape, leg count, leg nesting, within-leg
  weighting, cross-leg agreement, membership band, weight anchor, tranche depth, re-target
  cadence, and the trim overlay. Each is at a local optimum or a refuted alternative, and every
  component measured only on the retired K=1 base carries a **negative** recorded sign on
  transfer (equal weighting −0.206, no agreement premium −0.043, rank weighting −0.106, weekly
  re-target −0.142, no re-target −0.276, subsample folds −0.021, phase vintages −0.076,
  geometric spacing −0.021, deliberate cohort trim −0.013 measured on *this* base by #46). The
  single exception with a positive recorded validation sign — deleting the membership band
  (#51, +0.109) — is **declined and should stay declined**: choosing it means reading the
  holdout replay table to pick something the veto will not catch, which is the holdout-informed
  reasoning the post-#43 corollary forbids, and its measured effect is to destroy 1.8 effective
  risk bets. **What is left is an input, not a construction.** `program.md`'s own
  human-approval-gated list names point-in-time survivorship-free constituents, fundamentals and
  intraday bars; `research/SUMMARY.md` #34–#36 (added 2026-08-26) put a magnitude on the first
  for the first time — up to 8%/yr of overstatement for this repo's literal recipe, with return
  up, volatility down and drawdown understated, flattering three of `program.md`'s own gates at
  once. A session that finds itself with budget left and no idea above the floor should say
  this rather than spend a trial re-deriving a recorded negative.

- **Regional neutralisation is closed by a bracket, and the bracket's shape is the general
  lesson: a mechanism can be real, large, and still unreachable.** `research/SUMMARY.md` #40
  was the folder's top-ranked buildable idea and the first grouping ever to pass its own #5
  neutralisation screen — for sectors the lab could name no mechanism and the trial duly lost
  0.16, while for regions the mechanism (large country-specific components in international
  returns) is documented. Its premise verified *stronger* than the note claimed: the champion
  holds **63.1%** North-American stock weight against a **35.8%** eligible-name share, a
  **+27.3pp** overweight swinging **43%–91%** across validation, and the four within-group book
  returns correlate only **0.32–0.61** against the 0.978 at which this family's candidates sit.
  It is by a wide margin the most decorrelated grouping available here. Three free measurements
  then closed it without a trial. *(a)* The candidate (within-group demeaning, everything else
  bit-identical) does work: regional-share standard deviations fall **34–52%**, weight overlap
  0.868, positions 62.7 → 64.3. *(b)* Decomposing the champion's own book as
  `R = Σ_g s_g(t)·r_g(t)` and freezing the group shares at their split means puts the **upper
  bound on the entire mechanism at +0.065** gross Sharpe (ann_vol 22.72% → 21.84%, of which
  +0.046 is the pure variance channel) — already under the twice-measured 0.08–0.10 resolution
  floor and under half the +0.138 the required-gain table demands at `rho` = 0.99; the candidate
  captures 34–52% of it, ≈ +0.03. *(c)* That +0.065 is **not constructible**: freezing at the
  realised split mean fits a parameter to the scoring split (forbidden by #22), and both targets
  needing no fitting lose — eligible-name shares **−0.167**, flat 1/4 per group **−0.083**.
  Two riders. Freezing the shares *raises* annual return 0.42pp, so the pooled sort's regional
  timing is mildly value-destroying and the book is not being paid for the bet — it simply
  cannot shed it more cheaply than it costs, which is the long-only discount (`SUMMARY.md` #4,
  #42) arriving on the variance side. And **live is now a precondition with no predictive
  content at six axes**, this being the extreme point of the strongest one: the #5 screen
  correctly separated a live grouping from a dead one and liveness still did not predict payoff.
  A screen that only ever kills is still worth running; it just may not be upgraded to a
  forecast.

- **The `±1.2pp` unfalsifiability floor bound a session prospectively for the first time, and
  the discipline it enforces is to decline to pre-register rather than to pre-register weakly.**
  Last session established that the risk-contribution statistic's K=6 residual scatter (0.784pp
  SD, 1.207pp max) equals the scatter among books it cannot distinguish even in principle, so a
  drawdown call smaller than ~1.2pp on this base is unfalsifiable. Tonight's candidate moved
  effective risk bets 8.73 → 8.06, predicting **−0.21pp** at the re-fitted +0.322 slope. No call
  was made. The general form, and it is the counterpart to "measure the premise before spending
  the trial": **once a diagnostic has an error bar, an effect inside it is not a small prediction
  but an absent one**, and recording it as a prediction would manufacture a hit or a miss out of
  noise — which is how this same statistic acquired two "misses" that later turned out to be
  inside its own scatter.

- **The only genuinely new signal the research folder has ever supplied is also the one this
  universe flatters most, and the screen that shows it is free.** `research/SUMMARY.md` #41
  (negative past-5-year return as a price-only value proxy) cannot have its *mean* priced
  without a trial, but its holdings can. Built under the champion's own buffer and magnitude
  machinery: weight overlap with the champion **0.054** — the most decorrelated object ever
  measured in this repo, next lowest being #55's disjoint legs at 0.141 — on **18.7** positions,
  **49** distinct names ever held, **59.7%** of book weight in a ten-name repeat cast, and a mean
  daily weight change of 0.008, i.e. it barely trades. The cast, several names held on all 1,562
  validation days: BP, HSBC, Barclays, BAT, Lloyds, Bayer, Deutsche Bank, GE, GSK, BASF, IBM,
  Exxon. Three consequences, converting the folder's three stated caveats into measurements and
  adding a fourth. At 0.054 overlap it is unambiguously a **different return stream**, so #2's
  design test applies and it pays the dilution tax measured here at ~0.015–0.02 Sharpe per 20%
  of capital. It is **near-static**, so it is a standing European-financials-and-energy tilt
  wearing a value label rather than a rotating signal. And that cast is the re-aimed
  survivorship caveat observed directly — every one of those names fell for five years and is in
  today's universe *because it survived* — so the conditioning lands squarely on the one quantity
  the free screen cannot bound. **A holdings-only screen can bound an idea's breadth, its
  concentration and its exposure to a known bias while leaving its sign completely open; say
  which of the three you have bounded before concluding anything.**

- **[PROGRAM CHANGE 2026-08-29 — scope note that applies to this entire file.] Almost
  everything above was measured on one family, and the file does not say so anywhere.** The
  lab's first 55 trials were 34 cross-sectional momentum, 8 combinations of it, 5 regime
  switches over it, and 8 others; all 7 promotions were in it. `program.md` now calls that
  one family, `price-trend`, and caps it at 2 trials a session. **Every calibrated constant
  in this file is a `price-trend` constant** — the ~0.05-Sharpe-per-30%-HHI de-concentration
  price, the required-gain table, the risk-contribution slope, the ±1.2pp unfalsifiability
  floor, the resolution floor `SE ≈ 0.568·sqrt(1−rho)`. The last of those is a property of
  the 1,562-day window and transfers; the rest were fitted on one construction and do not.
  `CLAUDE.md` now forbids carrying them into a new family by analogy. Re-measure, or say you
  have not.

- **Breadth was blocked by three mechanical constraints, not by the deflator, and the
  deflator excuse is now measured and dead.** Sessions had good reason to stay in one family:
  strategies received closing prices only (so every volume, liquidity and range mechanism was
  inexpressible), there was no estimator library (so learned models were unimplementable),
  and the only non-REJECT verdict was PROMOTE (so a 0.7-Sharpe result in a new family was
  indistinguishable in `trials.jsonl` from a broken one). All three are fixed. The fourth
  suspected blocker, the deflated-Sharpe bar, turns out never to have been one: at a
  1.2-Sharpe candidate, DSR runs 0.976 / 0.971 / 0.967 / 0.963 / 0.956 at 12 / 16 / 20 / 25 /
  35 effective trials, so thirteen extra *decorrelated* trials cost ~0.013 of DSR and stay
  clear of 0.95. Observed on the night: two decorrelated scouts moved the effective count
  12 → 13 → 14, one each, against 34 recorded price-trend trials that cluster into far fewer.
  **Exploring is cheap. It always was. What was expensive was having nowhere to record the
  result.**

- **The leaderboard's first act was to kill the idea it was built to enable, for free — and
  the kill is more useful than either trial that produced it.** With two decorrelated legs
  finally on the board (`lv_amihud_illiquidity_tilt`, val 0.681 at rho 0.589;
  `sl_ridge_xs_walkforward`, val 0.601 at rho 0.774), the obvious move is to blend one into
  the champion. Priced on the stored validation return series — no strategy re-run, no trial
  spent — every blend loses:

      leg                          rho     10%      20%      30%
      lv_amihud_illiquidity_tilt  0.589  -0.001   -0.008   -0.023
      sl_ridge_xs_walkforward     0.774  -0.028   -0.061   -0.100

  and a 20% Amihud blend would sit at rho 0.9897 to the champion, needing **+0.140** by the
  required-gain table to be resolvable at all. **A decorrelated leg is not enough; it has to
  be decorrelated *and* good.** The Amihud row shows the exchange rate precisely: at 10%
  weight its decorrelation almost exactly pays for its Sharpe deficit (−0.001), so a leg at
  rho ≈ 0.6 needs validation Sharpe ≈ 0.9 before a blend is worth a trial.
  **[THE "rho 0.6 NEEDS 0.9" TARGET IS SUPERSEDED 2026-08-29 (nightly) — see the blend
  arithmetic entry at the end of this file. Solved rather than eyeballed, break-even at rho
  0.6 is 0.749, not 0.9, and the leg's volatility ratio matters as much as its correlation;
  but the bar that actually matters is +2 SE on the blend's own rho, which needs the leg's
  own Sharpe at 1.34-1.42, i.e. better than the champion. The table below and the standing
  rule are still correct and still worth running.]** **Standing rule:
  run this table for any new leg before writing a blend candidate. It costs nothing and it
  has already saved one trial.** Note what this does *not* say — it prices blends against the
  gate's axis only, and `learnings.md`'s own ⚠ concern is that that axis has been the wrong
  one since #43. A leg whose blend is flat on validation and materially better on turnover
  and drawdown is still a thing a human weighing risk would want to see.

- **First reading on two new families, both first-of-family and both honest floors rather
  than leads worth chasing yet.** `statistical-learning` (ridge over eleven causal
  return/range/liquidity/volume features, refitted monthly walk-forward, val **0.601**) clears
  the 0.49 equal-weight floor and little else, and two things about *how* it fails are more
  informative than the number: 15.4x turnover costs it ~2.3%/yr, roughly a third of its
  margin over the floor, because a monthly rank target re-ranks the whole cross-section and
  nothing in the construction asks it to be stable; and three of its eleven features are the
  champion's own lookbacks, which is why its rho is 0.774 — **feed a learner the incumbent's
  features and it rediscovers the incumbent, worse.** `liquidity-volume` (single sort on
  trailing-quarter Amihud ILLIQ, val **0.681**) is the more interesting of the two despite
  scoring below the champion on every axis the gate reads: **1.0x annual turnover** (0.15%/yr
  of cost drag), the highest train Sharpe on the board at 1.001, and rho 0.589 — the most
  decorrelated non-trivial result the lab has. Neither is a challenger. Both are the first
  entries in families that had none, which is the point of a scout.


- **[Measured 2026-08-29, nightly] The blend arithmetic, done properly, says every resolvable
  champion+leg blend needs a leg better than the champion — which closes the "scout a
  decorrelated family, then blend it in" route as currently framed.** The informal target this
  file carried ("rho ~0.6 needs Sharpe ~0.9") was never solved; solved on the stored validation
  series, break-even for a leg of equal volatility at 20% weight is
  `S_x = S_c[sqrt((1-w)^2 + (wk)^2 + 2w(1-w)*rho*k) - (1-w)]/(wk)`, giving 0.554 / 0.652 /
  0.749 / 0.844 / 0.938 / 1.029 at rho 0.40 / 0.50 / 0.60 / 0.70 / 0.80 / 0.90. Two corrections
  fall out. The old rule was too *pessimistic* at rho 0.6 (0.749, not 0.9), so the Amihud leg is
  0.044 short of break-even rather than 0.22. And it omitted `k`, the leg's volatility ratio,
  which moves the bar as much as correlation does — a low-vol leg is materially cheaper to
  blend. **But break-even is not the bar.** A 20% blend sits at rho 0.987-0.994 to the champion,
  so this file's own resolution floor `SE = 0.568*sqrt(1-rho)` puts one paired SE at 0.044-0.064
  and a two-SE improvement needs the leg's own Sharpe at **1.34-1.42** against the champion's
  1.120. Recorded legs: Amihud 0.681 (needs 1.375), ridge-nontrend 0.634 (1.382), group-lead
  0.688 (1.402), seasonal 0.747 (1.415), short-term reversal 0.820 (1.418). The gap between what
  the promotion gate would *accept* (any margin over break-even) and what would be
  *distinguishable from noise* is roughly a factor of two in required leg Sharpe, which is this
  file's standing ⚠ concern arriving on a new axis. Curiosity, not a proposal: `lowvol_equity_tilt`
  — refuted on its own terms — is the only leg on record whose blend point estimate is positive
  (+0.003 at 10%), purely on low rho and low vol.

- **[Measured 2026-08-29, nightly] Family breadth does not buy portfolio decorrelation on a
  long-only book, and this is now measured rather than assumed.** Five family leads from five
  different mechanisms — illiquidity, a learned non-trend block, group lead-lag, calendar
  seasonality, short-term reversal — correlate **0.75-0.85 with each other** on validation. An
  equal-weight ensemble of all five sits at rho 0.740 to the champion, barely below its best
  single member's 0.698, and blends into the seat at -0.010 / -0.025 / -0.045 at 10/20/30%.
  The reason is structural: every one of them is a long-only book over the same ~140 names and
  carries the same market beta, so mechanism diversity does not become return diversity. The
  scout programme's premise — different families give decorrelated legs — holds against the
  *champion* (rho 0.59-0.75, genuinely lower than `price-trend`'s 0.94-0.95) and fails against
  *each other*. Price that into what the leaderboard can be expected to produce.

- **[Measured 2026-08-29, nightly] Outside `price-trend`, turnover differences dominate every
  mechanism comparison the lab tries to run — four consecutive trials, four times.** #56 → #61:
  removing the incumbent's features and fixing the target horizon and band moved validation
  0.601 → 0.634, but gross of costs the new feature block is *worse* (0.690 vs 0.724); the
  entire net gain is the turnover fix (15.4x → 6.0x, worth ~+0.09) minus a feature-swap loss
  (~-0.05). #59 → #60: a date-alignment fix moved 0.671 → 0.747 and turnover 12.4x → 17.1x.
  #58 → #62: holding the laggard half of each leading group instead of all of it scored 0.665
  vs 0.688 net, but 0.848 vs 0.830 *gross* — the sign flips on 4.5x of extra turnover. The
  general form: the cross-sectional signals available outside the incumbent's family are weak
  enough (Q5-universe spreads of 1-7%/yr, ICs of 0.01-0.04) that a 5-10x turnover difference
  swamps them. **A scout that changes selection and turnover at the same time cannot answer a
  mechanism question.** Hold turnover fixed by design, or report the gross decomposition
  explicitly, or accept that the trial measured the broker.

- **[Measured 2026-08-29, nightly] A penalised linear combiner on a 140-name monthly
  cross-section reproduces its own best input, worse — twice, one level apart.** Fed eleven
  features including the champion's 12-1/6-1/3-1 lookbacks, the ridge came back at rho **0.774**
  to the champion and Sharpe 0.601. Fed a four-feature block with the trend features deliberately
  removed, it came back at rho **0.976** to `lv_amihud_illiquidity_tilt` — an unconditional
  single sort on one of its four inputs — and Sharpe 0.634 against that sort's 0.681. This is the
  reachable version of `SUMMARY.md` #51's warning that estimator ranking is noise at this
  cross-section size. **Design rule: a learned candidate is worth a trial only if its feature
  block contains no single member that already works on its own, or if the model is asked for
  something a sort cannot express** — an interaction, a state-dependence — rather than for a
  better ranking of the same names.

- **[Measured 2026-08-29, nightly] Check date alignment against the *trading* calendar, and treat
  unexpectedly low turnover as a symptom rather than a result.** Rebalance dates in this repo are
  the last *trading* day of each month, which on **29.8%** of train-split months is not the last
  calendar day. On exactly those months `date + MonthEnd(1)` rolls forward only to the calendar
  month-end and returns the month that has just *ended*. Trial #59 carried that error and #60 is
  the identical file with the one expression changed to `MonthBegin(1)`: validation 0.671 →
  **0.747**. The same class of error is live in
  `strategies/lib/features.seasonal_same_month_return`, which averages the month that has just
  ended and is therefore traded one month late — measured on train as a null (Q5-Q1 -0.49%/yr,
  t = -0.17) where the corrected alignment gives +15.7%/yr (t = +5.16). The lib file is left
  untouched per the file-permission rule; candidates should carry their own corrected version.
  The transferable half is the detection story: the bug **lowered** turnover 17.1x → 12.4x,
  because repeating the previous month's target stabilises holdings. A stale-signal bug presents
  as a cheaper book, so any screen that prefers low turnover will prefer the broken version.

- **[Measured 2026-08-29, nightly] Three families were declined on free train-split screens, and
  the screens are worth more than the trials would have been.** *(a)* `range-variance`: GK vol
  compression (Q5-universe -0.79%/yr, t = -0.15), vol-of-vol (-2.21%/yr, t = -1.56), the
  close-to-close/GK variance ratio (+0.07%/yr, t = +0.04) and the range-lottery measure
  (-7.95%/yr, t = -4.30, which is just low-vol) are all null or negative. That also answers
  `SUMMARY.md` #47's open question — **the low-vol refutation was never estimator-limited**: a
  7.4x-efficiency range estimator reproduces it slightly *more* strongly than close-to-close vol
  (t = -4.15 vs -3.25). Incidentally the high-minus-low vol spread of **+19.4%/yr on train** is
  this universe's survivorship bias observed directly, and bounds the order of magnitude by which
  it distorts any vol-sorted result here. *(b)* `statistical-arbitrage`: its premise is that
  removing factor structure improves reversal, and here it does the opposite — raw 5-day reversal
  IC **+0.0455 (t = +4.49)**, one-factor residual +0.0375, PCA k=3 +0.0331, PCA k=5 +0.0336. The
  surviving object is raw 5-10 day reversal, decaying to a null by 21 days, i.e. **the strongest
  signal measurable on this universe sits exactly at the horizon the cost model structurally
  forbids** (#18: the premium pays liquidity *providers*, and a book paying 15 bps a side is on
  the other side of it). *(c)* `liquidity-volume`: `SUMMARY.md` #46 predicted from a tier-1
  commissioned replication that log mean dollar volume would beat Amihud `ILLIQ`. Refuted here —
  `ILLIQ` Q5-universe +1.72%/yr (IC +0.0118), ratio-of-means +1.92%/yr (IC +0.0133), **log ADV
  -0.32%/yr (IC +0.0010, t = +0.11)**, a clean null — while the rank correlations replicate the
  source exactly (0.929 and 0.993), so the disagreement is about which end of a near-identical
  ranking pays, not about the measures. Likely cause: on 140 mega-caps log ADV is a pure size
  ranking with no illiquid tail. #45's confound is settled at the same time: `ILLIQ` **within**
  trailing-volatility terciles gives +2.01%/yr (t = +0.84) against the unconditional +1.72%/yr,
  so the existing scout is not a disguised volatility tilt.

- **[2026-08-29, nightly] `SUMMARY.md` #48's pre-registered screen failed and the session argued
  past it; the trial then confirmed the screen.** Heston-Sadka's identifying claim is a *sign
  disagreement* — annual lags positive, non-annual months negative. Measured on train: annual
  +15.7%/yr (t = +5.16), non-annual **+12.8%/yr (t = +3.70)**, both positive, so the contrast
  that separates a calendar seasonal from persistent cross-sectional mean-return differences is
  absent here. The session ran the trial anyway because orthogonalising the two leaves
  +11.7%/yr (t = +3.97), and bought a floor: validation 0.747 at **rho 0.753 to a momentum
  champion** and 17.1x turnover costing ~2.6%/yr. A calendar effect has no business correlating
  0.75 with a four-horizon trend book. **Treat a failed pre-registered screen as an answer, not
  as a hurdle to argue past** — the supplementary control that justified proceeding was real and
  still did not rescue the identification.

- **[Measured 2026-08-30, nightly] A cross-sectional quintile screen over-predicts the book
  it motivates by roughly an order of magnitude, and the lab has been designing candidates
  on it for two sessions.** The exchange rate is now calibrated on a pair built so that
  nothing else could move: `lv_trading_time_reversal` and `pt_raw_reversal_control` differ in
  one expression, run **16.7x against 17.6x** annual validation turnover at **21.8 against
  21.8** average positions, and the score change was worth **+3.35%/yr of Q5-universe spread
  on train** (a null at t = 1.27 turned into a signal at t = 2.81). It bought **+0.03 of
  train Sharpe and −0.11 of validation Sharpe.** The reason is structural, not statistical:
  a 20-name book with a hold-30/enter-20 band holds a **tail**, not a quintile, and
  re-ranking inside that tail moves the quintile statistic far more than it moves the book.
  Applied prospectively the same night, the discount was right — #66 was pre-registered at
  ~+0.04 by this rate against an observed −0.054, inside the same noise band. **Screen on the
  statistic the trial will be scored on. Use the quintile spread only to kill, never to
  size an expectation** — which is the same standing instruction the overlap and
  core-vs-fringe screens already carry, now with a measured magnitude attached.

- **[Measured 2026-08-30, nightly] Outside the incumbent's family, train advantage has
  anti-predicted validation advantage in every reading the lab has taken — three for three,
  two of them designed pairs. Suggestive, not established, and stated with its own null.**

      reading                        train                      validation
      #63 residual excursion         Q5-uni +6.14%/yr (t=4.18)  0.468, below the 0.49 floor
      #64 vs #65 volume rescaling    +0.030 Sharpe              -0.111 Sharpe
      #66 vs #65 5d vs 21d score     +0.119 Sharpe              -0.054 Sharpe

  From `trials.jsonl` scalars alone (free): `corr(train, validation)` is **+0.697** over the
  57 legacy `price-trend`-lineage trials (p < 0.001) and **−0.322** over the 11 trials since
  the 2026-08-29 program change (spearman −0.400, **p = 0.33**), with the ordering nearly
  inverted inside those 11 — the two highest train Sharpes sit near the bottom on validation
  and the two lowest sit at the top. **Three honest caveats.** (i) Nothing here is
  significant: p = 0.33 on the correlation, and 3-of-3 sign agreement is p = 0.25 two-sided.
  (ii) The legacy +0.697 is partly an artifact of 57 near-identical variants of one
  construction, so the smaller sample is the *cleaner* one, which cuts both ways. (iii) There
  is a mechanism and it is **selection**: all 11 were designed after a train screen, so the
  highest train Sharpes belong to the candidates their screens flattered most, which is what
  screen-overfitting looks like from outside — and it is the reading the entry above
  supports. **The competing reading cannot be adjudicated without the holdout and must not
  be**: this file's ⚠ concern records `corr(train, holdout) = +0.887` on the promotion
  ladder, so if train is the split that tracks the holdout then validation is the split that
  is wrong, and tonight is that concern arriving prospectively on five families it was never
  measured in. **Cheapest way to resolve it: every future scout should record its train
  Sharpe as a pre-registered prediction of its validation Sharpe.** At n ≈ 25 the sign
  becomes readable; it costs nothing but writing the number down.

- **[Measured 2026-08-30, nightly] Signal horizon and rebalance frequency are separate
  choices, and "the strongest signal sits at the horizon the cost model forbids" conflated
  them.** At ~21 trading days of spacing a 5-day, a 10-day and a 21-day lookback are all
  **fully disjoint** from their predecessor, so a monthly book pays the same churn whichever
  it scores on: **11.82x / 11.93x / 11.93x** holdings-only on train at an identical 24.3
  names, and **17.3x against 17.6x** observed on validation. The cost objection therefore
  never applied to a monthly book at all. What survives is a *decay* argument, now with its
  first direct evidence: holding the grid fixed, the 5-day score lost **0.054** of validation
  Sharpe to the 21-day one (0.647 vs 0.701) while winning **0.119** on train. A 5-day
  excursion reverts inside the holding month, so a monthly book collects its front and then
  holds a spent position for three weeks. **Restate the claim as "the 5-10 day reversal
  premium is unreachable on a monthly grid because it decays inside the holding period"** —
  a different mechanism from `SUMMARY.md` #18's liquidity-provision account, and unlike that
  one, measurable here. General form, and it is the fourth instance of this repo's oldest
  habit: **before crediting a constraint, check which quantity it actually binds.**

- **[Measured 2026-08-30, nightly] Reversal, not any of the six new families, is the
  strongest non-incumbent mechanism on this universe — and the IC screen that dismissed it
  was asking the wrong question.** A plain 21-day reversal book (20 names, hold-30/enter-20,
  equal weight, monthly) scores validation **0.701** net of 15 bps at 17.6x turnover, second
  only to `str_reversal_monthly`'s 0.820 — and those two correlate **0.98**, so they are one
  object and their gap is inside the resolution floor. Meanwhile the train cross-sectional
  IC at 21 days is a null (+0.0102, t = +0.97). **A null IC and a 0.70-Sharpe book coexist
  because the book buys the extreme tail, not the quintile mean**, which is the same
  tail-versus-quintile point the calibration entry above makes from the other direction.
  Two riders. Reversal books here are cheap in Sharpe and **expensive in drawdown** —
  validation maxDD −38.1% to −38.5%, train −48% to −57%, against the champion's −27.8%. And
  nothing on this board is blendable into the seat: by this file's own solved break-even
  table a leg needs its own Sharpe at 1.34-1.42, and 0.820 is the best there is.

- **[Measured 2026-08-30, nightly] `portfolio-learning` is closed on arithmetic before its
  first trial, by the same bound that closed cross-specification averaging.** Priced on
  stored validation return series (no strategy re-run, no trial spent) and cherry-picking
  the best subset of each size *ex post* — an optimistic upper bound on any honest a-priori
  choice — equal-weight ensembles of the eight recorded legs give **0.834 / 0.829 / 0.819 /
  0.806 / 0.795 / 0.780 / 0.744** at 2..8 legs, monotone decreasing, against the **best
  single member at 0.820**. The whole ex-post-optimal gain is **+0.014**. The cause is in the
  correlation matrix: the legs correlate **0.68-0.98** with each other, and two pairs are
  effectively one object — `lv_amihud_illiquidity_tilt` with `sl_ridge_nontrend_block` at
  **0.98** (the learned combiner reproducing its own best input, confirming the 2026-08-29
  holdings reading of 0.976 on the return series) and `pt_raw_reversal_control` with
  `str_reversal_monthly` at **0.98**. An allocator over these allocates over one thing. This
  is the aggregation bound already recorded — *the gain is bounded by the components'
  disagreement* — reaching the family `program.md` names as "where scouted leads become a
  challenger", and it agrees with `research/SUMMARY.md`'s own 2026-08-30 downgrade of the
  HRP half.

- **[Measured 2026-08-30, nightly] Three more families declined on free screens, and one of
  the nulls passes its own design test — which makes it the informative kind.** *(a)*
  `lead-lag-spillover`: `SUMMARY.md` #53's `DELAY` (Dimson regression on an equal-weight
  universe return with five leads and five lags) is a monthly null — IC **−0.0016
  (t = −0.18)**, Q5-universe +2.04%/yr — and it **fails screen (iii) of #52**, which requires
  horizon decay: the effect is *larger* at three months (+6.85%/yr, t = +1.95) than at one,
  the signature #52 assigns to a slow-moving risk proxy. It is also computable for a mean of
  only **57 names** per date. *(b)* `range-variance`, now seven screened mechanisms over two
  sessions: close-location value carries the **wrong sign** for its own story (IC −0.0208,
  t = −2.48 at 21 days) and rank-correlates **+0.384** with the trailing 63-day return, i.e.
  reversal in costume; and the overnight/intraday decomposition loses to not decomposing —
  overnight sums give Q5-universe +4.33/+5.59/+4.13%/yr against the plain trailing 63-day
  *total* return's **+7.36%/yr (t = +3.48)**, with IC null throughout. *(c)*
  `liquidity-volume`: #53's relative-volume substitute for the uncomputable turnover sort
  does exactly what it is designed to do — `spearman(rel-volume, log ADV) = **+0.045**`
  against the ≈0.78 the note reports for raw and dollar volume — **and predicts nothing**
  (IC |t| ≤ 1.06 at every horizon). With the 2026-08-29 log-ADV null, that says the family's
  live content is `ILLIQ`'s **price-impact numerator** and not trading activity under any
  normalisation, which answers the Lou–Shu question `SUMMARY.md` flags as its natural
  follow-up without the paper. **A null that passes its own identifying test is worth more
  than one that fails it: it rules out the mechanism, not the measurement.**

- **[PARTLY RETRACTED 2026-09-01 — the mean/max *result* below stands and is strengthened by a
  fourth rung; its *explanation* does not, and the standing pre-trial screen it promotes is
  withdrawn. Read the 2026-09-01 entries at the end of this file before using anything here.
  In short: the "tail depth" the entry credits is measured in each operator's own raw score
  units and is not scale-free; standardized, every one of these books reaches the same
  1.46-1.56 SDs into its own distribution, because they all hold the top ~20 of ~140 names and
  therefore buy the same quantile by construction. `sqrt((1+(n-1)rho)/n)` predicts the
  composite score's *dispersion* ratio, not the depth of the book, and the two coincide only if
  book size is fixed in score units rather than in names.]**
  **[Measured 2026-08-31, nightly] The aggregation bound this file states five times — "the
  gain is bounded by the components' disagreement" — is a property of *averaging* operators,
  not of aggregation, and reading it as the latter cost the lab a family.** Every prior
  aggregation result here used a mean: cross-specification model averaging, the five vintage
  axes, the 2026-08-30 ensemble arithmetic that closed `portfolio-learning`, and #67. A mean
  of `n` scores is bounded between its components by construction; a **max** is not. Over one
  fixed set of four family-lead signals, with the book construction, universe, warmup and
  turnover held bit-identical, the operator is worth more than any mechanism the lab has found
  outside the incumbent's family: mean 0.635 (#67), max-of-rank 0.877 (#69), **max-of-z 1.008
  (#68)**, against the best single leg's 0.747 and legs at 0.681 / 0.747 / 0.688 / 0.701.
  #68 is the **best non-`price-trend` result ever recorded here** (previous best 0.820), at
  validation maxDD **-27.6%**, better than the champion's -27.8%.
  **The mechanism, and it is now closed-form.** These signals pay only in their extreme tails —
  a null 21-day reversal IC (+0.0102, t = +0.97) coexists with a 0.701-Sharpe book — and
  averaging shrinks the tail the book buys. For `n` equicorrelated legs the mean operator's
  tail depth relative to a single leg's own is **`sqrt((1 + (n-1)*rho) / n)`**, verified on two
  leg sets an order of magnitude apart in correlation:

      leg set                    mean pairwise rho   predicted   observed
      four mechanisms (train)          0.054           0.539       0.448
      four mechanisms (validation)     0.070           0.550       0.464
      four horizons   (train)          0.646           0.857       0.873
      four horizons   (validation)     0.669           0.867       0.870

  **Use it as a free pre-trial screen for any aggregation proposal in any family**: state the
  leg correlation, read off the mean operator's tail-depth penalty, and propose a max-type
  operator only when the penalty is large. Near-exact at high correlation; it over-predicts by
  ~0.09 at low correlation, where rank correlation and a top-20 tail mean both depart from its
  linear-correlation assumption — a guide, not a law.
  **Corollary that inverts a standing reading: orthogonality is not free breadth under a mean,
  and it is exactly what makes a max work.** The same |rho| ~ 0.05 across four legs is priced at
  **-0.112** by the mean and **+0.261** by the max, both against the best single leg. It also
  closes the `SUMMARY.md` #60 question properly: the family's 2026-08-30 closure *was* measured
  on a confounded statistic (return-series rho 0.68-0.98 against cross-sectional signal rho
  0.054/0.070, the gap being the common long-only market component), and correcting it reopens
  the family — but not for the reason #60 gave. #60's own rationale, that integration buys names
  "jointly attractive but top-decile on none", is false here: **97.6% / 93.2%** of #67's picks
  sit in some leg's own top-20.

- **[Measured 2026-08-31, nightly] Report a mechanism's effect over the arbitrary implementation
  choices it contains, not at the one that scored best — and run the alternative *before*
  quoting the number.** #68's max-of-z at 1.008 and #69's max-of-rank at 0.877 differ only in a
  scoring transform with no principled basis. Measured: `rho` = **0.9690**, closed-form paired
  SE **0.100**, gap 0.131 at **t = +1.31** — **not distinguishable**, so nothing licenses
  preferring either. What survives is the mean/max distinction (max beats mean by +0.373 and
  **+0.242**, the latter at t = +1.53; both max books beat all four legs); what does not survive
  is the *level*. This matters because the level is what a blend is priced on: at rho 0.73 and
  k 0.78 the solved break-even at 20% weight is 0.833, so **this is the first leg in this repo's
  history to clear its own break-even bar on either reading** — and the 20% blend delta is
  **+0.024 (t = +0.53)** at 1.008 and **+0.003 (t = +0.06)** at 0.877. The leg's entire blend
  value swings from "the first positive row ever recorded" to zero across a coin flip.
  **Quote 0.88-1.01 as a range, never 1.008 as a point.** This repo has three recorded cases of
  a headline turning out to be a property of an incidental implementation detail — the `dropna`
  trim cohort (four trials), the forward-fill weight-drift claim (two trials), the
  `MonthEnd`/`MonthBegin` alignment — every one caught *after* being built on. This is the first
  caught before, and it cost one trial.

- **[2026-08-31, nightly] A session declined a challenge it could have won, and the arithmetic
  for declining is the same table that has been in this file since 2026-08-25.** The new leg
  blends into the seat at 1.144 against the champion's 1.120 at 20% weight — it would have
  beaten the champion on validation, plausibly cleared DSR, **reached the holdout gate, spent
  the one unspent split and ended the session**. At the blend's rho of 0.993 the required-gain
  table demands **+0.076 to +0.138** and the point estimate is **+0.003 to +0.024**, i.e. ~0.5
  paired SE. That is exactly the unresolvable margin the ⚠ standing concern is about, and
  promoting on it would have been the sixth instance of the gate breaking a tie on the split
  with no resolving power. **The productive move on a promising leg is to raise the leg's own
  Sharpe toward the 1.34-1.42 that makes a blend resolvable, not to cash a half-SE win into a
  holdout look.** Recorded as the first time this file's own required-gain table has bound a
  session away from a candidate that would have *promoted*, rather than one that would have
  failed.

- **[Measured 2026-08-31, nightly] Three families closed on free screens, one of them the last
  named `program.md` sub-mechanism with no coverage.** *(a)* **`liquidity-volume`**:
  `SUMMARY.md` #58's constant-Amihud `A_C = mean_d(1/dollar_volume)` was argued to be a
  different cross-sectional object from the volume functionals already screened, because it is a
  mean of reciprocals rather than a function of the mean. On train, **spearman(log `A_C`, -log
  mean dollar volume) = +0.993** — there is no Jensen gap on this universe, and by the note's own
  pre-registered rule the family closes properly, `A_C` inheriting log ADV's measured null. The
  source's corr(`A_C`, `ILLIQ`) ~ 0.90 replicates (0.933). *(b)* **ETF-versus-constituent
  lead-lag**, reachable (9 SPDR sector ETFs + VNQ; 8 groups with >= 4 constituents) and dead: the
  ETF's residual of the existing member-median control is a null at every horizon pair
  (IC -0.0095 / -0.0086 / +0.0057), so the ETF is not a new leader; #59's negative-move asymmetry
  has the right sign but t = 1.43, **fails #52's screen (iii)** (flat from one month to three),
  and sits on the leg long-only cannot reach, while the reachable side is a null at t = +0.07.
  *(c)* **`range-variance`**, declined a third session and now with one cause for all eight
  screened mechanisms: the seven previously screened all sort on a cross-sectional **level**, and
  the level *is* the survivorship artifact (raw GK level IC +0.0766, t = +5.75; the +19.4%/yr
  high-minus-low vol spread on train). A within-name de-levelling — 21-day range vol against the
  name's own 252-day baseline — is a clean null (IC +0.0087 / +0.0132, t = +1.00 / +1.56).
  **Remove the level and nothing is left.** `range-variance` is now the only family with zero
  recorded trials, and no session can honestly propose a candidate there on current evidence —
  flagged for the human against `program.md`'s cold-family allocation rule.

- **[Measured 2026-09-01, nightly] The statistic that explained this lab's best
  non-`price-trend` result does not survive standardisation, and the mechanism it named is not
  identified. This retracts the tail-depth account and the pre-trial screen built on it.** The
  2026-08-31 entries explain the aggregation ladder — max-of-z 1.008, max-of-rank 0.877,
  mean 0.635 — by "these signals pay only in their extreme tails, and a mean shrinks the tail
  the book buys", measured as the held book's mean score **in its own raw units**, and promote
  `sqrt((1+(n-1)rho)/n)` to a standing pre-trial screen. Trial #70 added a fourth rung (the
  k=2 order statistic, 0.753) and a free follow-up measured three candidate depth statistics
  over 325 month-ends:

      operator        Sharpe   (1) own-score   (2) standardized   (3) max-scale
      max (k=1)        1.008       2.136            1.562             2.136
      max-of-rank      0.877       0.977            1.127             2.087
      k=2   (#70)      0.753       1.120            1.524             1.676
      mean  (#67)      0.635       0.651            1.464             1.783

      corr with Sharpe            +0.876           -0.053            +0.845

  Statistic (2) — the book's mean score in **cross-sectional SDs of that operator's own
  score**, i.e. how far into its own distribution the book actually reaches — is **flat at
  1.46-1.56 and correlates -0.053 with Sharpe**. It is flat by construction: every one of these
  books holds the top ~20 of ~140 names, so they buy the **same quantile** and cannot differ in
  tail depth. (1) and (3) track Sharpe only because they are **not scale-free** — the maximum of
  four z-scores has a wider right tail than the second-largest or the mean, so "own-score depth"
  reports the operator's own score *dispersion*. `max-of-rank` settles it: shallowest
  standardized depth of the four, second-best Sharpe. The formula predicts the composite score's
  dispersion ratio, which equals a depth ratio only if book size is held fixed in *score* units
  rather than in *names*, and it never is here. **The ladder is real; the explanation is void.**
  Do not price a construction against the 0.245-Sharpe-per-unit rate read off statistic (1) —
  the narrowing, depth-weighting and leg-count levers the 2026-08-31 session listed were all
  priced that way and their prices are withdrawn.
  **General form, and it is this repo's oldest habit arriving on a descriptive statistic rather
  than on code: before crediting a mechanism, check that the statistic naming it is invariant to
  the thing it is not supposed to measure.** Four prior instances were components whose code did
  not read what they claimed (the `dropna` trim cohort, the forward-fill drift claim, the
  `MonthEnd` alignment, `eta(q)`'s estimability). This is the same failure one level up.

- **[Measured 2026-09-01, nightly] What the max operator buys is the union of the legs' tails,
  and the arbitrary normalisation it needs is removable for free. Better than quoting a
  mechanism's span over its incidental choices is building the object that has no span.** Two
  designed pairs, turnover matched holdings-only in advance, settle what the operator is doing.
  *(a)* Requiring **two** legs to endorse a name (the k=2 order statistic, everything else
  bit-identical, turnover 13.18x against 14.55x) costs **-0.255** (`rho` 0.8999, SE 0.180,
  t = -1.42), so the winner's-curse account is refuted. *(b)* Freezing each leg's contribution
  at a **fixed quota** — hold the union of the top 5 names of each leg, never letting the share
  float — scores **0.958** against 1.008 (`rho` 0.9663, SE 0.104, **t = -0.48**), so the
  date-conditioning (per-leg share sd 0.10-0.18, reaching 0.850 of the book in one month) is
  worth nothing measurable. The union of tails is the whole mechanism.
  **The fixed-quota book is invariant to any strictly monotone per-leg transform** — verified,
  not asserted: rebuilt on percentile ranks and on `exp(z)`, **bit-identical** to the z-scored
  book on every date. That removes the exact arbitrariness #69 could not resolve (max-of-z
  against max-of-rank, `rho` 0.9690, t = +1.31, level swinging 0.877-1.008). The reason is
  structural: a `max` compares **across** legs and therefore needs them on a common scale, and
  there is no principled common scale for an illiquidity ratio, a seasonal mean and a 21-day
  return; a quota only ever ranks **within** a leg, where every monotone transform agrees.
  **Standing rule: when an aggregation rule requires cross-component comparability, the
  normalisation it needs is a free parameter in disguise — prefer the rule that needs none, and
  check invariance by rebuilding the weight matrix under an alternative transform, which costs
  nothing.**

- **[FAILS ITS OWN CONTROL 2026-09-02 — read the union-partner triple near the end of this file
  before using this entry. A placebo partner (a hash of the date and the ticker, reading no market
  data) is maximally independent and maximally insignificant and buys +0.017 against the same
  baseline, so independence is NOT sufficient. The +0.175 gap below is untouched; what dies is the
  per-leg linear reading of it, including the "+0.175/3" arithmetic used to decline a fifth leg.]**
  **[Measured 2026-09-01, nightly] A leg earns its place in a union book by being independent,
  not by being individually significant — which inverts the screen a session would naturally
  apply.** Rebuilding the strongest leg alone under the union's own machinery and its own
  joint-coverage pool (#72) gives **0.782** against the four-leg union's 0.958: gap **+0.175**,
  `rho` 0.9119, SE 0.169, **t = +1.04**, or **+0.13** net of the control's measured cost
  handicap (19.0x against 13.7x turnover). Suggestive, not resolvable — but the direction is
  corroborated by a free train decile screen that points the *opposite* way at leg level:
  `seasonal` decile-10 excess **+10.59%/yr (t = +4.16)** against **+3.37 / +2.85 / +1.90** at
  t = +1.68 / +0.76 / +0.54 for illiquidity, group-lead and reversal, with no leg showing a
  reliable non-monotone shape. **Three legs with no individually significant cross-sectional
  content add ~0.18 to a book built on the one leg that has it.** They add *timing
  independence*, not signal: at cross-sectional |rho| 0.054-0.070 the months in which one leg's
  tail is wrong are unrelated to the months in which the others are, so a 20-name book drawn
  from four near-orthogonal tails carries far less month-specific idiosyncratic risk than a
  20-name book drawn from one. It also explains the turnover direction, which the pre-screen got
  backwards: **the union trades less than any of its legs** (13.7x against 19.0x), the same 1/N
  churn damping already recorded across tranches and across lookback lengths.
  Two riders. The machinery confound this trial existed to remove is worth only **+0.036**
  (t = +0.65), so every earlier leg-versus-union comparison in this family **stands as
  recorded**. And the claim rests on one retrospective reading; the prospective test — adding a
  fifth, maximally orthogonal leg — is a ~0.03 effect against a ~0.10 floor and must be run as a
  **leg-count contrast wide enough to resolve** (2 legs against 4 and 5), not as a single
  marginal addition.

- **[Measured 2026-09-01, nightly] A long-only book whose only alternative is cash can exploit a
  calendar effect only if the complement window's return is at or below zero — which closes the
  whole `calendar` half of `seasonality-calendar` in one screen, on a structural argument rather
  than an empirical one.** The effects are large and highly significant on train: turn-of-month
  (before=1, after=3) runs **+36.9%/yr in-window against +12.6%/yr out, +9.63 bps/day at
  t = +4.38**; Mondays **-10.00 bps/day (t = -4.13)**; Nov-Apr **+6.18 bps/day (t = +3.58)**.
  None is reachable. A hold-in-window/cash-out book trades 24x annually (3.60%/yr of drag) and
  nets Sharpe **+0.32 to +0.63** against buy-and-hold's **+1.05**, because the complement window
  still earns +11% to +14%/yr and sitting it out forgoes more than the concentration gains; and
  `max_leverage = 1.0` means overweighting in-window is not available, so the constraint binds by
  construction, not by parameter choice. **Check the complement window's sign before proposing
  any timing overlay here.** This is the third instance of the standing shape — a mechanism can
  be real, large and significant, and still structurally unreachable on this universe (the
  others: 5-10 day reversal, and regional neutralisation).

- **[Measured 2026-09-01, nightly] `range-variance` is now nine screened mechanisms with one
  cause, including its first *asymmetric* one, and the family should be treated as unreachable on
  this universe rather than unexplored.** `research/SUMMARY.md` #61 supplied the one object there
  that is not a width measure — the lottery/`MAX` upper-tail sort — together with a two-number
  test that decides it either way. Precondition **passes**: `MAX(5)`'s top-decile month-to-month
  stay rate is **0.452** (source ~1/3, random 0.10). The identifying sign test **fails**: on train
  single stocks against the forward 21-day return, `MAX(5)` IC **+0.0167 (t = +1.46)** and
  `MIN(5)` IC **+0.0253 (t = +2.11)** — same sign, which is the source's own criterion for "this
  is volatility", and both *positive*, the opposite of the lottery prediction. `spearman(MAX5,
  21d vol) = +0.872`, and **within trailing-volatility terciles `MAX(5)` is a clean null,
  IC -0.0055 (t = -0.75)**. This also resolves #61's objection to the lab's earlier range-lottery
  reading: the note argued that dismissing a significant, correctly-signed range result as "just
  low-vol" used the very confound `MIN` exists to separate — with the separation run, the
  dismissal was right. **`program.md`'s cold-family allocation rule cannot be honestly satisfied
  here and needs a human**: spending a trial would mean knowingly building on the survivorship
  artifact every screen keeps finding, and permanently raising the DSR bar to satisfy a count.

- **[Measured 2026-09-01, nightly] Two more signals confirmed as reversal in costume, and the
  pattern now has a name.** `research/SUMMARY.md` #64 (52-week-high proximity as an *additional*
  signal rather than a replacement momentum score) has its construction objection genuinely
  disarmed — the bounded-ratio turnover blow-up that sank the lab's earlier refutation cannot bite
  inside a per-leg quota, since only the within-leg ordering is read — and it still fails, on its
  own sign: top-20 **-2.74%/yr (t = -1.56)**, bottom-20 **+4.98%/yr**, IC **-0.0248 (t = -1.75)**,
  with `spearman(wh52, reversal) = -0.436`. **A price level measured against a trailing extreme
  carries the wrong sign for its own story on this universe and turns out to be reversal wearing
  a label** — the second instance after close-location value (2026-08-30, IC -0.0208, rank
  correlation +0.384 with the trailing 63-day return). Screen any such proposal against reversal
  before writing a file. Two smaller results filed at the same time: #65's spline candidate is
  declined because the only leg with content has a **step at the top decile** (+10.59%/yr,
  t = +4.16, flat across deciles 1-9) and a top-quantile cut already is that step; and #62's
  standardized unexplained volume **passes** its pre-registered closure rule
  (`spearman(SUV, log ADV) = +0.110`, `spearman(SUV, |return|) = +0.060` — the first volume object
  here that is not a disguised level, so `liquidity-volume` does **not** close) while **failing**
  screen (iii), its IC growing with horizon (+0.0033 / +0.0101 / **+0.0140** at 5 / 21 / 63 days,
  t = +0.50 / +1.45 / **+2.10**), which is the slow-moving-risk-proxy signature. SUV survives as
  the most orthogonal candidate *union leg* ever measured here (|rho| 0.002-0.107 against all four
  existing legs), not as a sort.
  **[RETRACTED 2026-09-02 — the SUV half of this entry only. The recipe as stated is identically
  zero (an OLS with an intercept has residual sum zero on its own fitting sample; largest
  |sum of residuals| 1.6e-11 over 416 name-dates), so every number quoted for SUV above is the
  rounding error of the linear solve, and the |rho| 0.002-0.107 that made it look like the ideal
  fifth leg is what an object with no content scores against everything by construction. The
  two-window repair in `strategies/lib/union_legs.py` is a real object and is also a null on the
  tail statistic. See the entry near the end of this file. The `A_C` and ETF-lead-lag halves of
  this entry are unaffected.]**

- **[Measured 2026-09-02, nightly] `SUMMARY.md` #62's standardized unexplained volume, as this
  lab implemented it, is identically zero — and the property it was selected for is a
  consequence of that. Fifth instance of the repo's oldest failure mode, and the first caught
  on an object the lab had already written a conclusion about.** The 2026-09-01 screen's recipe
  is "log volume on a constant plus |positive| and |negative| returns as separate regressors
  over 21 days, residual sum standardized". **An OLS containing an intercept has residual sum
  exactly zero on its own fitting sample**, so one window for both the fit and the sum returns 0
  for every name on every date. Measured over 416 name-dates: largest |sum of residuals|
  **1.6e-11**, mean **2.4e-13** — the rounding error of the linear solve. An independent
  reimplementation of the stated recipe reproduces that screen's 21-day IC to four decimals
  (**+0.0102** against **+0.0101**), which is what two implementations of one degenerate formula
  do on the same data. **This retracts the reading that SUV is "the most orthogonal signal ever
  measured against these legs" (|rho| 0.002-0.107): an object with no content is orthogonal to
  everything by construction, so that number was a symptom, not a finding.** The literature's
  construction needs two *disjoint* windows (estimation t-63..t-11, event t-10..t, standardized
  by the estimation residual SD); it is implemented in `strategies/lib/union_legs.py` and is
  well-behaved (median -0.025, quartiles ±1.42, 99.96% inside ±10 once a units floor on the
  estimation residual SD guards a degenerate fit). The repaired object is **also a null** on the
  statistic a book is scored on — top-20 excess +0.09%/yr (t = +0.08), top-10-of-pool
  **-0.77%/yr (t = -0.51)** — so `SUMMARY.md` #62's sort is declined either way, but for the
  right reason now. **The general habit, at its fifth instance and now with a cheap test
  attached: when a screen reports a suspiciously clean orthogonality, print the object's own
  dispersion before believing it.** Prior instances: the `dropna` trim cohort (four trials), the
  forward-fill weight-drift claim (two trials), the `MonthEnd`/`MonthBegin` alignment,
  `eta(q)`'s estimability.

- **[Measured 2026-09-02, nightly] The union book's second slot is indistinguishable from a coin
  flip on both splits, and the standing "legs earn their place by independence" claim does not
  survive its own placebo.** Three two-leg fixed-quota union books, each `seasonal` plus one
  partner, with breadth, churn, warmup, joint pool and machinery matched holdings-only in
  advance (20.1-21.0 names, 13.0-13.4x train turnover, same 350 months):

      arm  partner    partner's own tail        vol/pool   d vs #72    SE      t     train   val
      A    reversal   +2.31%/yr (t=+1.29)         1.230     +0.004   0.1373  +0.03   0.806  0.786
      B    suv        +0.09%/yr (t=+0.08)         1.140     +0.131   0.1360  +0.96   0.810  0.913
      C    placebo    zero by construction        1.005     +0.017   0.1139  +0.15   0.834  0.799

  Arm C's partner is a hash of the rebalance date and the ticker: it reads **no market data at
  all**. **Not one of the three is distinguishable from the single-leg baseline (#72, 0.782), the
  entire spread across all three partners (0.127) sits inside one paired SE (~0.13), and on the
  9.1x longer train split the three span 0.028 — with the coin flip winning it.** The two splits
  also disagree on the ordering (train C > B > A, validation B > C > A), which is this file's ⚠
  standing concern arriving inside one designed family rather than along a promotion ladder.
  **What this refutes and what it leaves standing.** The 2026-09-01 claim that "a leg earns its
  place in a union book by being independent, not by being individually significant" rests on
  #71-vs-#72 at t = +1.04. A placebo partner is maximally independent *and* maximally
  insignificant and buys +0.017, so **independence is not sufficient** and the claim as written
  fails its own control. The 1-leg → 4-leg gap itself (+0.175, t = +1.04) is untouched; what dies
  is the **per-leg linear reading** of it — the gain is not delivered by the first partner and
  must not be priced at +0.175/3, which is exactly the arithmetic the 2026-09-01 session used to
  decline the fifth leg as a "~0.03 effect". If the gap is real it is a **threshold in leg count**,
  not an increment, and it has never been measured at three legs.
  **Two accounts were killed by free diagnostics rather than by trials, in the order they were
  proposed.** *Style tilt in costume*: SUV's picks sit at 1.140x the pool's 21-day volatility
  (above it, not below), pool-average log dollar volume (-0.029), below-pool ETF share (0.127 vs
  0.149) — refuted. *Partner volatility*: it ordered arms A and B correctly and predicted arm C
  highest; C landed **below** B, refuting it one trial after it was proposed.
  **Method, and it is the transferable half: a placebo arm is the cheapest falsification this lab
  has and it had never been run.** It cost one trial and converted a surprising result into one
  draw inside a standard error. Given this file's record of mechanism accounts retracted a session
  or two after being built on, **run the placebo before building on a surprise, not after.**

- **[Measured 2026-09-02, nightly] The cost of a calendar overlay is set by how many times it
  crosses the window boundary, not by how wide the window is — which closes the `calendar` half of
  `seasonality-calendar` a second time, on cost, after its sign condition finally passed.**
  `research/SUMMARY.md` #67 argued the 2026-09-01 structural closure tested the wrong window: its
  complement pooled ordinary mid-month days with the T-8..T-4 window the payment-cycle mechanism
  says is *negative*. Measured on train, equal-weight universe, offsets relative to each month's
  last trading day: **T-8..T-4 runs -0.388 bps/day** (t = -0.22, -0.97%/yr if held always) against
  T-3..T+3 at +12.43 bps/day (t = +8.34) and all other days at +9.02. **So the closure's own
  binding condition — the sat-out window must earn at or below zero — is met, and the note's test
  passes.** The overlay is still unreachable, and the reason generalises. Excluding a 5-day window
  costs **23.8x** of annual turnover, *the same as holding only in-window*, because either way the
  book exits and re-enters once a month: turnover is a property of the **boundary crossings**, not
  of the window's width, and #67's "~12 round trips against 24" is wrong for that reason. Priced:
  gross Sharpe rises **1.050 → 1.216** (the mechanism is real and works gross), and net it falls to
  **0.966**, below buy-and-hold. Decomposed, sitting out T-8..T-4 avoids **+0.230%/yr** of loss
  against **-3.565%/yr** of transition cost, a 15x deficit. **General rule: a monthly calendar
  overlay on this universe must find a window losing more than ~3.6%/yr — about -30 bps/day over
  five days — and the most negative single offset measured here is -1.26 bps/day.** Two riders: the
  window is regime-dependent (US settlement went T+3 → T+2 in 2017 and T+1 in 2024, and the note
  itself warns the predicted day shifts with it), and every neighbouring specification tested
  (T-7..T-4, T-7..T-3, T-8..T-3, T-6..T-4) nets between 0.886 and 0.943, all below buy-and-hold.

- **[Measured 2026-09-02, nightly] The lab's seasonal leg is better identified than the lab
  thought, and the correction comes from running the source's own test rather than the one the lab
  chose.** `SUMMARY.md` #66 says the 2026-08-29 session over-read its Heston-Sadka failure: that
  screen wanted annual lags positive and non-annual *negative*, measured both positive, and
  concluded the identification was absent. Keloharju-Linnainmaa-Nyberg predict exactly that and use
  a different contrast — rank the same assets on same-calendar-month history versus
  other-calendar-month history and check that only the former carries information. Run on train,
  monthly, all 140 instruments: **same-calendar-month mean IC +0.0632 (t = +6.98)** against
  **other-month mean IC +0.0143 (t = +1.49)**; top-20 excess +6.90%/yr (t = +4.73) against
  +4.01%/yr (t = +2.23). **The discriminating test passes.** This matters beyond the seasonal leg,
  because the other-month mean is precisely the "this name has a high unconditional mean return"
  channel that survivorship bias inflates — so the family's strongest object is **not** explained by
  the artifact that closed `range-variance`. Note also that the lab's leg subtracts the other-month
  mean and the raw same-month mean scores slightly higher on both statistics (+0.0632 vs +0.0573,
  +6.90 vs +6.63%/yr); the difference is far inside the resolution floor and is **not** worth a
  trial, but the demeaning should stop being described as adding identification — the free control
  is what supplies it.

- **[Measured 2026-09-02, nightly] `SUMMARY.md` #69's ETF-only seasonal leg — the folder's
  top-ranked source of an orthogonal leg — is dead on this universe, and its own pre-registered
  precondition is what kills it.** The note asks for an annual-lag count first. Measured: ETFs have
  median 16.3 years of history and **only 5 of 42 reach 20 years**; requiring the leg's own 5
  same-month observations leaves **149 of 612 train month-ends** with 20+ ETFs scoreable, the first
  in **2005-08**. And the content is absent where it is computable: ETF-only same-calendar-month
  mean gives **IC -0.0049 (t = -0.19)**, same-minus-other **-0.0005 (t = -0.02)**, top-8 excess
  +1.64%/yr (t = +0.74) — against +0.0632 (t = +6.98) for the same construction on the full
  cross-section. **The source's claim that seasonality strategies on well-diversified
  characteristic portfolios are about as profitable as single-stock ones does not replicate here.**
  Consequence worth carrying: this repo's seasonal effect is a **single-stock** effect, which
  removes the survivorship-relief argument that motivated the ETF version — though the
  other-month control above bounds that worry from the other side.

- **[Measured 2026-09-02, nightly] `range-variance` is declined a fourth session, and for the first
  time on the statistic its own defence rested on.** Three sessions closed the family on ICs and
  quintile spreads. That was open to a real objection the lab itself supplies: `learnings.md`
  (2026-08-30) records that a **null IC and a 0.70-Sharpe book coexist here**, because a 20-of-140
  book buys the tail rather than the quintile mean, so an IC screen cannot close a family whose
  candidate would be a tail book. The one object in the family that is not a cross-sectional level
  — and the level *is* the survivorship artifact — is within-name de-levelled range volatility
  (21-day Garman-Klass against the same name's own 252-day GK baseline), screened in 2026-08-31 as
  an IC null and declined. **Measured tonight on the tail instead: top-20 excess -0.97%/yr
  (t = -0.63) and bottom-20 -0.27%/yr (t = -0.20) — both ends dead, and the top end is the wrong
  sign for a book.** The de-levelling is also only partial: `spearman(DLRV, raw GK level) = +0.563`
  and `spearman(DLRV, 21d reversal) = +0.235`, so more than half of it is still the level artifact
  plus some reversal. **Ten screened mechanisms across five sessions, one identified cause, and the
  last escape hatch closed on its own terms.** The standing recommendation to the human is
  unchanged and now better evidenced: this family is **unreachable on this universe rather than
  unexplored**, and `program.md`'s cold-family allocation rule cannot be honestly satisfied here —
  spending the trial would mean knowingly building on the survivorship artifact and permanently
  raising the DSR bar to satisfy a count.

- **[2026-09-02, nightly] The train-Sharpe-as-prediction sample breaks its streak.** Six
  consecutive non-`price-trend` scouts had under-predicted validation. Tonight's three:
  #73 train 0.806 → val **0.786** (over), #74 0.810 → **0.913** (under), #75 0.834 → **0.799**
  (over). Two of three over-predict, so the level story the last session offered as the competing
  explanation (these books all hold ~20 of ~140 names on a train split with a smaller universe and
  longer survivorship conditioning) no longer accounts for the sample on its own. n = 20 outside
  `price-trend`; still unresolved, still free to keep recording.

- **[Measured 2026-09-03, nightly] `portfolio-learning` is inert to leg quality, on three
  independent controls, and should be closed.** The union leg-count ladder is now complete and
  has an intercept. On validation: **0.759** (four legs replaced by hashes, #77) / 0.782 (one
  leg, #72) / 0.833 (mean of the three 2-leg arms, #73-#75) / **0.889** (three legs, #76) /
  0.958 (four legs, #71) — monotone, R² 0.974, slope +0.0505 per leg, fitted intercept 0.7433
  against a zero-leg rung *pre-registered at 0.75*. The shape survives its hardest control and
  is not an extrapolation artifact. It is still empty, for three reasons that only appear
  together. **(i)** Against the hash book, the seasonal leg — the only leg here with significant
  train content (decile-10 +10.59%/yr, t = +4.16) — is worth **+0.023 (t = +0.13)**, and the
  four-leg headline object is worth **+0.199 (t = +1.11)**. *No rung is individually
  distinguishable from a book that reads no market data.* **(ii)** Train disagrees about the
  shape: 0.471 / 0.577 / 0.814 / 0.696 / 0.678, an inverted U **peaking at two legs**, on a
  split 9.1x longer. **(iii)** #79 swapped in a leg measured **+0.236 better standalone** with
  everything else bit-identical and churn matched in advance, and the book moved **−0.003
  (t = −0.03)**. With the 2026-09-02 placebo partner outscoring a content partner, that is four
  readings agreeing: **the union responds to the number of orderings it is handed, not to their
  content.** The planning corollary is what matters — *no improvement to a leg can reach a union
  book*, so there is no route from the scouting programme to a challenger through this
  construction. Cleanest single comparison: the upgraded leg **alone** scores 0.917 at **1.2x**
  turnover; wrapped in the union, 0.954 at **13.6x** — +0.038 (t = +0.24) bought with ~1.9%/yr
  of costs. Nine trials in this family; stop building union books.

- **[Measured 2026-09-03, nightly] The first leg improvement in this repo that came from a stated
  mechanism rather than from a screened table — and the mechanism is *measurement*, not a
  premium.** `SUMMARY.md` #71's peer-relative scoring benchmark (distinct from the regional
  *weight* neutralisation this file closed by a bracket: that is what the book is exposed to,
  this is what each name's score is measured against) was screened free on all four legs and
  then tested only where it had an argument. `ILLIQ` is |return| / dollar volume, a price-impact
  ratio whose **cross-region level is partly set by the venue** — tick size, lot size,
  settlement, listed float — so region-demeaning should beat sector-demeaning, because venue is
  a regional property and not an industrial one. It does: train IC **+0.0347 (t = +4.47)**
  region against **+0.0145 (t = +1.59)** sector, from an unconditional +0.0186 (t = +1.78).
  Trial #78 scored validation **0.917** against the seated family lead's 0.681 (+0.236,
  `rho` 0.8323, SE 0.2329, t = +1.01) at **1.2x annual turnover** — 0.18%/yr of drag, the
  cheapest book on the board by an order of magnitude — with churn matched holdings-only in
  advance (0.81x against 0.77x), so it provably did not measure the broker.
  **Four free controls, all passed, and they are the reason to believe it rather than the
  score.** Both tails move correctly (top-20 +4.25 → +5.55%/yr, bottom-20 −3.29 → −3.87). The
  same operator on the two **unit-free** legs does nothing or hurts (seasonal +6.73 → +5.03,
  reversal +2.70 → +2.89) — the discriminating prediction of a venue account, which a general
  "peer benchmarks are good" account does not make. It is not size in costume: region-relative
  `ILLIQ` rank-correlates **−0.912** with region-relative log ADV, yet that size sort's own
  top-20 is a null (+0.58%/yr, t = +0.41) — the 2026-08-29 shape again, two near-identical
  rankings disagreeing about which *end* pays, and further confirmation that a 20-of-140 book
  buys a tail rather than a quantile mean. And the account is **bounded**: it does not rescue
  log ADV, because it explains a ratio whose numerator and denominator scale differently by
  venue, not a level.
  **Transferable rule: before neutralising a score against anything, ask whether the thing being
  removed is a unit or a return.** Removing a unit is free measurement hygiene; removing a
  return is removing signal, and this repo has a bracket showing that loses.
  **Also, the standing "a cross-sectional screen over-predicts the book it motivates" rule ran
  backwards here** — the screen's +1.30%/yr of extra tail excess was worth +0.236 of Sharpe, not
  the ≤+0.06 the rule implied, and the trial was pre-registered at 0.72 on that rule. The rule
  was calibrated on a designed `price-trend` pair that changed the *ranking inside a tail*; this
  change moved which names are in the tail at all. Do not apply it to an operator that changes
  the score's scale rather than its ordering within the book.

- **[Measured 2026-09-03, nightly] `research/SUMMARY.md` #70's eigenvalue screen fails its own
  placebo, and the way it fails is the repo's oldest habit arriving on the folder's statistic
  rather than on the lab's.** Fourteen rank-based zero-investment managed portfolios built from
  the lab's own characteristics, PCA'd on the daily covariance. The note's statistic —
  spearman(eigenvalue, |PC mean|) — comes back **+0.776**, which reads as a clean pass. It is
  not one: `|PC mean| = |PC Sharpe| × PC vol`, PC vol spans 17.7% to 0.87%, and shuffling the
  observed Sharpes across PCs with vols held fixed gives a null **mean of +0.584** and
  **p(≥ obs) = 0.124**. The scale-free version is **+0.367**, under the n = 14 critical value.
  What survives is weaker and different: the seven PCs holding 90% of variance carry **0.842**
  of the squared Sharpe against a placebo mean of 0.502 (p = 0.014) — but that is the *bottom*
  seven being quiet, not the top being strong, since the two largest |SR| sit at PC4 and PC6
  (var shares 0.065 and 0.045) while PC1, at 38% of variance, ranks 10th of 14 on |SR|. So
  low-eigenvalue directions are safe to shrink and mean returns do **not** line up with the
  variance ordering; by the note's own decision rule that is a decline, and
  `statistical-learning` gets no trial from it. **Seventh instance of "check that the statistic
  naming a mechanism is invariant to the thing it is not supposed to measure", and the first
  caught on an external proposal before a trial was spent.** The generalisation worth keeping is
  the *method*: when a screen's statistic is a product of the quantity you care about and a
  quantity mechanically tied to the axis, permute the first and hold the second — it costs
  nothing and it is the difference between +0.776 and p = 0.124.

- **[Measured 2026-09-03, nightly] `SUMMARY.md` #72's distance method is declined with its pool
  precondition PASSING and its content precondition failing — which is the informative
  direction.** The note predicted the matching pool would be thin on ~145 names across 15
  regions. It is not: best-partner SSD runs at **0.134** of the median admissible partner's
  within region (0.255 sector, 0.098 universe-wide), and ETFs take 0.396 of best-partner slots
  against a 0.300 universe share — over-represented, not dominant. The mechanism is simply
  absent. Pair-spread z-scores against the forward 21-day return: top-20 excess **−0.6 / +1.0 /
  +0.7 %/yr** (t = −0.49 / +0.64 / +0.45) for region / sector / universe matching, IC
  t = +0.48 / +0.52 / +1.14, and **GGR's own >2-formation-SD divergence trigger** (11-14
  names/date) at −1.8 / −0.5 / +0.8 %/yr (t = −0.73 / −0.26 / +0.38). The sign control fails
  too — within region the **rich** side has the higher forward return. And it is partly the
  incumbent in costume: spearman(−z, 21-day reversal) **+0.307**, spearman(−z, 252-day
  momentum) **−0.304**. Partner stability is 0.420 month-over-month and **0.139**
  year-over-year against ~0.01 for a random draw, so the "partner" is largely refitted each
  year rather than an economic pairing. This is `statistical-arbitrage`'s first genuinely
  *conditional* object, which was the open half of the family's earlier unconditional-IC
  decline; the family is now declined on the test it asked for.

- **[2026-09-03, nightly] The train-Sharpe-as-prediction record, four more readings.** #76 train
  0.696 → val **0.889** (under), #77 0.471 → **0.759** (under), #78 0.917 → **0.917** (exact
  to three decimals, the best reading ever recorded here), #79 0.650 → **0.954** (under). n = 24 outside `price-trend`; three of
  four under-predict again, and the one exception is the only book in the set that is a plain
  single sort rather than a union. That is a hypothesis worth recording rather than a finding:
  the under-prediction may be a property of the union machinery's small early-sample pools
  rather than of the splits. Still free to keep recording.

- **[Measured 2026-09-04, nightly] The concentration axis is now bracketed in a second family,
  and `price-trend`'s constant does not merely fail to transfer — it transfers with the wrong
  sign. This is the strongest form the `CLAUDE.md` scope rule has yet taken.** Three trials on
  one night, each moving the seated `liquidity-volume` lead's concentration and nothing else,
  on validation (the only split on which they are comparable — see the sample caveat below):

      book                            breadth    HHI          validation   t vs seated
      hold-15/enter-10        (#80)     12.4   0.0809 (+103%)    0.874        -0.46
      hold-30/enter-20 rank-wt (#81)    25.2   0.0521 ( +31%)    0.868        -0.96
      hold-30/enter-20 equal (seated)   25.2   0.0398             0.917          —
      hold-45/enter-30        (#82)     36.9   0.0273 ( -31%)    0.942        +0.36

  Monotone in breadth across a 3x span, on both arms, through both channels — cutting names
  and re-weighting at bit-identical membership (#81 returned `avg_pos` 24.3 against the
  seated 24.29, so the isolation held exactly). In `price-trend` every one of those arrows
  points the other way: ordering-only re-weighting is worth **+0.100** (#54) and
  de-concentration is priced at **~0.05 Sharpe per 30% of HHI** (#53). Here re-weighting is
  worth **-0.049** at the same +31% of HHI and de-concentration *gains*.
  **The mechanism, pre-registered and surviving.** A momentum composite's score is a direct
  estimate of expected continuation, so tilting capital up its ranking buys forecast. This
  score's cardinal content is not a forecast: decomposing `log ILLIQ ~ log|r| - log(dv)` on
  train, the denominator alone is a **size ranking this family has measured as a null four
  times** (top-20 +1.94%/yr, t = +1.88) and the numerator alone is the **survivorship-inflated
  volatility level** (+8.53%/yr, t = +3.62) that is the single identified cause behind
  `range-variance`'s eleven closed mechanisms. So the region-relative `ILLIQ` score is
  monotone in tail excess (+4.31 / +5.63 / +7.09 / +9.90 %/yr at top-20 / 15 / 10 / 5) while
  **that extra mean does not survive the variance it costs to reach it.**
  **Read the shape, never the levels.** The four books correlate **0.959-0.992** on validation,
  so by `SE = 0.568*sqrt(1-rho)` no single gap here is resolvable (|t| 0.36-0.96) and the
  +0.025 new lead is a quarter of a standard error. What is established is the ordering across
  a 3x breadth span, not any gap in it. **The axis is closed: no fourth point, in either
  direction.**
  **The transferable consequence is about the other twenty-five books, not this one.**
  `hold-30/enter-20` was adopted by the first non-`price-trend` scout and copied unexamined
  ever since, and it was designed on the **full ~140-name cross-section**, where enter-20 buys
  a top-14% tail. The region operator shrinks its own pool to ~77, so the same band buys the
  top 26% — and the repair that "restores the design quantile" (#80) is the arm that **loses
  worst**. The band is not too narrow relative to the pool; it is too narrow full stop, in the
  one family where that has been tested. Any book here whose operator restricts its pool
  should have its band re-bracketed rather than inherited.

- **[Measured 2026-09-04, nightly] A band-width change silently changes the *train* sample in
  this repo, and every past and future band comparison has to report coverage.** A wider band
  raises the minimum scoreable pool a month must supply, and this universe's pool grows over
  its history, so the three bracket points above run on **546 / 381 / 227** of 666 train
  month-ends, first scoreable in **1972-07 / 1986-04 / 1999-02**. Validation is unaffected
  (72 of 72 for all three), which is why the bracket is quoted on validation alone. Two
  consequences worth carrying. #82's train Sharpe of 0.62 and train maxDD of -46.1% are
  measured on a 1999+ window that excludes most of what the other two books are charged for,
  so **the reading is inadmissible to the train-as-prediction record** (n stays at 26). And a
  band comparison scored on train anywhere in this repo's history is comparing samples, not
  constructions. Sixth instance of this repo's oldest habit — check what a component actually
  reads — and the first to land on a *sample* rather than on a statistic or a line of code.

- **[Measured 2026-09-04, nightly] The lab ran the first control designed to break one of its
  own passing results, and the result survived twice — once against the folder's proposed test
  and once against a sharper one the folder did not propose.** `SUMMARY.md` #76(b) predicted
  that region-demeaning should be nearly inert on a unit-free percent-cost proxy if the
  2026-09-03 venue-unit account of the family lead is right, and should help as much as it
  helped `ILLIQ` if the account is wrong. Measured on train (top-20 excess over the scoreable
  pool): `ILLIQ` **+3.67 -> +4.31 %/yr**, FHT **+1.77 -> +1.00 %/yr**. The operator helps the
  unit-set ratio and *hurts* the unit-free fraction. **The account passes its own falsification.**
  A second, sharper control the folder did not ask for splits the ratio itself. Demeaning only
  the **denominator** (`log dv`, the half whose units the account blames) reproduces **+0.52 of
  the +0.65** total gain; demeaning only the **numerator** (`log|r|`, a return) is worth
  **-0.43**, i.e. the wrong sign. That is this file's own 2026-09-03 rule — *before neutralising
  a score against anything, ask whether the thing being removed is a unit or a return* —
  measured directly on both halves of one object for the first time, rather than inferred from
  which legs the operator helped.
  **A competing account specific to this repo's code was proposed and refuted for free.**
  `load_prices` forward-fills closes across foreign holidays while `load_panels` does not
  forward-fill volume, so the first traded day after a holiday carries a multi-day return
  against a one-day volume — inflating `ILLIQ` in proportion to a name's local holiday density,
  which is a *regional* property that region-demeaning would also remove. Rebuilding `ILLIQ`
  on days where day `t` and day `t-1` both traded gives `spearman(standard, clean) = +0.999`
  and an identical region gain (+0.65 either way). The artifact is real in principle and
  absent in magnitude. **Recording it because a refuted alternative is what makes the surviving
  account worth something** — and because this is the pattern the 2026-09-02 placebo entry asks
  for: run the control before building further, not after.
  **The account is now bounded on three sides and has nothing left to be applied to.** It does
  not rescue log ADV (measured last session), it is inert on unit-free scores (measured
  tonight, twice), and `region` is already the finest venue label `data/universe.yaml` carries
  — 15 regions, each a single country bar the 9-ETF `GLOBAL` bucket — so #76(a)'s "demean
  against listing venue instead" is **not expressible here**. A (region x currency) partition
  is finer but leaves only 7 of 18 cells with 4+ members. The journal's own standing next-idea
  "ask what else carries a venue-set unit" therefore closes: `ILLIQ` is the only ratio in this
  repo whose numerator and denominator scale differently by venue.

- **[Measured 2026-09-04, nightly] Both of the research folder's new liquidity proposals died
  on their own pre-registered preconditions, and the more useful death is the one that took the
  folder's own threshold seriously.** *(a)* **`SUMMARY.md` #74, Corwin-Schultz high-low spread.**
  The note pre-registers the kill: if `spearman(CS_spread, trailing 21-day range volatility)`
  is at or above ~0.7, the variance cancellation failed on this universe and the object is the
  width level again. Measured over 453 train month-ends: **+0.788**. The obvious escape is that
  the failure is an FX artifact — `aux["high"]`/`aux["low"]` *are* USD-converted here, and a
  two-day range absorbs an overnight FX move the one-day terms cancel, mechanically inflating
  `gamma` on the 13 non-USD regions. It is not the escape: restricted to **USD-quoted names
  only**, where no FX enters `gamma` at all, the correlation is **+0.769**. The estimator's
  variance cancellation genuinely fails on this universe. `range-variance` closes on its own
  identified cause for the twelfth screened mechanism, and this time on the folder's top-ranked
  range object with the folder's own number. *(b)* **`SUMMARY.md` #75, FHT.** Its mandatory
  non-trading-day filter is confirmed necessary and prospectively: uncorrected, FHT
  rank-correlates **+0.421** with local holiday density and the filter changes the ranking
  materially (filtered-vs-unfiltered +0.722). Correctly filtered it passes every orthogonality
  precondition — vs 21-day range vol **+0.031**, vs log ADV **-0.234**, vs CS spread **+0.080**
  — with ample dispersion (p90/p10 6.69). It then fails on content: top-20 excess **+1.77%/yr
  (t = +1.62)**, IC **+0.0061 (t = +0.75)**. The decomposition says why, and it is the reason to
  record this rather than just the number: FHT's cross-sectional ranking follows the `Zeros`
  factor at **+0.912** and `sigma` at only **+0.170**, and `Zeros` alone is a clean null
  (+0.25%/yr, t = +0.25) over which **47.8% of name-dates are exact ties at zero**. On 140
  mega-caps a zero-return day is too rare to rank anything. **A proposal can pass every
  orthogonality screen and still be a null, because orthogonality bounds an object's breadth,
  not its sign** — the same distinction this file drew for the value-proxy holdings screen.

- **[2026-09-04, nightly] The blend is declined for the sixth consecutive session, and the new
  lead is the first leg to clear its solved break-even at *every* weight while still being
  half a Sharpe short of resolvability.** `lv_illiq_region_wide30`: `rho` 0.7146, `k` 0.787,
  own Sharpe 0.942 against break-evens of 0.823 / 0.847 / 0.874 / 0.903 at 10/20/30/40%. Blend
  deltas **+0.010 / +0.016 / +0.018 / +0.014** at **t = +0.42 / +0.34 / +0.24 / +0.14**; the
  leg would need its own Sharpe at **1.385-1.470** for a two-SE blend. At 0.93x annual turnover
  it is also the cheapest book ever recorded in this repo (0.14%/yr of drag). The gap between
  what the gate would accept and what is distinguishable from noise is unchanged at roughly a
  factor of 1.5 in required leg Sharpe. Nothing here has moved the standing recommendation.

- **[Measured 2026-09-06, nightly] `portfolio-learning` closes on its third and last aggregation
  operator, and the intersection's epitaph is not the union's — which is what makes the closure
  worth more than the previous two.** Every combiner this lab has built aggregates over
  whole-universe rank scores, and it had used exactly two operators: the **mean**, bounded between
  its components by construction (five vintage axes, the 2026-08-30 ensemble arithmetic, #67), and
  the **max**, which escapes that bound (#68/#69) and was then measured **inert to leg content**
  across #71–#79. The **intersection** is the third, and the reason it was worth a trial is that it
  *cannot fail the way the union failed*: a union adds an ordering, so a content-free partner still
  contributes names; an intersection can only **cut** the base book, so a content-free partner must
  degrade it. **The operator carries its own placebo, it was run before the file was written, and it
  passed** — at a book matched at ~14 names on train, the intersection of the champion's momentum
  score with the seated region-relative `ILLIQ` score carries **+7.55%/yr (t = +3.68)** against
  +6.47 for momentum alone and +5.76 for `ILLIQ` alone, while intersecting either leg with a hash of
  (rebalance date, ticker) that reads **no market data** collapses to −0.96%/yr (t = −0.47) and
  +0.92%/yr (t = +0.58). The union of the same two tails carries **+4.21%/yr, below both its legs** —
  the 2026-08-30 aggregation bound again. Mean cross-sectional `spearman(momentum, region-ILLIQ)`
  is **−0.0120**, as close to orthogonal as anything measured here.
  **And the book still fails, at two book sizes 2.4x apart.** #83 scored 0.804 and #84 0.789,
  against `lv_illiq_region_wide30`'s 0.942 (gaps −0.138 and −0.153, t = −0.96) and the seated max
  operator's 1.008 (−0.204 and −0.219, t = −0.90). No single gap is individually resolvable; what is
  established is that both arms land in the same place across a wide breadth span. **Eleven trials,
  three operators, three closures, and the epitaphs differ: the union fails because it does not read
  its legs; the intersection fails *though it does*.** That is the stronger closure, because it
  removes the obvious repair. **Do not propose a fourth operator over these legs.**

- **[Measured 2026-09-06, nightly] Book size is a property of the operator, not of the band — and
  every book in this repo inherits a band rule that only works for single sorts.** #83 reported
  `avg_pos` 9.1 against the 13.9 its band was profiled at. The cause is mechanical: an intersection
  of two orthogonal scores, each keeping the top `m` of a pool of `n`, holds about **`m^2/n`** names,
  so breadth is **quadratic in the band and inverse in the pool**. For a single sort, book size is
  `m` and does not depend on `n`, which is why an absolute band (top-20, top-30) has always been
  safe here. Measured on realised holdings, the core falls **14.0 → 6.3 names** from 2000 to 2025
  while the pool grows **55 → 126**, tracking `900/n` closely (train pool 104.5 / core 9.88 /
  predicted 8.61; validation 125.7 / 6.67 / 7.16). So a band profiled on the train split traded a
  third smaller on validation. **Rule: any non-linear set operator — intersection, k-of-m agreement,
  conditional double sort — must have its breadth pinned by construction (`m = sqrt(TARGET*n)`), and
  its buffer set at book level, because a per-leg 1.5x hysteresis *squares* through the operator into
  2.25x.**
  **The repair then refuted the account that motivated it, which is the more useful half.** Pinning
  breadth moved validation `avg_pos` 6.7 → 16.1 (**+109%**) and Sharpe **0.804 → 0.789**:
  `d = −0.016`, paired `SE = 0.102`, `t = −0.15`, `rho = 0.9675`. A null. The confound was real and
  worth removing and was **not** the explanation. **Corollary that bites one family over: the
  2026-09-04 concentration bracket does not transfer.** There, a 3x breadth span moved
  `liquidity-volume` monotonically (0.874 / 0.917 / 0.942); here a 2.4x span moves it −0.016 — same
  universe, same split, **one of the two legs literally the same score**. A concentration
  calibration is a property of a **construction**, not of a family or a score. `CLAUDE.md`'s scope
  rule holds at a finer grain than it is written at.

- **[Measured 2026-09-06, nightly] The champion's score is not a ranking of expected return, and
  the test that says so comes with the control that stops it being over-read.** `SUMMARY.md` #83's
  Patton–Timmermann monotonic-relation test, train split, `J = 5` fixed in advance and never
  searched, all-pairs variant, studentized stationary bootstrap resampling the **shared date index**
  (geometric blocks, mean 10 months, B = 1000):

      score                       bin means (%/yr, demeaned)         MR p    Up (p)         Down (p)
      champion 4-horizon mom      +8.02 -0.78 -2.82 -3.96 -0.45      0.698   17.16 (0.002)  2.46 (0.58)
      region-relative ILLIQ       +8.56 +1.00 -2.36 -2.78 -4.41      0.004   24.26 (0.000)  0.00 (0.99)
      same-minus-other month      +6.70 +0.97 -0.95 -3.59 -3.15      0.035   21.04 (0.000)  0.18 (0.97)
      21d reversal                +2.34 -0.18 -0.87 -2.96 +1.67      0.931    7.28 (0.14)   3.84 (0.37)
      Garman-Klass 21d vol level  +5.58 +1.78 +1.59 -1.26 -7.68      0.004   25.57 (0.000)  0.00 (0.99)

  **MR does not come close to rejecting for the incumbent (p = 0.698) while its top bin is +8.02%/yr
  at t = +3.76** — #83's outcome (b): the champion's score **picks one corner**, and Up = 17.16
  (p = 0.002) says there are increasing *segments* without an increasing *relation*, which is the
  source's own term-premia failure mode. The seated `liquidity-volume` lead is the one perfectly
  monotone object here (Down = 0.00 exactly); 21-day reversal is flat rather than powerful
  (Up p = 0.14), consistent with being the weakest lead. **The control, and it is why five scores
  were tested rather than two: the MOST monotone score in this repo — Up 25.57, Down 0.00 — is
  21-day Garman-Klass volatility, the identified survivorship artifact. Monotonicity is not evidence
  of content, and an MR rejection is never a reason to build.**

- **[Measured 2026-09-06, nightly] `SUMMARY.md` #84's exclusion book is declined on its own
  precondition, and the precondition fails on every score in the repo.** The note's identity is
  correct — for an equal-weight book holding `k` of `n`, `active return = mean(held) − mean(all)`, so
  a bottom band's shortfall counts exactly as a top band's excess, and this lab had only ever
  reported the top. Measured on train at `J = 5`, `|bottom shortfall| / |top excess|` is **0.055**
  (champion momentum), **0.511** (region-relative `ILLIQ`), **0.669** (raw `ILLIQ`), **0.483**
  (seasonal) and **0.717** (21-day reversal, where both ends carry the *same* sign and neither is
  significant). **Not one score has a bottom carrying more than its top.** The leverage term settles
  it: excluding the worst quintile levers the shortfall by only `k/(n−k)` ≈ 0.25, converting
  region-`ILLIQ`'s −4.39%/yr shortfall into **+1.12%/yr** of active return against the top band's
  **+8.58%/yr** — the widest possible book gives up ~87% of the active return by construction. Zero
  trials. **The transferable half is the identity, not the verdict:** a long-only band book is
  already a two-sided bet against the equal-weight universe, so the bottom band should be reported
  alongside the top in every future screen, and this repo's habit of quoting top-`k` excess alone
  has been hiding half of every score it has ever measured.

- **[Measured 2026-09-06, nightly] `SUMMARY.md` #78 does not close `lead-lag-spillover` on the
  branch it expected, and the decomposition that resolves it is the transferable part.** The AR(1)
  identity `corr(R_i,t, R_j,t−1) = corr(R_i,t, R_j,t) × rho_i(1)` was computed against the actual
  weekly cross-serial matrix for all five week-ending weekdays. `actual` is systematically **larger**
  than `implied` (mean |act| 0.062 vs |imp| 0.039 on sectors) and the signed residual is stable
  across weekdays (rank correlation +0.72 sector, +0.80 region; pooled t = +2.96 and +6.42) — the
  note's "residual survives" branch. **But a residual uniformly positive over every *ordered* pair
  names no pairs: that is a common lagged factor, and it is symmetric in (i,j). Genuine lead-lag is
  ANTISYMMETRIC.** Splitting each pair's residual into a common level, a symmetric part and an
  antisymmetric part:

      partition                 groups  common    symmetric (stab)   ANTISYM (stab)   strongest antisym pairs
      sector, US-listed only       9    +0.008    0.0263 (0.906)     0.0297 (0.680)   financials/tech/comm -> BONDS
      region, all members          6    +0.031    0.0232 (0.728)     0.0399 (0.833)   US/GLOBAL/DE/UK -> JP; GLOBAL -> HK

  The region partition's antisymmetric content is **every region leading Japan**, plus GLOBAL leading
  Hong Kong — exactly the pairs a **session offset** produces, since JP and HK close first. That is
  `SUMMARY.md` #80's spot-versus-futures diagnostic arriving on the object #78 leaves standing, and
  it finally puts a number on the time-zone artifact this repo has warned about qualitatively: the
  region residual runs **4x** the US-only sector benchmark. **The account was then tested rather than
  assumed** — rebuilding the *same sector partition* from **US-listed members only**, where no offset
  can enter, leaves the residual essentially unchanged (+0.0080, t = +2.99, stability +0.824, against
  +0.0059 and +2.96 mixed), so the sector residual is **not** a session artifact; its antisymmetric
  content is equities leading **bonds** at weekly frequency — running opposite to the sub-mechanism
  `program.md` names, and sitting at exactly the horizon the cost model forbids. Rider (a) honoured:
  adding the follower's own lag barely moves the leader's coefficient (mean |t| 1.58 → 1.62 sectors,
  2.00 → 2.02 regions). **Net: the family neither closes on a null nor opens — its residual is
  measurement in one partition and a forbidden-horizon cross-asset effect in the other. General rule:
  before reading any cross-serial or lead-lag statistic as a leader, remove the common level and the
  symmetric part; only the antisymmetric residual can name a direction, and on this universe the
  antisymmetric part of a *regional* statistic is the trading calendar.**

- **[2026-09-06, nightly] The 2026-09-03 exemption to the over-prediction rule is withdrawn.** That
  session suspended the standing "a cross-sectional screen over-predicts the book it motivates by
  roughly an order of magnitude" rule for operators that change *which names are in the tail* rather
  than the ranking inside it, on one reading (region-demeaning, where the screen under-predicted).
  The intersection is exactly such an operator — it changes tail membership wholesale — and its
  screen said +7.55%/yr against its legs' +6.47 and +5.76 at matched book size, while the book came
  in **below both legs on validation, twice**. **The exemption was one observation, not a class.
  Restore the over-prediction rule as the default and record region-demeaning as its single known
  exception.** Second instance this file has had to narrow a scope claim made from one reading; the
  first was "breadth from a decorrelated vintage is free", restated as a half-price discount.

- **[2026-09-06, nightly] The train-Sharpe-as-prediction record is held at n = 26, deliberately.**
  Both of tonight's trials need 45 scoreable names across two legs while the momentum leg needs
  252+21 days of history, so only **225 of 666** train month-ends are scoreable and the first is in
  the mid-1990s. Their train Sharpes (0.67, 0.61) sit on a window excluding almost everything the
  champion is charged for. Both would have read "under" (0.67 → 0.804, 0.61 → 0.789) and neither is
  recorded — the 2026-09-04 sample rule applied prospectively for the first time, rather than
  discovered after the fact.

- **[Measured 2026-09-07, nightly] An arbitrary sampling phase is a free parameter, and
  shuffling it is a free pre-trial screen with its own placebo calibration. It killed a
  proposal that three other free screens had passed.** `research/SUMMARY.md` #85's
  within-name volume state — the first `liquidity-volume` object here that is not a
  cross-sectional level — was measured on the source's own design (50-day non-overlapping
  interval, one-day formation, 20-day hold, top-20 excess over the scoreable pool, train).
  It read **+3.98%/yr (t = +2.13)** against controls of +6.83 (region-relative `ILLIQ`),
  +5.16 (12-1 momentum) and **-1.29 (placebo hash)** in the same harness, so the harness had
  power. Then the only thing varied was the **grid phase** — 51 phases at the same
  51-trading-day spacing, same score, same breadth, same statistic, same horizon:

      score                              phase mean   SD     min      max    t>2      monthly grid
      region-relative ILLIQ (lead)          +6.70    1.82   +3.33   +11.21   42/51   +6.00 (t=+4.13)
      Garman-Klass 21d vol (artifact)       +5.02    1.16   +2.13    +7.78   33/51   +6.12 (t=+3.84)
      12-1 momentum (champion leg)          +4.34    2.35   +0.23    +8.49   10/51   +3.78 (t=+1.56)
      within-name volume state (#85)        +1.54    2.27   -3.12   +11.10    5/51   -1.24 (t=-0.89)
      placebo hash(date, ticker)            +0.53    1.94   -4.36    +5.72    3/51   +0.63 (t=+0.50)

  Phase 0 — the source's own design, and the phase taken first — read **+5.59%/yr (t = +2.70)**,
  a **top-6% draw** (3/51 at or above) from a distribution centred at +1.54.
  **Three riders, and the second is load-bearing.** *(i)* The placebo calibrates the screen: an
  object reading **no market data** still reaches `t` > 2 on **3 of 51** phases, so the volume
  state's 5 of 51 is inside the placebo's own range. *(ii)* **Phase stability is not evidence
  of content** — the second most phase-stable score here is 21-day Garman-Klass volatility,
  the identified survivorship artifact, at the *lowest* phase SD of any score tested. Same
  rider the monotonic-relation test needed on 2026-09-06, on an independent statistic: **use
  the screen to kill or to corroborate a level, never to establish content.** *(iii)* Momentum
  has the widest phase dispersion of the live scores but is **positive on all 51 phases**
  (min +0.23) — this does *not* license "momentum pays only on some dates". **General form,
  and it is a new class rather than a new instance: the repo's oldest habit has always asked
  what a component's code reads or whether a statistic is invariant; this asks whether an
  arbitrary choice in the *design* — a grid, a phase, an anchor date — was a free parameter
  the source silently fixed. Shuffle it before believing the reading.** The one positive thing
  it establishes is about the incumbent's rival: the seated `liquidity-volume` lead is
  phase-stable at 42/51 and **never negative on any phase**.

- **[Measured 2026-09-07, nightly] `research/SUMMARY.md` #85's shock branch is declined on
  five independent grounds, one of which is that it is *not* the artifact this repo would
  have blamed.** *(a)* The note's literal recipe is a null (+0.28%/yr, t = +0.17) and is
  degenerate: a percentile rank over 50 values ties heavily at 1.0, so the top-20 of ~96 names
  is partly broken alphabetically. *(b)* The continuous repair is **not the formation return
  in costume** — mean `spearman(state, |formation return|) = +0.043`, and residualising the
  state's rank on it leaves **+4.11%/yr (t = +2.38)**, unchanged. Recorded because it rules
  out the account close-location value and 52-week-high both fell to. *(c)* It **fails the
  source's own strongest identifying filter**: trimming extreme formation-period returns is
  meant to make the effect stronger and makes it weaker, +3.98 -> +2.00 (t = +1.28).
  *(d)* It does not survive this repo's **monthly grid** — -0.39 / -0.03 / +0.38 / +2.15 %/yr
  at 1/3/5/10-day formation windows, all `|t|` <= 1.48. *(e)* Churn is **~16x annual L1 at
  every specification** (~2.4%/yr of drag) against a largest-measured effect of +2.15%/yr.
  **And the obvious explanation for (d) was refuted rather than assumed**: a month-end is a
  high-volume day for every name, but the elevation is a **common level** (+7.0% against the
  name's own 50-day median, versus +4.0% on other days) with a cross-sectional **SD ratio of
  1.002** — no dispersion compression — and excluding the month-end day from the formation
  window moves nothing. The gradient is in *window length*, and a 10-day mean against a
  50-day median is the relative-volume level already closed in 2026-08-30. `liquidity-volume`'s
  live content remains `ILLIQ`'s price-impact numerator and nothing else.

- **[Measured 2026-09-07, nightly] `SUMMARY.md` #79's `DELAY` closes with its precondition
  PASSING and the pass turning out to be the statistic's own small-sample bias — the second
  imported statistic here that is not estimable at this sample length.** The note's kill line
  is the source's: a top-minus-bottom quintile spread near 0.03 (largest stocks) closes the
  per-name branch, near 0.26 (smallest) opens it. Measured US-only as required (73 names, 37
  annual fits, ~49 names each, weekly returns on the contemporaneous equal-weight index plus
  four weekly lags): spread **0.2494**, mean level 0.1935, p90/p10 20.3 — the *smallest*-stock
  figure on a universe of mega-caps. `D1 = 1 - R2_r/R2_u` is a ratio of two `R2`s from ~49
  observations with four extra regressors, so it was simulated under its own null, each name's
  contemporaneous fit preserved and **no lag structure at all**:

      statistic                        observed    null      
      mean D1 level                     0.1931    0.1919
      top-minus-bottom quintile spread  0.2494    0.2664   -> observed = 0.94x the null
      year-over-year rank persistence   +0.371    +0.373

  The null reproduces level, dispersion **and persistence** — the last to three decimals, and
  persistence was the one statistic that still looked like content. `spearman(D1, own
  contemporaneous market R2) = -0.769`: on this sample `D1` is an inverse market-`R2` ranking,
  i.e. an idiosyncratic-volatility ranking, i.e. this universe's identified survivorship
  artifact wearing a delay label. **Eighth instance of "check the statistic is invariant to the
  thing it is not supposed to measure", and the second after `eta(q)` where the answer is that
  the statistic cannot be estimated on the sample at all.** With 2026-09-06's decomposition of
  the group branch, **`lead-lag-spillover` has no live branch left.**

- **[Measured 2026-09-07, nightly] HRP is declined, and the free measurement the note proposed
  refutes the note's own prediction while making its verdict stronger — which is the useful
  direction.** `SUMMARY.md` #86 predicted HRP weights over the champion's ~45%-of-universe book
  "should sit within a few percent of equal weight, which answers it for free". Holdings-only
  on the seated champion's train weight matrix (75 sampled dates, 252-day covariance,
  single-linkage on `d = sqrt((1-corr)/2)`, recursive bisection by inverse cluster variance):

      distance built on   names/date   mean |HRP-equal|/equal   25% cap binds   refit turnover
      daily returns          53.3             0.787             21 of 75 dates   ~10.4x annual L1
      weekly returns         44.2             0.743             15 of 75 dates    ~9.4x annual L1

  Three-quarters of the equal weight, not a few percent — recursive bisection down an
  unbalanced dendrogram hands a small cluster half the capital at each split. So the decline is
  stronger than argued: the engine's own 25% cap would clip HRP on **28% of dates**, and a
  rolling refit adds ~9-10x of annual L1 **on top of** the champion's 3.11x — ~1.4-1.6%/yr of
  drag for a weighting scheme with no signal in it, on a book already priced as having no drag
  left to save. **The note's salvageable half is confirmed and sized**: same-region minus
  different-region mean pairwise correlation is **+0.144 daily against +0.030 weekly**, a 4.8x
  ratio independently reproducing the 4x session-offset artifact 2026-09-06 measured on
  regional cross-serial residuals. **Build any clustering here on weekly returns**; a daily
  dendrogram across 15 time zones clusters by trading session.

- **[2026-09-07, nightly] `range-variance` now has TWO passing robustness tests on its
  artifact, which is worse news than fourteen nulls.** 2026-09-06 recorded that 21-day
  Garman-Klass volatility is the most monotone score in the repo (MR `p` = 0.004, Up 25.57,
  Down 0.00 exactly). Tonight's phase screen agrees independently: it is the **second most
  phase-stable** score on the board (33/51 phases at `t` > 2, never negative, and the *lowest*
  phase SD of any score tested, 1.16). Two unrelated robustness statistics both flatter the one
  object every one of the family's fourteen mechanism screens identifies as the survivorship
  artifact. **A trial there would build on the most persuasive wrong answer available.** This
  strengthens rather than changes the standing recommendation: the family is unreachable on
  this universe rather than unexplored, `program.md`'s cold-family allocation rule cannot be
  honestly satisfied here, and amending the rule or retiring the family are both edits to a
  frozen file. Seventh consecutive session unsatisfied.

- **[Measured 2026-09-08, nightly] The champion's six-tranche overlap is a breadth-generating
  device and, on validation, essentially nothing else — 89% of the gap the lab has read as its
  cost is the plain price of holding more names.** Twenty trials have read the −0.094 between the
  seat (K=6, 1.120, 62.7 names) and the narrow K=1 books (1.229 at 30.3, 1.201 at 35.1) as the
  overlap axis, i.e. as the price of holding six-month-old formations. Both K=1 books hold the
  champion's **narrow** 15/25 band, so switching the overlap off moved selection and breadth
  together. Two controls at K=1 and wider bands complete the axis:

      K=1 book                          names   validation      fit residual
      mom_hzn_avg4_nobuffer              30.3      1.229            +0.007
      mom_hzn_avg4_k1_cohort_trim        35.1      1.201            -0.007
      #85 pt_depth_vs_vintage_breadth    49.2      1.166            -0.003
      #86 pt_depth_breadth_pinned        62.5      1.135            +0.003
      champion, K=6                      62.7      1.120

      fit  sharpe = 1.306 - 0.00278*names    R2 = 0.975    -0.0278 per 10 names

  At **matched** breadth (62.5 against 62.69) the gap to the seat is **+0.015, `rho` 0.9500,
  paired `SE` 0.127, t = +0.12** — indistinguishable. Decomposed: **breadth term −0.097 (89%),
  vintage term −0.012 (11%, inside the floor and not distinguishable from zero)**. The narrow K=1
  books beat the champion because they are **narrow**, not because they are **fresh**. This
  refutes the journal's twice-flagged "the incumbent's breadth is justified by timing" reading:
  timing and depth buy the same names at the same price.
  **GUARD-RAIL, and it is the half that matters. This is a VALIDATION-SPLIT statement only.** The
  human's rollback to K=6 was made on **holdout** — K=6 holds 1.292 there while the four K=1-ward
  successors collapsed 1.377 → 0.691. Nothing here licenses a K=1 challenger. It says the
  overlap's validation cost was mis-attributed for twenty trials; it says nothing about whether
  the overlap belongs on the seat, and a session that reads it as an opening has read it wrong.

- **[Measured 2026-09-08, nightly] Profile a score's DEPTH before choosing a band — it is free, it
  is one pass, and it supplies the mechanism 2026-09-06 recorded without one.** That session found
  a concentration calibration is "a property of a construction, not of a family or a score"
  (widening monotonically good in `liquidity-volume`, every HHI-lowering vintage axis losing in
  `price-trend`) and could not say why. The why is each score's marginal excess by rank slice —
  train, forward 21 days, over the scoreable pool of ~96:

      score                          1-15         16-30         31-45         46-62
      champion momentum         +5.55(+1.94)  -0.34(-0.18)  -0.32(-0.25)  -0.75(-0.55)
      region-relative ILLIQ     +7.80(+4.31)  +2.96(+1.76)  +1.75(+1.20)  -0.99(-0.70)
      same-minus-other month    +4.54(+2.09)  -0.78(-0.48)  -0.87(-0.56)  -1.74(-1.40)
      21d reversal              +2.22(+0.84)  +1.75(+0.95)  -2.75(-1.82)  -1.35(-0.99)
      [ctl] GK 21d vol          -5.63(-2.15)  -3.10(-1.71)  -3.70(-2.09)  +0.27(+0.19)
      [ctl] placebo hash        +0.98(+0.64)  -1.17(-0.81)  +2.09(+1.45)  -1.90(-1.43)

  **Momentum is dead past ~15 names; `ILLIQ` carries to ~45.** So the `liquidity-volume` lead's
  hold-45/enter-30 band sits exactly where its score's content stops, and the champion cannot buy
  breadth from depth at all and takes it from tranches. Both incumbents are already matched to
  their own score's profile — found by two separate empirical brackets over ~20 trials, readable
  free in one pass. **General rule: breadth beyond where a score's marginal slices go flat is
  dilution; the only way past that ceiling is vintage structure, and the entry above prices that
  at −0.028 of Sharpe per 10 names, the same price depth pays.** Carry the placebo: it shows no
  structure, which is what licenses reading the others as shapes rather than noise.

- **[Measured 2026-09-08, nightly] A rank-slice screen prices an EQUAL-WEIGHT book, and this
  repo's main line is magnitude-weighted — so the standing over-prediction rule inverts, for a
  mechanical reason.** #85 pre-registered 0.95 and delivered 1.166, a +0.216 miss. Its screen said
  names 16-62 carry −0.34/−0.32/−0.75 %/yr and it read that as pricing ~47 of 62 names. Capital
  share by rank slice, holdings-only on validation month-ends:

      book                            1-15    16-30   31-45   46-62    63+
      champion  K=6 core15/band25    72.5%    17.8%    6.9%    2.6%   0.2%
      #85 depth K=1 core22/band37    70.1%    21.2%    7.9%    0.8%   0.0%

  **~71% of capital is in the top 15 in both**; the "dead" slices carry ~29-30%, not 76%, so the
  screen over-weighted them ~2.5x. **Scope the standing rule accordingly: "a cross-sectional
  screen over-predicts the book it motivates by roughly an order of magnitude" holds when the
  screen's weighting matches the book's. An equal-weight slice screen applied to a
  magnitude-weighted book is biased the OTHER way.** Second recorded exception after
  region-demeaning, and the first with a mechanism rather than a single reading.

- **[Measured 2026-09-08, nightly] `research/SUMMARY.md` #90's attenuation worry is refuted with a
  calibrated instrument, and the eight-session blend decline does not rest on a biased number.**
  `rho` at `q` = 1/5/10/21 on stored validation series (q=1 reproduces every leaderboard figure
  exactly) is **flat** for all seven leads: the seated `lv_illiq_region_wide30` moves +0.7146 →
  +0.7242, `d` = +0.0096. **Power calibration on train, synthetic equal-weight regional baskets:**
  a known session offset moves `rho` by **+0.24 to +0.27** (US vs ASIA +0.367 → +0.639), a
  no-offset control by **+0.012 to +0.029**. Every real pair sits in the no-offset range.
  **The note's premise is correct and its conclusion still fails, which is the useful direction**:
  the books *are* regionally different (champion 79.6% US, LV lead 66.6%, L1 0.423), but a
  dose-response curve prices that gap — attenuation is **quadratic in the capital-weighted
  regional gap**, and 13.0pp predicts `d` = +0.0031 against +0.0096 observed. Moving a
  required-gain table whose scale is ~0.44 of Sharpe would need a 50-80pp gap, i.e. a book
  essentially non-US against an essentially-US seat. Both books are drawn from the same
  predominantly-US universe, so whatever staleness each carries they carry equally and it cancels
  pairwise. **General form: a nonsynchronous-trading correction between two books over one
  universe is second-order in their composition difference — check the difference before assuming
  the correction.**

- **[Measured 2026-09-08, nightly] Breiman's Theorem 1 (`SUMMARY.md` #88) cannot be estimated on
  this pool — third imported statistic to fail that way, and the placebo is what says so.** The
  screen is necessary and sufficient, so a pass would have closed `portfolio-learning` a fifth
  time with a proof. Run on train with target and horizon fixed in advance, its `k` — the "best
  single predictor" — comes back as the **survivorship artifact** (GK 21d vol, |IC| 0.0645, the
  largest of any score here), and the condition **fails for a placebo hash reading no market
  data** by a margin of 1e-6. Under a within-date permutation null with no predictability at all,
  the condition fails for at least one rival in **200/200** screens naming **4.86 of 6** on
  average, against **4 of 6** observed — the reading is *below* its own null — and the null picks
  each of six scores as `k` 26-39 times out of 200, so the identification of `k` is itself noise.
  **The mechanism, derived not guessed:** specialised to single-signal linear predictors the
  condition is exactly `IC_i * (IC_k * c_ik − IC_i) >= 0` with `c_ik` the correlation of the
  **signals** (verified against the residual form 6/6; with both ICs positive it reduces to
  `c_ik >= IC_i/IC_k`). It carries a factor `IC_i`, so the margin vanishes **quadratically** as an
  IC goes to zero — at this repo's magnitudes (all `|IC| <= 0.065`) every margin is O(1e-6…1e-3).
  **`portfolio-learning` keeps the four closures it earned empirically and does not get a fifth.**
  Ninth instance of "check the statistic is invariant to what it is not supposed to measure";
  second after `eta(q)`/`DELAY` where an imported statistic is simply not estimable here.

- **[2026-09-08, nightly] `range-variance` now has THREE independent statistics flattering its
  artifact, and the eighth consecutive session declines it.** To 2026-09-06's monotonic-relation
  pass (most monotone score in the repo) and 2026-09-07's phase-stability pass (second most
  phase-stable, lowest phase SD), tonight adds — incidentally, from the Theorem 1 pool — that
  **21-day Garman-Klass volatility has the largest |IC| of any score in this repo, 0.0645, against
  the seated `liquidity-volume` lead's 0.0416 and the champion's 0.0198**, with the sign saying
  high volatility predicts high forward return. Fourteen mechanism screens identify it as the
  survivorship artifact and three unrelated robustness statistics rank it first. **A trial there
  would put a knowingly-artifactual book at the top of the non-`price-trend` leaderboard, where a
  later session would be entitled to build on it — which is worse than leaving the count
  unsatisfied.** The recommendation is unchanged and now carries three passes: the family is
  unreachable on this universe rather than unexplored, and `program.md`'s cold-family rule should
  be amended or the family retired. Both are edits to a frozen file and need a human.

- **[2026-09-08, nightly] Pin a breadth control on the split it will be READ on, and check both
  sides of the comparison.** #85 matched breadth on train to 0.6% (41.59 against 41.36) and missed
  on validation by 21% (49.22 against 62.71), so its designed comparison did not happen and cost a
  trial to discover. The error was not the rule but its application: the file argued "a single
  sort's book size is `m` and does not depend on pool size", which is true of the *candidate* and
  false of the *incumbent* — the champion is a union of four horizon legs across six tranches, and
  the union of a set operator grows with the pool (55 → 126 names). 2026-09-06's rule ("any
  non-linear set operator must have its breadth pinned by construction") was applied to one side
  only. **Restated so it cannot be half-applied: before matching breadth, ask of BOTH books
  whether they are single sorts or set operators, and pin on the split the comparison will be read
  on.** #86 re-pinned on validation and hit 62.5 against 62.69.

- **[Measured 2026-09-09, nightly] The depth-profile mechanism passes its first PROSPECTIVE
  test, and the concentration axis now points in opposite directions in two families for a
  stated reason rather than as a puzzle.** 2026-09-06 recorded that a concentration calibration
  is "a property of a construction, not of a family or a score" without a mechanism; 2026-09-08
  supplied one — each score's marginal excess by rank slice, with the rule **breadth beyond
  where a score's marginal slices go flat is dilution** — fitted on the two brackets that
  already existed. Asked to forecast a third, in `seasonality-calendar`, whose seated lead
  never *chose* its band (`CORE_N`=20/`BAND_N`=30 was inherited verbatim from the union book's
  machinery), the profile on that book's own pool read **+11.48 (1-10) / +1.70 (11-15) / -0.08
  (16-20) / -3.77 at t = -2.05 (21-30)** %/yr — content over by rank 15, the inherited band
  reaching into a significantly negative slice. Two arms moving that single node in opposite
  directions, everything else bit-identical:

      val names   validation Sharpe        per-10-name slope, three families
        10.41         0.846  #87 narrow    seasonality-calendar   **-0.0624**  (R2 0.999)
        21.16         0.782  seated        price-trend              -0.0278
        32.96         0.705  #88 wide      liquidity-volume         **+0.0277**

  Both pre-registrations landed inside their stated ranges (0.89 → 0.846; 0.72 → 0.705) — the
  second two-sided pre-registration hit in this repo. **The sign flips across families and was
  called in advance from the marginal slices alone.** It is not "narrower is better": `ILLIQ`
  still pays at **48%** of its ~77-name pool while the seasonal score dilutes at **16%** of its
  ~134-name one. Three riders. *(a)* **Read the shape, never the levels** — pairwise `rho`
  0.936-0.987, closed-form paired SE 0.065-0.144, |t| 0.53-1.20, not one gap resolvable; no
  fourth point was taken and none should be. *(b)* Costs work **against** the hypothesis on
  both arms (narrowing paid +1.73x of turnover, widening saved 1.94x), so the ordering cannot
  be the broker — the failure mode that swamped four consecutive non-`price-trend` trials.
  *(c)* Validation maxDD is **flat across the whole 3.17x span** (-33.2% / -34.2% / -32.6%):
  breadth bought no drawdown protection at all, which the concentration account does not
  predict and which the risk-contribution statistic could not have caught, being blind to
  anything that is not cross-sectional and contemporaneous while this is a *membership* change.

- **[Measured 2026-09-09, nightly] A depth profile needs its placebo printed beside it, because
  at these sample sizes an object reading no market data produces significant slices — and that
  is what killed a band trial for free.** The mechanism above makes an opposite-signed
  prediction worth a trial if it were sharp: 21-day reversal was recorded as carrying content to
  ~30 names while `pt_raw_reversal_control` holds 21.8, i.e. under-broad. Profiled on its own
  pool first: **not one reversal slice reaches |t| = 2 (max +2.02%/yr at t = +1.45) and the
  placebo hash reaches it twice (-3.05 at t = -2.32, +2.82 at t = +2.01)** — the control is more
  structured than the signal, and cumulative top-`k` excess decays to zero by `k` = 40. There is
  no profile to match a band to, so the effect is ~zero against a ~0.10 floor and the trial was
  not spent. **Operational rule: a single significant slice is not a profile. Only an ordered
  shape across slices, with a flat placebo beside it, licenses reading one** — tonight's
  seasonal profile qualifies (placebo max |t| 1.77, sign-inconsistent), reversal does not. Same
  shape as the 2026-09-02 placebo-partner lesson and the 2026-09-07 phase screen: the placebo is
  the calibration, not decoration.

- **[Measured 2026-09-09, nightly] `research/SUMMARY.md` #91's Henriksson-Merton four-count test
  earns standing use as a KILL SWITCH and its pass is worthless here — for a measured reason
  different from and stronger than the one the note gives.** Run retrospectively against
  overlays this lab already adjudicated with real trials (train, non-overlapping monthly holding
  periods, bet = equal-weight universe return; `p1 + p2 = 1` is worth exactly zero; exact
  hypergeometric conditioning on the number of "off" calls):

      overlay                                n_off     p1     p2   p1+p2   p(exact)   value/yr
      champion cohort vol trim  (SEATED)         8   0.021  0.993   1.014     0.112      +0.27%
      200d trend switch         (REFUTED)      127   0.243  0.835   1.077     0.011      +3.63%
      drawdown hysteresis brake (REFUTED)       61   0.089  0.906   0.995     0.634      -0.09%
      [ctl] stopped clock, 5% off-rate          16   0.021  0.974   0.995     0.732      -0.09%

  **One hit, one miss, one unreadable.** The hit earns the screen its place: the drawdown brake,
  which cost a trial and made 2022 worse, is a null the test would have called free. The miss is
  in the dangerous direction — a **green light at p = 0.011** on a refuted mechanism. **The
  turnover rescue #91 itself offers is wrong and was checked, not assumed**: the switch toggles
  1.46x/yr for -0.44%/yr, not the -3.565%/yr a monthly boundary-crossing overlay costs here.
  What explains it is that **the four-count answer is a property of the BET, and the bet a
  session can compute for free is not the bet that decides the trial.** Same overlay, same 70
  validation months, champion series read from `experiments/trial_returns/` with no re-run:
  equal-weight proxy `p1 + p2` = **0.953**, the champion's own book **0.905** — the train green
  light does not survive out of sample and the free proxy reads *higher* than the book the
  overlay would sit on. (Both validation readings are nulls at n = 70; what is established is
  that the free reading did not transfer, not a size for the bet-dependence.) **And the test
  cannot price the one overlay the lab kept**: the cohort trim fires 8 of 659 month-ends, but it
  is a *daily* overlay (155 of 14,009 train days), and at its own cadence the holding periods
  overlap — exactly the independence the hypergeometric conditions on. The 2026-08 cadence
  lesson arriving on an imported statistic. **Standing rule, narrower than the note's: run it on
  any proposed hold/sit-out overlay, act on a failure, never on a pass.**

- **[2026-09-10, nightly] THE HOUSE CONSTRUCTION, written down for the first time
  (`research/SUMMARY.md` #93).** The one remedy the non-standard-error literature actually
  supports is fixing a small number of construction choices and holding them uniformly, and
  the measured finding there is that *fixing* a convention matters far more than which one is
  fixed (~70% of the dispersion in the one setting where it was measured). This repo has had
  such a convention implicitly, via `strategies/lib/` reuse, and it has existed nowhere in
  writing — which is how the seated seasonal lead ran for eight sessions on a band inherited
  verbatim from a *different book's* machinery (2026-09-09), and how the seated
  `liquidity-volume` lead ran for six sessions holding 42% ETFs with nobody having noticed
  (tonight). **The defaults, as the repo actually runs them:**

      node                    house default
      rebalance grid          last TRADING day of each month, `walkforward.rebalance_dates`,
                              warmup 6; never a calendar month-end (`MonthBegin`, not `MonthEnd`)
      pool                    every instrument scoreable on the date; where several legs are
                              combined, the `common` intersection of their eligibilities
      instrument class        ALL 140 instruments holdable, ETFs included  <- undocumented
                              until tonight; it is a node, not a background fact
      membership band         hold-`BAND_N` / enter-`CORE_N` hysteresis at a 1.5x ratio
      within-book weighting   magnitude (z-score) in `price-trend`; EQUAL WEIGHT everywhere else
      min-history             implicit, via each score's own lookback and the `common` intersection
      group demeaning         OFF by default; ON only in `liquidity-volume`, region only
      execution               engine-owned: 1-day lag, 15 bps/side, 25% cap, leverage <= 1.0,
                              forward-fill between emitted rows (a daily-rebalanced
                              constant-weight book, NOT buy-and-hold)

  **The rule that goes with the table: a candidate varying one of these is varying a
  CONSTRUCTION, not testing a SIGNAL, and must say so in its hypothesis line.** Two riders.
  *(a)* Do not import published conventions — their consequential nodes are microcap and
  exchange filters on several-thousand-name US cross-sections, which partly collapse on ~140
  global large caps, while `CORE_N` has *more* room here than a quintile breakpoint does there.
  *(b)* `BAND_N`/`CORE_N` is deliberately **not** given a single value: it is the one node this
  repo has measured as construction-specific (2026-09-06), and 2026-09-08's depth profile says
  why — the right band is where that score's marginal rank slices go flat, which is rank ~15 for
  momentum and the seasonal score and ~45 for `ILLIQ`. **Profile the score, then set the band;
  never inherit it.**

- **[Measured 2026-09-10, nightly] The seated `liquidity-volume` lead holds 42% ETFs and its
  score has no defined meaning for them — and removing them is a null, which is a different
  finding from the one the mechanism predicted.** `ILLIQ` is `mean(|return| / dollar_volume)`,
  Amihud's price-impact ratio, and its reading is that a security whose price moves a lot per
  dollar traded has a thin order book. For an ETF that fails at the definition: creation and
  redemption arbitrage ties the price to the basket, so the **numerator is inherited from
  securities the ETF does not trade** while the denominator is its own secondary-market
  activity. The two halves refer to different objects. Measured: over 260 train month-ends the
  seated book's top-20 holds **8.3 ETFs**, its most-held name is **`EWU`, the UK country ETF, in
  the book on 87% of month-ends** (ahead of BLK 84%, SPGI 73%), and the region demean is what
  makes them selectable, since it compares an ETF against regional peers and the `GLOBAL` bucket
  is nine ETFs and nothing else. Excluding them from the holdable set (#89, one node, everything
  else bit-identical) was worth **+5.11pp/yr** of top-20 train excess, **+2.14pp** at the book's
  own breadth — and delivered **train annual return 5.83% against 5.96% and validation 16.18%
  against 16.43%**, i.e. **the sign flipped, on both splits**, `d` = -0.021 at `rho` **0.9908**,
  SE 0.0545, **t = -0.39**. Four things follow.
  *(a)* **The over-prediction rule holds for a POOL change**, vindicating 2026-09-06's
  restoration of it as the default; region-demeaning (2026-09-03) remains its single known
  exception, now at two failed attempts to widen it.
  *(b)* **The mechanism of the miss: an excess screen prices a NUMERATOR and is blind to a
  DENOMINATOR, and this candidate moved the denominator by construction.** The book's
  trailing-volatility percentile goes 0.496 -> 0.619; on validation the -0.021 splits about
  evenly into -0.014 of return and -0.011 of variance. **Print the book's volatility percentile
  next to any tail-excess screen** — the screen cannot see half of what a Sharpe comparison will.
  *(c)* **"The score does not describe those names" and "those names cost the book" are
  different claims, and only the first is established.** The mechanism argument is untouched and
  the second claim was the one worth a trial; it is refuted.
  *(d)* **Dropping 42% of a book's NAMES moved its return series almost not at all** (`rho`
  0.9908 against a pre-registered 0.85-0.90). That is 2026-08-29's "mechanism diversity does not
  become return diversity on a long-only book over one universe" arriving *inside* a single
  construction rather than between families. **Do not infer a book's return-space distance from
  its holdings-space distance** — and note the pre-registered conclusion ("no outcome here is
  resolvable") survived its own wrong input only by luck of arithmetic.
  The confound controls all passed beforehand and are worth keeping: breadth matched (36.9 vs
  36.1, unpinned), churn *fell* (0.93x -> 0.66x, ~0.08%/yr, so the broker cannot explain either
  direction), and a vol-neutral construction retained two thirds of the screened gain
  (+2.06pp, t = +5.45). **Every control passed and the trial still returned a null; passing
  controls bound the explanations for an effect, they do not establish that it exists.**

- **[Measured 2026-09-10, nightly] `research/SUMMARY.md` #95 closes with the operator vindicated
  and the source's own prediction refuted: on this universe the between-region half of a score
  is never priced, and for `ILLIQ` it carries the WRONG SIGN.** Hou-Karolyi-Kho split a
  characteristic into its group mean `m(X)` and deviation `dm(X)` and find **both** halves
  priced, the `m` half larger for every characteristic but one. Split here on train (fwd 21d,
  `MIN_REGION` 4, ~4.6 qualifying regions of 15, ETFs in the mean per the committed
  pre-registration), reported as the top-20 excess a book is actually scored on:

      score                     raw                  m(X)                 dm(X)
      ILLIQ 63d            +2.94%/yr(t=+2.04)   +0.37%/yr(t=+0.21)   +5.18%/yr(t=+3.90)
      seasonal same-other  +5.72%/yr(t=+3.86)   +2.09%/yr(t=+1.26)   +5.03%/yr(t=+3.66)
      21d reversal         +2.04%/yr(t=+1.00)   -0.23%/yr(t=-0.13)   +2.94%/yr(t=+1.49)
      12-1 momentum        +3.78%/yr(t=+1.74)   +0.44%/yr(t=+0.27)   +4.92%/yr(t=+2.31)
      [ctl] GK 21d vol     +5.95%/yr(t=+4.30)   +5.57%/yr(t=+3.93)   +6.35%/yr(t=+4.42)
      [ctl] placebo hash   -0.35%/yr(t=-0.29)   -0.08%/yr(t=-0.05)   +0.05%/yr(t=+0.04)

  **Not one live score has a priced `m` half; the only strongly priced one in the table belongs
  to the survivorship artifact.** On IC the `ILLIQ` split is sharper still — `m` **-0.0201
  (t = -1.48)**, `dm` **+0.0301 (t = +3.77)** — and with ETFs out of the pool it reaches `m`
  **-0.0365 (t = -2.35)** against `dm` **+0.0638 (t = +6.50)**, the largest live-score IC in this
  repo. **So `lv_illiq_region_relative` did not merely discard a neutral component: it deleted a
  negatively-signed one, which is why it beat raw `ILLIQ`, and the account is now measured rather
  than argued.** The pre-registered breadth discount is the reason the source does not replicate
  (49 countries there, 4.6 qualifying groups here), and it was written down before measuring so
  that the null is informative rather than excused.
  **The planning consequence closes the item.** The `m`-half's sign is what says whether a demean
  helps, and it is a null for momentum (t = -0.38) and reversal (t = -0.20) and mildly *positive*
  for the seasonal score (t = +1.26) — which is why 2026-09-03 measured region-demeaning as
  *hurting* the two unit-free legs. **The operator is indicated exactly where the lab applies it
  and contra-indicated everywhere else, so there is no second score here to apply it to.** This
  also sharpens 2026-09-03's rule — *ask whether the thing being removed is a unit or a return* —
  into something measurable: **compute the `m` half's sign first; it costs nothing.**

- **[Measured 2026-09-10, nightly] `SUMMARY.md` #96's free-beta regional residual passes its
  "do they differ" precondition by a mile and fails on content — the informative direction, and
  the parameter-count triage rule would have called it before the screen was written.**
  Bekaert-Hodrick-Zhang show a group demean is a factor model with **unit loadings** and that it
  loses to freely varying betas. Screened on train with the window pre-committed at 252 days:
  the two scores rank-correlate **0.1887** (min -0.17, max 0.65) and share only **0.395** of a
  top-20 book, so the pre-committed kill line (`spearman >= 0.98` -> no trial) is nowhere near
  binding — these are genuinely different objects. They are also not equally good: IC **+0.0351
  (t = +4.55)** for the demean against **+0.0088 (t = +0.90)** for the residual, top-20 excess
  +5.51 against +3.91%/yr, and the **rank of what the residual adds over the demean has IC
  -0.0234 (t = -2.64)** — significantly *negative*. **No trial spent.**
  **Two reasons, and the second is the general one.** The specific reason is the entry above: a
  unit loading removes 100% of a between-region component that carries the wrong sign, while a
  free beta removes only `beta_i` times it — median `beta` **+0.874**, IQR **0.944**, and
  **48.8%** of names further than 0.5 from unity — so the flexible model leaves a name-varying
  slice of a harmful component in the score. **The source's argument that a free beta beats a
  unit loading presupposes the group factor is priced; here it is priced with the wrong sign, and
  the more flexible model is therefore worse.** The general reason is `SUMMARY.md` #1's triage
  rule, which this session should have applied before writing the screen: the demean estimates
  **zero** parameters, the residual estimates **one per name per date**, and an IQR of 0.944 on a
  quantity whose true value is near 1 is that estimation error made visible.

- **[Measured 2026-09-10, nightly] `SUMMARY.md` #97: what a region demean removes is 9% of the
  average name's variance, it is ~2% for the half of the universe that is US, and a quarter of
  the daily reading is the trading calendar.** The nested identity
  `R_j = R_MKT + (R_REG - R_MKT) + (R_j - R_REG)` needs no estimation and telescopes. Train, 125
  names with a qualifying region:

      returns   global/market   region deviation   name deviation   (cross terms |.| <= 1.5%)
      daily         25.85%           14.53%            61.29%
      weekly        28.96%            8.97%            62.34%

      region-deviation share by region, weekly:
      HK 36.8%   JP 25.1%   GLOBAL 15.6%   DE 14.3%   UK 11.7%   US 1.8%

  Three readings. *(a)* **The honest size of what a demean removes is ~9%, not ~15%**: the daily
  figure is inflated 1.6x by the session offset, the same artifact 2026-09-06 measured at 4x on
  cross-serial residuals and 2026-09-07 at 4.8x on pairwise correlations. Three statistics, one
  artifact, three different magnitudes — **it is real in every reading and its size is a property
  of the statistic, so quote the weekly one.** *(b)* **For US names the region deviation is
  1.8%**, so for the 52% of this universe that is US the operator is nearly a market demean and
  removes almost nothing a cross-sectional ranking had not already netted out. Whatever
  `lv_illiq_region_relative` gained, it gained it on the *other* 48%. *(c)* The name-deviation
  share is ~62% either way, which is the term every cross-sectional score here is trying to rank.
  **The currency half, with two placebos the universe supplies free.** Daily `R2` of a
  USD-converted return on its own currency's USD return: **EUR 20.98% (beta +1.18), GBX 14.90%
  (+1.20), JPY 5.86% (+0.73), HKD 0.68%** — and HKD is **pegged**, so that row is a placebo and
  it reads zero. The second placebo is the USD-quoted line of the same regions: UK **0.00%**
  against its 10 GBX names' 14.90%, DE 0.00% against 20.98%, JP 0.00% against 5.86%. And a
  cross-currency control has JPY names at **0.09%** against EUR. **102 of 140 instruments — 73%
  of the universe — are USD-quoted and carry the component identically zero**, so the average
  name's currency share is **~3.3%**, about a quarter of the region-deviation term and confined
  to 27% of the book. Two riders worth carrying: the EUR/GBX betas exceed 1, which is
  Campbell et al.'s mechanism observed directly — currency exposure is **correlated with global
  equity**, so a score partly ranking currencies is partly making a levered market bet — and the
  **region label is not a currency label here** (UK is 10 GBX plus 4 USD lines, DE 12 EUR plus 1),
  so a region demean subtracts a mean of mixed currency exposure from names of pure exposure.

- **[2026-09-10, nightly] `range-variance` is declined a TENTH consecutive session, and for the
  first time the decline rests on the operator that rescued another family rather than on another
  null.** The one repair never tried there was the region demean, `liquidity-volume`'s single
  measurement win. It cannot work: tonight's `m`/`dm` split puts 21-day Garman-Klass volatility's
  **`m` half at +5.57%/yr (t = +3.93)** — the only strongly priced group-mean half in the repo —
  and its `dm` half at **+6.35%/yr (t = +4.42)**, so the artifact is *both* a between-region level
  effect and a within-region one, and demeaning removes neither. **Fifteen screened mechanisms,
  one identified cause, four independent robustness statistics that all flatter the artifact**
  (most monotone score in the repo, second most phase-stable with the lowest phase SD, largest
  |IC| at 0.0645, and now the only priced `m` half). A trial there would put a knowingly
  artefactual book at the top of the non-`price-trend` leaderboard where a later session would be
  entitled to build on it. The recommendation is unchanged and needs a human: **the family is
  unreachable on this universe rather than unexplored, and `program.md`'s cold-family allocation
  rule should be amended or the family retired.** Both are edits to a frozen file.

- **[Measured 2026-09-11, nightly] A long-only affine portfolio policy cannot choose its own
  breadth, and this closes `research/SUMMARY.md` #98's structural claim on arithmetic rather
  than on evidence.** The parametric portfolio policy (`w = 1/N + (1/N)*theta'xhat`, clipped
  long-only) was sold as the first construction that "ranks nothing and holds no band", i.e.
  one whose breadth follows from a utility instead of from another book's machinery — which
  matters because `learnings.md`'s own house table names the band as the one node that must
  never be inherited. Trial #90 ran it and it works (validation **0.875**, a new
  `statistical-learning` lead, second-best non-`price-trend` result ever), but the claim is
  false twice over. *(a)* Breadth is a fixed **share**, not a fixed **number**: `spearman(pool,
  names held) = +0.942` against `spearman(pool, share held) = +0.151`, share 0.605 on train and
  0.626 on validation, so this universe's pool growing 68 → 125 between the splits doubled the
  book 41 → 78 names with nothing about the signal changing. *(b)* And the share is not chosen
  either. A name survives the clip iff `1/N + s*v/N > 0`, i.e. `s*v > -1`, **which holds for
  every name with a non-negative composite at every positive tilt scale `s`** — so breadth has
  an arithmetic **floor** at the count of above-average names (train 32.2 of 68.2; validation
  63.9 of 125.1, about half the pool and about four fifths of what the book actually holds),
  and no rescaling can go below it. Getting below the floor means subtracting a threshold from
  the composite before the affine map, and a threshold on a composite **is a rank cut**.
  **The long-only clip is a band with its width removed from your control.** The consequence
  bites because the policy's own composite, depth-profiled on the lab's inherited slice grid
  with a flat placebo beside it, carries **+9.47%/yr (t = +6.79) over ranks 1-15 and is negative
  in every slice past 15** (-2.36 at t = -2.02, -0.84, -4.26 at t = -2.88): the book held 2.8x
  and 5.2x past its own score's content because it had no choice. **Standing rule: an
  affine-weight proposal must state what sets its breadth before it is written; if the answer is
  "the clip", the answer is "about half the pool".** The shape itself is worth keeping and its
  one remaining live node is the characteristic set — only a characteristic whose own profile
  carries past rank ~45 (`ILLIQ` is the sole one measured here) could make the floor's breadth
  appropriate rather than merely unavoidable.
  *Method note, and it is the transferable half:* the repair was **written in full and measured
  before being scored**, and it emitted 76 rows in total and none on validation, which is how
  the floor was found. The candidate was deleted rather than run, so it is not a trial and
  raised nobody's bar. Fifth instance of this repo's oldest habit — check what a component
  actually permits — and the first on a *weight function's algebra* rather than on a line of
  code or an imported statistic; the answer was available on paper before any data was loaded.

- **[Measured 2026-09-11, nightly] An own-weight excess screen ranks arms WITHIN a construction
  and must not rank one construction against another — the first case where the
  over-prediction rule inverted an ordering instead of shrinking a margin.** The screen that
  motivated #90 was run in the corrected form this file asks for (weighted by the book's own
  weights per 2026-09-10, one common 334-date train sample, churn and the book's
  trailing-volatility percentile beside every arm) and every control passed: the policy read
  **+10.70%/yr (t = +6.83)** against +7.46 for rank-and-band on the identical `theta'x` at
  matched breadth, +1.92 for #98's own hand-set `theta=(1,0,0)` control, and **-0.32%/yr for the
  same machinery driven by a characteristic that reads no market data**. Within the
  construction that ordering is informative. Across constructions it is not: the seated
  `liquidity-volume` lead screens at **+4.80%/yr and scores 0.942**, this book screens at
  **2.2x that and scores 0.875**. Two free readings say where it went. The same screen re-run on
  **validation** gives **+5.39%/yr (t = +2.61)** against train's +10.67, so half the screened
  mean was a train phenomenon; and the book sits at a trailing-volatility percentile of
  0.567-0.581 against the equal-weight pool's 0.510, so the rest is paid in the denominator the
  screen structurally cannot see. This is the `lv_illiq_stocks_only` lesson (2026-09-10) at a
  coarser grain: **print the volatility percentile, and never convert a screened mean into a
  cross-construction Sharpe ranking.**

- **[Measured 2026-09-11, nightly] `SUMMARY.md` #99 is closed in both halves, each for a
  structural reason rather than a null, and neither half survives on `price-trend`.**
  *(a)* **The breadth audit's repair is the identity here.** The worry — a z-score is invariant
  to a score's scale but not to the size of the cross-section it was computed over — is real,
  but on the seated champion effective bets move only **22.1 → 25.5 (+15%) across a 4.2x pool
  span** (33 → 136 names, `spearman` +0.331), because the band is absolute (top-15/top-25 per
  leg) and the magnitude transform is applied only within the held set; and a `1/N_t` factor is
  one constant per row on a vector that is renormalized to sum to one, i.e. **literally the
  identity**. The worry was live all along on the affine policy above, and far larger than the
  note imagined. *(b)* **The winsorization check dies on the champion's own weight bound.** The
  note's premise is that under z-score-magnitude weighting the most extreme names *are* the
  largest positions; true of the ordering, false of the magnitudes, because the weights come
  from `(s - min)/(max - min) + 0.25` over the **held** set — a bounded affine rescaling whose
  largest weight is exactly **5x** its smallest by construction, so an unbounded z-score never
  reaches the weight vector. Clipping in NAMES per the note's own rider moves HHI **-0.5%** at
  one name each end and **-5%** at three (top weight 0.0971 → 0.0885 → 0.0785, effective bets
  23.4 → 23.5 → 24.7), worth ~**0.001** of Sharpe at this file's own de-concentration price
  against a **0.057** resolution floor — fifty times below what the split can resolve. No
  drawdown call was made (+0.7% of effective bets predicts +0.05pp, inside the ±1.2pp
  unfalsifiability floor). **The outlier-treatment axis is closed for the whole `price-trend`
  family, and the reason generalises: ask what a weighting transform's RANGE is before asking
  what its input's tails do.**

- **[Measured 2026-09-11, nightly] `SUMMARY.md` #100's period-concentration check separates
  content from noise in the right direction, finds the incumbent to be the repo's most
  period-concentrated live score, and is the first robustness statistic of five on which the
  `range-variance` artifact does NOT rank first.** Train, top-20 band excess as a per-period
  series, rule stated in periods and names:

      score                      mean %/yr     t      top-16 periods carry   trim-8-each-way t
      champion 4-horizon mom       +3.77     +2.31          93.4%                  +2.90
      region-relative ILLIQ        +4.38     +4.36          49.4%                  +4.89
      same-minus-other month       +6.71     +5.77          42.4%                  +6.93
      21d reversal                 +1.89     +1.33         163.6%                  +1.52
      [ctl] GK 21d vol level       +8.20     +3.59          66.3%                  +4.24
      [ctl] placebo hash           +0.44     +0.51         368.3%                  +0.55

  Read the ordering, never the levels. The two **least** concentrated scores are exactly the two
  seated non-`price-trend` leads; the **most** concentrated live score is 21-day reversal, the
  weakest lead, whose top 16 of 409 months carry 164% of its mean (the rest is net negative);
  and the placebo's 368% is what the statistic must read on an object with no content, which is
  what calibrates it. Two things carry. **The champion's own score is the second-most
  period-concentrated live score in the repo** — 16 of 397 train months carry 93% of its top-20
  band excess — recorded as concentration and *not* as refutation, per the source's own rider
  that concentration is where the economics lives. And **21-day Garman-Klass volatility sits
  mid-table**, behind both seated leads, so the standing "four independent robustness statistics
  all flatter the artifact" line must not be quoted as five. That neither rescues
  `range-variance` nor weakens its closure: **the family is closed on fifteen mechanism screens
  with one identified cause, not on robustness statistics** — which is the right way round, and
  worth saying explicitly now that one of them has come back neutral.

- **[Measured 2026-09-12, nightly] A cumulative top-`k` statistic cannot locate a band,
  because its t-statistic RISES with `k` under pure dilution. Only the marginal profile
  can.** Profiling every characteristic `strategies/lib` can build out to rank 80 (171
  train dates, pool >= 90), the seated `liquidity-volume` lead's score reads cumulative
  top-`k` excess **+9.16 (t = 4.84) / +5.47 (4.60) / +4.41 (5.10) / +3.19 (4.98) / +2.49
  (t = 5.92)** at k = 15/30/45/60/80 — a t-statistic climbing monotonically to the deepest
  slice measured, which reads exactly like a score whose content reaches 80 names and which
  nearly bought a proposal to widen that lead from its ~36. **It is an artifact.** The
  marginal slices on the same sample are **+9.16 (4.84) / +1.78 (1.08) / +2.29 (1.53) /
  -0.47 (-0.33) / +0.39 (0.30)** — flat past rank 45 — and the cumulative *mean* falls
  monotonically throughout, which is what dilution looks like; the t rises only because
  averaging more names shrinks the estimator's standard error faster than it shrinks the
  mean. So the existing rule is intact and was right: **breadth beyond where a score's
  MARGINAL slices go flat is dilution**, the seated lead is already near its indicated
  breadth, and the standing instruction not to take a fourth point on the
  `liquidity-volume` band bracket is vindicated rather than overridden. Sixth instance of
  this repo's oldest habit — check what a thing actually measures before crediting it — and
  the first on a *statistic's own asymptotics* rather than on a line of code (the `dropna`
  trim cohort), an imported screen (the Henriksson-Merton bet), or a weight function's
  algebra (the affine breadth floor). **Never read a cumulative profile as a depth profile.**
  What the same table does establish at this depth: of everything the lib can build,
  region-relative `ILLIQ` is the **only** characteristic with positive marginal content past
  rank 30, and `rev21`, `volume_shock` and `unexplained_volume` have none anywhere (placebo
  flat and sign-inconsistent, max |t| 1.52, so the table is readable).

- **[Measured 2026-09-12, nightly] The house `common` intersection is NOT selection on the
  outcome: at matched pool size it costs no leg anything, and the one alarming reading it
  produced was breadth in disguise.** `research/SUMMARY.md` #103 imported the complete-case
  literature's two-channel claim — lower expected return *and* lower breadth — onto the one
  construction node every trial here applies and none had measured. On 393 train dates the
  raw readings looked like a hit: names the ppp3 intersection excludes earn **more**, not
  less (+2.48%/yr, t = 1.37; +7.05 at t = 2.92 on `mom+seasonal`), the mechanism is listing
  age (kept names average **20.97 years** against the excluded set's **6.87**, with 62.6% of
  excluded names younger than five years against 0.0% of kept ones), and the momentum leg
  loses **70% of its top-20 band excess** inside the intersection (+3.53 at t = 2.11 -> +1.04
  at t = 0.76, paired -2.49 at **t = -3.38**, placebo -0.13 at t = -0.18) while `illiq_rr`
  (-0.36, t = -0.47) and the seasonal score (-0.63, t = -1.75) lose nothing. **The decisive
  control dissolves all of it**: measured against a random draw of the intersection's own
  size, so the breadth channel is differenced out exactly, the momentum loss is **-0.65 at
  t = -1.38**, `illiq_rr` -0.14 (t = -0.27), the seasonal +0.12 (t = +0.43), placebo -0.29
  (t = -0.55). A standing worry is retired: no statistic computed after the intersection is
  conditional on a self-selected population in any way that reaches a book. **Two things
  survive.** *(a)* The breadth cost is real and is a property of the **leg, not the pool
  rule** — a random 20-name reduction costs momentum -1.69%/yr and `illiq_rr` -0.26%/yr
  (t = -0.52) — which composes with the depth-profile mechanism and agrees with it: the
  steep-profile leg is the fragile one, so **a multi-leg book pays its pool tax on whichever
  leg has the steepest profile.** *(b)* Separately from the pool rule, **listing age does
  select on momentum content**: dropping names younger than five years costs momentum
  -1.10%/yr at matched n (**t = -2.41**) against a placebo's -0.34 (t = -0.68). That is an
  **anti-candidate**, not an idea — in a current-constituents universe the young names are
  the ones added to the store late because they grew into it, so tilting toward them is
  tilting into the survivorship bias, and it must not be traded. Carry it as a caution on
  every momentum reading in this repo. No imputation module was written, per #103's own rider.

- **[Measured 2026-09-12, nightly] `rank(blend)` and `blend(ranks)` are genuinely different
  books, and the class of proposals comparing them is retired anyway — as unresolvable, not
  as an identity.** 453 train dates, equal weights, top-20 bands on each pair's own
  intersection: `spearman(A, B)` = **0.946-0.951** with minima as low as 0.798 and top-20
  overlap 0.86-0.89, so the pre-committed `spearman >= 0.98 AND overlap >= 0.95` identity
  line is **not met**. This falsifies the *premise* of 2026-09-11's pre-registration, which
  declined an arm partly because it and the policy were "the same object differing only in
  policy shape" — they are two objects. The *conclusion* survives on the other argument and
  that is what to carry: of three live pairs only one reaches |t| = 2 on band excess and the
  signs disagree (+1.08, -0.42, +0.61; placebo controls +0.10 and -0.32), so **no ordering
  between the two combination orders is established** and a trial would pay a permanent DSR
  increment for a margin the split cannot resolve. Note the shape of the screen's own answer:
  the placebo *pair* agrees at 0.9746, i.e. **more** closely than any live pair, so ~0.95 is
  roughly what the operator reads on noise at this cross-section size — the divergence is not
  where the content is. Run once per pair that matters; never per candidate.

- **[Measured 2026-09-12, nightly] The `neutralize` operator is closed here on evidence: it
  passes the source's own book-variance screen and is then disqualified by the placebo.**
  `SUMMARY.md` #104's case was that 2026-09-10 screened a *regional* residual on a **score**
  statistic (IC) while the source's claim is about **book variance**, and it named three
  repairs. All three were made — the **market** factor rather than the region one, **with**
  the residual-volatility standardization, graded on the **book's** realized volatility and
  formation-window beta — plus both construction traps (alpha excluded from the score,
  regression windows ending at `t-1`). On 211 train dates the precondition clears easily
  (`spearman(plain, residual)` 0.7221, top-20 overlap 0.611) and the pre-committed PASS line
  is met: top-20 book volatility **0.1696 -> 0.1476, -13.0% at t = -4.60**, band excess
  unchanged (+3.24 -> +3.17, paired -0.06 at **t = -0.03**), beta **1.103 -> 0.835**. The
  standardization is load-bearing exactly as claimed: without it the score has more spread
  (+5.91, t = 3.20) and **no** volatility benefit (+3.0%). **Then two things kill it.** *(a)*
  A score reading **no market data** also builds a lower-volatility book than plain momentum
  (**-7.9%, t = -2.60**), because plain momentum selects volatile names — so over half the
  headline -13.0% is not neutralization, and book volatility falls **monotonically** in band
  size (0.1608 at k=10 to 0.1418 at k=40), which is diversification available to any score.
  *(b)* Decisively, the residual score **has no readable depth profile**: not one marginal
  slice reaches |t| = 2 (max +4.23 at t = 1.66) while the **placebo reaches it twice**
  (-3.73 at t = -2.25, -3.47 at t = -1.96). That is the `pt_raw_reversal_control` signature
  of 2026-09-09 — the control more structured than the signal — so by the house rule no band
  can be set, and therefore there is no candidate to write. The triage rule is confirmed on
  the way past: one parameter per name per date, median trailing beta 1.002 with **IQR
  0.621** and **29.1%** of names further than 0.5 from unity. The archived residual-momentum
  attempts of 2026-08-12..14 neither pre-empt nor contradict this; none graded the book
  statistic or used the standardization, and their numbers may not be quoted as established.
  **General lesson, now on its second independent confirmation: a pass on a book-variance
  statistic means nothing until a placebo book is priced beside it, because diversification
  and low-volatility selection both lower book volatility without any operator at all.**

- **[Measured 2026-09-12, nightly] The parametric portfolio policy's last live node is empty,
  so the shape is structurally finished on this universe.** #90 established that a long-only
  affine policy's breadth is an **arithmetic floor** near half the pool that no rescaling can
  lower, and the lab's standing next-idea was the one repair left: choose characteristics
  whose content reaches that breadth, `ILLIQ` being the only one then measured past rank 45.
  Two free measurements close it. *(a)* **There is no deep SET available** — region-relative
  `ILLIQ` and an inverted dollar-volume (size) rank correlate **+0.825** pooled over train
  rebalance dates, so a policy on both is a one-characteristic policy, and nothing else the
  lib builds has marginal content past rank 30. *(b)* **The screen orders the arms against the
  hypothesis**, on the one comparison an own-weight excess screen is still allowed to make
  (every arm the same construction, only the characteristic set varying; 334 common dates):
  #90's set **+10.45%/yr (t = 6.42)**, `mom+seasonal` **+8.57 (5.83)**, `illiq_rr` alone
  **+4.68 (4.28)**, `illiq_rr+size_inv` **+4.14 (4.14)**, `size_inv` alone +0.52 (0.63),
  placebo -0.04 (-0.18). The content driving this policy comes from the characteristics whose
  profiles die by rank 30, so matching the set to the floor's breadth throws the content away.
  **Both of the shape's nodes are now closed in opposite directions — breadth cannot be
  lowered and characteristics cannot be deepened — so do not propose another PPP variant.**
  (The harness reproduced the lab's own screen to within 0.25%/yr on #90's set, +10.45 against
  the recorded +10.70, which is what licenses reading the other rows.)

- **[Measured 2026-09-13, nightly] `range-variance` was closed on fifteen screens of ONE object,
  and a different object in the same family survives the control that killed it. Before recording
  a family as closed, name the object the screens actually ranked.** Every one of the thirteen
  consecutive declines — the fifteen mechanism screens, the one identified cause (a
  current-constituents universe in which the high-volatility survivors did well), the four
  robustness statistics that flatter it — is a statement about ranking names by a volatility
  **level**, which is the same bet as the refuted high-vol side of `low-volatility / quality
  tilts`. Two unit-free objects were profiled against it tonight on train, marginal slices only.
  *(a)* A unit-free **ratio** of two volatility estimators is also empty: `RVR` =
  `parkinson_vol(21)/realized_vol(21)` reaches |t| = 2 in no marginal slice, its signs alternate,
  and the **hash placebo's deepest slice (t = -1.65) is more significant than any `RVR` slice
  (max 1.68)** — the `pt_raw_reversal_control` signature, so no band can be set. At a 63-day
  window it is flat everywhere (max |t| 0.94), which settles that this is a **content** null and
  not an estimator-noise null, since `RVR` is a ratio of two noisy estimates and a short-window
  null would otherwise be ambiguous. **`RVR` is closed.** *(b)* A unit-free **second moment** of
  one estimator is not: vol-of-vol (`std(RV21,252)/mean(RV21,252)`) carries **+4.85%/yr
  (t = +2.46) over ranks 1-15 and nothing past 15** (-1.19, +0.00, -2.05, -0.51), placebo clean,
  and its cumulative series falls in **both** mean and t past the band (top-5 +9.10 t=2.64,
  top-10 +8.45 t=3.33, top-15 +4.85 t=2.46, top-20 +3.28 t=1.94, top-25 +2.78 t=1.80) rather than
  rising under dilution. **The decisive control is the one this family has never passed**:
  `spearman(vol-of-vol, GK 21d level)` = **+0.0915** at 0.216 top-15 overlap, and measured inside
  the **high-GK half**, with the level differenced out, the effect **strengthens to +5.59%/yr
  (t = +2.75)** against the placebo's -1.93 (t = -1.14) on the identical restriction. It is also
  not a re-labelling of anything seated (`spearman` -0.0935 to `ILLIQ`, +0.0039 to 12-1 momentum,
  +0.0769 to the volatility level; 0.164 top-15 overlap with momentum; +3.96%/yr at t = +2.11
  inside the high-`ILLIQ` half). Two weaknesses recorded with it: the **stock sleeve alone** reads
  +4.40%/yr at **t = +1.79**, and inside the **high-momentum** half it fades to +1.29 (t = +0.84),
  so the effect is weaker among past winners. **Seventh instance of this repo's oldest habit
  (check what a thing actually measures before crediting it) and the first in which it reopened
  something rather than retiring it** — the previous six all closed an axis.
  *Method note, and it is the transferable half:* the object was **not traded the night it was
  found**. Tonight's screen looked at three objects and five band sizes before this one was
  picked, so the sign and band a trial would carry are **selected from that search**, and the
  deflated-Sharpe machinery cannot see within-trial selection (`SUMMARY.md` #60). The correction
  available is to write the whole search path into the journal and pre-register the trial with
  nothing left to choose, which is done. **A pre-commitment that is abandoned the first time it
  costs something was never a pre-commitment**; this one bound, and the delay is one day.

- **[Measured 2026-09-13, nightly] `SUMMARY.md` #105 closes: the lab's short-history number is not
  an age-conditioning effect, the uncertainty conditioning that IS here runs through volatility,
  and it lives in the magnitudes rather than the ordering.** On the stock sleeve over 666 train
  dates the age band is too thin to cut at five years (mean 6.9 names under 5y in a mean pool of
  43.9; only 172 of 666 dates hold ten), so the screen ran on terciles — which is also #107's rule,
  adopted tonight. Momentum top-20 within each tercile, excess over that tercile's own mean so any
  level bet is differenced out: **history length is a null and non-monotone** (+2.23 / -0.97 /
  +1.35, gradient **-0.88 at t = -0.71**), **trailing 252d vol is monotone** (+0.07 / +0.76 /
  +3.63, gradient **+3.56 at t = +2.09**), **placebo flat** (gradient +0.47, t = +0.34). So the
  2026-09-12 number is **not** an age-conditioned underreaction effect and has no competing
  conditional mechanism through vintage to be confused with. **The confound control splits the
  surviving half in two and is the transferable part**: a fixed IC yields a bigger band excess in
  a more dispersed cross-section for free, and the high-`SIGMA` tercile is **2.0x** the low one's
  dispersion — normalising by it, the gradient survives (+0.0357, t = +2.16), but the **Spearman
  IC within each tercile is a null** (+0.0167 / +0.0212 / +0.0303, gradient +0.0136 at
  **t = +0.57**). **Momentum is no better at ranking high-uncertainty names; the names it ranks
  highly simply run further.** Recorded as consistent-with rather than evidence-for: two correlated
  statistics at t ≈ 2.1 with a null IC beside them, at n = 156, is a weak identification. **Standing
  rule from it: normalise a band excess by its cell's own cross-sectional dispersion before
  comparing cells, and print the IC beside it — the two disagree, and which one moves says whether
  an effect is in the ordering or in the tails.**
  **#106's level leg, printed whatever it said, came back POSITIVE and that is precisely why it
  must not be traded**: the youngest-20 tilt earns +3.53%/yr at **t = +2.18** (n = 299). In a
  current-constituents universe a short-history name both listed recently *and* survived into
  today's index — the most selected slice in the pool. Anti-candidate, and a caution on every
  momentum reading in this repo.

- **[Measured 2026-09-14, nightly] The champion's non-standard error is 0.079, five of the six
  recorded promotion steps are smaller than it, and 69% of it sits on ONE node — the one this
  file already refuses to give a default value to.** `research/SUMMARY.md` #92's specification
  curve, carried unrun for five sessions, run to a node list pre-committed in the journal before
  any number existed (nine nodes, 13,824 cells, a 19-variant one-node-at-a-time dashboard plus a
  160-draw seed-0 subsample; scored through `engine.protocol.evaluate_split(..., "train")` so the
  engine's cost/lag/cap conventions are bit-identical and neither validation nor holdout is ever
  read; 178 variants, 0 failures; falsifier passed at **+0.969** against the recorded 0.970).

      set                            n     mean     SD     min     max    default's percentile
      full sampled curve            159   +0.947  0.079  +0.785  +1.160         67th
      defensible subset (skip > 0)  108   +0.939  0.075  +0.785  +1.149         69th

  **The decision `#92` specifies fires on its second branch.** Promotion validation steps on
  record are +0.242 / +0.005 / +0.008 / +0.067 / +0.014 / +0.028, and the NSE is also the same
  size as the paired sampling SE at the correlations this family's candidates sit at (0.076-0.080
  at `rho` 0.997-0.98). **A share of this repo's recorded history is a ranking of construction
  paths rather than of signals**, and by the note's own rule the response is the written house
  convention (#93, already written 2026-09-10), never another candidate. **Boundary, and it is
  conservative**: the NSE is a *train* dispersion and the margins are *validation*, so a
  validation-scored curve would add the sampling noise of a window a ninth as long — **0.079 is a
  lower bound.** The house default sitting at the 67th percentile rather than the maximum is the
  reassuring direction; the argmax of a curve is what overfitting looks like from outside.
  **Where the variance lives, which is the finding rather than the SD:**

      node          dashboard range   eta^2 curve   eta^2 after residualising breadth
      core_n            0.139            0.694                  0.572
      min_history       0.001            0.042                  0.058
      bracket           0.044            0.035                  0.096
      trim              0.039            0.025                  0.026
      skip              0.020            0.022                  0.038
      pool              0.041            0.019                  0.018
      weighting         0.022            0.004                  0.005
      K (tranches)      0.045            0.003                  0.022
      band_mult         0.003            0.000                  0.002

  Everything six weeks of trials argued about — bracket (#41/#42/#44), tranche count
  (#32/#43/#46), within-leg weighting (#52/#53/#54), the trim (#37-#40/#45), the pool rule — is
  **0.086 of eta^2 between all seven of them.** And `core_n` is **not breadth**: residualising on
  `avg_positions` leaves it at 0.572 and moves the SD only 0.079 → 0.077, while the fitted breadth
  slope is **-0.0266 per 10 names on train**, independently replicating the **-0.0278** fitted on
  validation on 2026-09-08 from five books. `core_n` moves Sharpe 1.053 → 0.877 across its 3x span
  while moving breadth 23.3 → 32.6 names (worth ~0.025 at that slope) and while trading *more*
  (2.72x against 1.34x), so it is ~7x its own breadth effect with cost working against it. What is
  left is **depth**, and this confirms the 2026-09-08 rank-slice mechanism at **book** level.
  **Two things this settles that no trial had.** *(a)* The house table's refusal to give
  `BAND_N`/`CORE_N` a default is vindicated and priced: it is not merely construction-specific, it
  is where the construction dispersion lives. *(b)* **The "band" is two nodes, not one.** The
  *hysteresis ratio* is a measured zero on the K=6 base — dashboard range 0.003, `eta^2` 0.000, the
  only node that rounds to zero — which fills the gap this file explicitly flags ("the band is
  present in the reinstated K=6 champion and its marginal value there has never been measured").
  Core depth carries 69%; the ratio carries none. Stop describing them as one component.
  **EMBARGO, and it is the point of the measurement.** `core_n = 10` is the best dashboard cell on
  train (+1.077) and **is not a candidate**. It is a train screen and this file's ⚠ concern is that
  the ranking split is not the resolving split; it is the same direction as #51, whose +0.109 on
  validation came with a holdout collapse 0.875 → 0.691 and −1.8 effective risk bets, which the
  post-#43 corollary forbids choosing; and a 0.079 dispersion makes the choice unresolvable by
  construction. **The deliverable is a dispersion, not a winner.** `skip = 0` was included on
  purpose to avoid set-shaping and changed nothing (0.079 against 0.075) — recorded because
  checking is the only way to know. `min_history = 756` averages +0.033 higher across the curve
  as an interaction rather than a main effect, in the **survivorship direction**, exactly as #93's
  rider warns.

- **[Measured 2026-09-14, nightly] `range-variance`'s first recorded trial lands at the
  equal-weight floor, the family's construction falsifier passes exactly, and the obvious repair
  is killed for free — so the family is open, honestly scored, and has nothing further to build
  on.** `rv_volofvol_top15` (scout, trial #91) ran exactly as the 2026-09-13 session
  pre-registered it with nothing left to choose: validation **0.494**, inside the pre-registered
  0.30-0.90 but below the 0.55 point estimate and level with the 0.49 equal-weight floor, at
  **15.0** names against the 15 predicted and **4.62x** turnover against ~4.3x. **The construction
  falsifier passing while the performance estimate misses is the informative combination**: the
  2026-08-29 failure mode that swamped four consecutive non-`price-trend` trials (selection and
  turnover moved together, so the trial measured the broker) is ruled out by construction, and what
  is left is a content reading. Fourteen sessions of cold-family recommendation are discharged and
  `program.md` needs no amendment.
  **Three follow-ups, all free, and the pattern across them is the transferable half.** *(a)* The
  recorded ETF-sleeve weakness **dissolves in the opposite direction**: the stock sleeve carries
  +6.66%/yr (t = +3.14) against the full pool's +5.85, the ETF sleeve is not measurable at all (42
  ETFs will not fill a top-15 against a 45-name pool, so last night's weaker `t` was **n**, not
  sleeve), and the book already holds **11.0% ETFs against a 30.0% pool share**. The bottom band —
  printed per `SUMMARY.md` #84 — supplies the mechanism: full pool −4.12 (t = −2.52) against the
  stock sleeve's −2.13, so **the short side is where the ETFs are**, which is what creation-and-
  redemption arbitrage should do to the *stability* of a basket's realized volatility. The
  long-only book never trades that side. *(b)* The fade among past winners is **confirmed and its
  confound differenced out**: inside the high-momentum half the effect is +1.01 (t = +0.68), and
  the objection that halving the pool dilutes the band dies because the **high-GK half is the same
  halving** (pool 65.0) and reads +5.70 (t = +2.87). Held names' momentum percentile is 0.504
  against 0.500, so the score is momentum-neutral in what it *holds* and momentum-dependent in what
  it *pays*. *(c)* **The conditional repair is killed on the denominator.** The low-GK half reads
  **−0.49 (t = −0.39)** — the control the original screen did not print — so the whole effect lives
  among already-volatile names, and vol-of-vol inside the high-GK half has a genuinely *sharper*
  profile (+6.77 at t = +3.24 in ranks 1-15, **−5.94 at t = −3.00** in 16-30, placebo clean). Then
  the 2026-09-10 rule answers it: the held book's trailing-vol percentile goes **0.542 → 0.727**
  in a universe whose top half runs **1.93x** the bottom half's volatility, against a screened gain
  of at most +0.8%/yr (~+0.05 of Sharpe at this book's ~15.6% validation vol). Predicted net
  negative, trial not spent — and the object is in any case a deliberate tilt into the
  high-volatility half of a current-constituents universe, i.e. into the artifact fifteen screens
  closed this family on.
  **General form: all three were settled by printing something the original screen had left out —
  an `n`, a bottom band, a low-side control, a volatility percentile — and none needed a trial. The
  repair that looked strongest on the statistic the screen reports is the one that statistic
  cannot see.**

- **[Measured 2026-09-14, nightly] Third confirmed instance of the cross-construction rule, and
  the first prospective one — with its previously-stated mechanism removed.** 2026-09-11 recorded
  that an own-weight excess screen ranks arms *within* a construction and must not rank one
  construction against another, and explained its two instances by the book's volatility
  percentile. Here the seated `liquidity-volume` lead screens at **+4.80%/yr** and scores
  **0.942**; `rv_volofvol_top15` screens at **+4.85%/yr** and scores **0.494** — near-identical
  screened means, a factor of 1.9 apart in Sharpe — and the volatility percentile **exonerates the
  denominator** (0.457 on validation, 0.536 on train, against the equal-weight pool's ~0.51 and
  the champion's 0.635/0.738). **The rule holds with its stated mechanism removed**, so it is a
  property of the screen rather than of the books it has so far been applied to. Never convert a
  screened mean into a cross-construction Sharpe ranking, and do not assume the volatility
  percentile will explain why.

- **[Measured 2026-09-15, nightly] Ninety recorded trials are worth ~1.6 independent bets, the
  engine counts 24, and the estimator's threshold sits above the entire mass of this repo's
  correlation distribution.** `research/SUMMARY.md` #108 asked for an effective-trial count and
  asserted the lab deflates at the raw count; **it does not, and checking that is the finding's
  first half.** `engine/protocol.py:343` has clustered validation return series by single linkage
  at `TRIAL_CLUSTER_RHO = 0.95` all along, and `engine/metrics.py:127` passes that count to
  `deflated_sharpe`. **Eighth instance of this repo's oldest habit, and the first applied to a
  criticism from `research/` rather than to a claim from inside.**
  **The live reading**, 90 stored validation series: median pairwise correlation **0.784**, with
  **96.8%** of pairs above 0.50 and only **8.6%** above 0.95; PC1 carries **79.4%** of total
  variance; participation ratio `(ΣL)²/ΣL²` = **1.56** against the engine's **24.0**. Removing PC1
  — because long-only at gross ≤ 1.0 makes every book a near-fully-invested equity portfolio, which
  is a constraint-set artifact and not a search property — leaves **4.12**, against **84.07** for
  the identical pipeline on 90 i.i.d. series: **~4.4 of 90 on a like-for-like scale.** Residual
  pairwise correlation is then median **-0.046**, so PC1 is essentially the whole dependence.
  **Two controls decided what may be reported and both earned their place.** The **Kaiser count is
  disqualified** — it reads **44** on 90 genuinely independent series at `N=90, T=1562`, which is
  Marchenko–Pastur spread, not structure. And the failure mode that actually bites was the one
  flagged second: single linkage is **blind below its threshold**, reading **90** on 90 series
  sharing a factor at pairwise 0.80. (Chaining is real — 1.0 on a ladder whose ends correlate 0.03
  — but it is *not* what happens here: the engine's largest cluster, n = 45, has its own
  participation ratio of 1.14, so counting it as 1 is nearly exact. The error is the other 23
  clusters, mutually correlated at ~0.78 and counted as 23.)
  **The direction, stated carefully because the session's own pre-registration got the label
  backwards and the correction flips the finding.** A **larger** `n_effective` means a higher
  `expected_max_sharpe` and a **harder** bar, so counting 24 where the structure says 1.6–4.4 means
  the engine **over**-deflates, not under. On the champion's stored series the bar moves DSR
  0.9933 (n=1.56) / 0.9686 (12) / **0.9546 (24, today)** / 0.9215 (90). **This is not a bug and no
  session should treat it as one**: `effective_n_trials`'s docstring says it is "deliberately
  conservative" and the behaviour matches exactly. What is new is the magnitude — 0.95 sits at the
  **91st percentile** of this repo's own pairwise correlations, so the whole mid-correlation range
  where the lab's breadth lives is scored as fully independent. The threshold is the knob, it is in
  frozen `engine/`, and it is a human's to rule on.
  **The binding rider, and it is why none of this licenses relaxing anything.**
  Sullivan–Timmermann–White require the correction to span the universe the winner was plausibly
  drawn from, including candidates nobody ran because the literature pre-filtered them — and nearly
  every mechanism here arrives from `research/SUMMARY.md`. **The repo over-deflates against its own
  history and under-deflates against the literature universe; the two errors oppose each other and
  must never be netted.**

- **[Measured 2026-09-15, nightly] The deflator's dependence correction produces the exact
  incentive its own docstring says it exists to remove, and this is measured on the repo's
  history rather than argued.** Appending one hypothetical trial to the real 90: a candidate whose
  **maximum** correlation to anything already stored is 0.961 or above costs **+0** effective
  trials; at 0.938 and below it costs **+1**. On the recorded history, **13 of 58 (22%)**
  `price-trend`-legacy trials raised the effective count against **13 of 32 (41%)** in the seven
  newer families — **a breadth trial is 1.9x as likely to raise the bar for every future candidate
  as another variant of the incumbent, and a variant closer than 0.95 to anything already run is
  free.** Stated fairly: the **sign** is statistically correct and unavoidable, since a decorrelated
  candidate genuinely is a new independent shot and a 21st variant is not — that is what the
  correction is *for*. It is the **magnitude** that is mis-calibrated, because the entry above
  prices the whole 90-trial set at 1.6 while a single `rho`-0.78 scout is charged as one full
  independent trial. Carry it as a standing caution when reading any DSR here, never as a reason to
  avoid breadth: `program.md` mandates breadth and its own table already shows the deflator is not
  what was stopping it.

- **[Measured 2026-09-15, nightly] The blend board is priced exhaustively and closed: the best cell
  available anywhere is +0.034 at t = +0.33, with the partner and the weight both chosen ex-post.**
  Fifteen sessions declined the blend one lead at a time; tonight all seven seated family leads were
  priced against the champion from stored series with the weight swept 5–50% and the **best** weight
  reported, which makes every number an optimistic upper bound on any honest a-priori choice. Best
  single leg `pl_maxleg_signal_blend` **+0.0337 (t = +0.33)** at w = 0.40; then
  `lv_illiq_region_wide30` +0.0181; the other five are at or below +0.001, three of them negative.
  Every 2-, 3- and 4-way combination of the top four was priced too: best **+0.0284 (t = +0.29)**,
  falling monotonically in leg count — the 2026-08-25 cross-specification shape, for the same
  reason. Against a resolution floor of 0.076–0.080 and a 0.079 construction NSE, **nothing on the
  board reaches a third of a standard error.** Read this table; do not re-derive it.
  **One dead end closed with it, so it is not rediscovered.** The PC1 decomposition above shows the
  leads are near-uncorrelated once the market is removed (residual median -0.046), which invites the
  thought that the required-gain table uses the wrong correlation. **It does not and must not be
  used**: a blend earns its legs' *total* returns and Memmel's paired SE describes those total
  returns, so removing the market changes what the number describes and not one dollar of what the
  book earns. Raw `rho` is the correct input.

- **[2026-09-15, nightly] A trial was declined on the strength of the night's own measurement, and
  the reasoning is the transferable part.** No candidate was scored: every seated lead was priced
  and none clears a third of a standard error; every extension of every lead sits on the standing
  do-not-extend list; and `price-trend` is under the ⚠ concern that a candidate clearing the gate is
  evidence about the gate. **Block B then supplies the argument the lab has never had in this form:
  a decorrelated candidate costs +1 effective trial and permanently raises the bar for every future
  one, so spending a trial to reach a budget number is not neutral — it is charged to every later
  session.** The budget is a ceiling, not a quota, and `CLAUDE.md` already says a well-documented
  negative result is a success of the system. **The general form: when a session's own measurement
  prices the cost of a trial, that price is part of the decision to spend it.**

- **[Measured 2026-09-16, nightly] The deflator's two inputs really are on different populations,
  the departure is conservative under every parameter-free reading, and the published prescription
  that reverses the sign is disqualified by this repo's own triage rule.** `engine/protocol.py:343`
  supplies the **count** from single-linkage clustering (25 tonight: 24 clusters plus 1 unstored
  trial) while `engine/metrics.py:128` takes the **dispersion** over all 91 raw trial Sharpes.
  `SUMMARY.md` #113 says `V[{SR_k}]` must be taken across cluster-level series when `K` is a cluster
  count. Measured: cluster **means** of raw Sharpes give var ratio **0.851**, **equal-weight**
  cluster series **0.891** — both below the engine, so the engine's mismatch makes the bar *harder*,
  worth **+0.006 DSR** on the champion (0.9537 live against 0.9593). The **minimum-variance**
  aggregate the source prescribes reads **1.405**, the other way. **It flips for a reason that
  indicts the prescription, not the engine**: the 45-member cluster's members run daily Sharpe
  0.0405-0.0774 and its equal-weight aggregate 0.0672, but its minimum-variance aggregate is
  **-0.00007** — handed 45 books correlated at ~0.95 the optimiser returns a **gross-leverage-22.9**
  long-short position (weights -2.46 to +2.24) that cancels the signal to zero. `SUMMARY.md` #1's
  parameter-count triage rule calls this before any code is written. **General form, and it is the
  part to carry: when a source prescribes an aggregate, check what the aggregate estimates before
  believing what it measures — a "better" cluster representative that estimates an n x n covariance
  on near-collinear members is an outlier generator, and dispersion computed over outliers is not
  dispersion.** Not an engine issue: `metrics.py:122-125` documents the choice and the code matches it.

- **[Measured 2026-09-16, nightly] Seven effective-trial-count estimators span a factor of 25 on
  this repo's own matrix, the two clustering members fail OPPOSITE controls, and the headline 1.56
  cannot tell the lab's history from a synthetic one-factor null.** On the 90 stored validation
  series (`T = 1562`, median pairwise `rho` 0.784): participation **1.56**, ONC **2.00**, Galwey
  **10.87**, Li-Ji **14.00**, engine single linkage **24.00**, Cheverud-Nyholt **33.49**, Gao
  **39.00**. **No estimator was adopted and the non-adoption was pre-committed before the table
  existed** — picking the convenient member of a family that agrees only at the two anchors is this
  repo's own specification search aimed at its own gate. Three readings worth keeping. *(a)* **ONC is
  disqualified on the i.i.d. control**, reading **49 of 90** on genuinely independent series — second
  estimator caught by that control after Kaiser, so its reading on the real matrix is not
  interpreted. *(b)* **The clustering family closes, but not the way `SUMMARY.md` #112 expected**:
  single linkage reads 90 on a one-factor null at `rho = 0.80` (blind below threshold) and 90 on
  i.i.d. (correct); ONC reads 2 on the one-factor null (correct) and 49 on i.i.d. (structure in pure
  noise). **Complementary failure modes, so no member is safe on both anchors** — Halle et al.'s
  head-to-head conclusion reproduced on a different family and on this repo's material. *(c)* **The
  participation ratio reads 1.56 on the real matrix and 1.59 on the one-factor null**, so the number
  is close to a restatement of the long-only gross <= 1.0 constraint and says little about the search;
  quote the PC1-removed 4.12 instead. **A low effective-`N` reading still licenses nothing, now for a
  third independent reason: the "structural number" is not a number but a range straddling the
  engine's 24 on both sides.**

- **[Measured 2026-09-16, nightly] Lo-MacKinlay non-trading is rejected at its signature moment on
  every partition of this universe, including two where no session offset can exist — so the
  regional lead-lag pattern is still the calendar, but i.i.d. censoring is not its generator, and
  `lead-lag-spillover`'s regional half closes on a rejection.** `SUMMARY.md` #89, the folder's
  highest-ranked unrun item for eight sessions and the only one that could fail. Train split only,
  restriction fitted division-free as `Gamma_n[a,b] = Sigma[a,b] * q_b` (which implies the note's
  ratio form exactly and is strictly more forgiving, so rejection is conservative), each statistic
  reported beside a simulated **no-lag null** as the mandatory rider requires:

      partition                        groups  own rho(1) med  rho<0   R^2(n=1)   null median     pct    |z|>3
      A regions (mixed sessions)          6        -0.0280      4/6     -0.1885      +0.3029       1.6   23/30
      B nine US SECTOR ETFs (1 session)   9        -0.0403      9/9     +0.2102      +0.4416       8.6   31/72
      C six US broad/bond ETFs (1 sess)   6        -0.0698      5/6     +0.5649      +0.6168      43.0    7/30

  **The model requires POSITIVE own autocorrelation in portfolio returns; 20 of 21 groups are
  negative**, 9 of 9 among US sector ETFs where no time-zone lag is possible, so `p` as the `n`-th
  root of an autocorrelation is not real-valued. The overidentifying fit is **worse than a no-lag
  null** (1.6th and 8.6th percentiles), and partition C's apparently healthy `R^2 = +0.565` sits at
  the 43rd percentile of its own null — **the rider is what stopped that reading from being called a
  pass.** The violating pairs separate cleanly: partition A's are **antisymmetric and
  calendar-aligned** (West leads JP/HK at `z` +14.7 to +27.2, the reverse direction inside noise),
  partition B's are **row-uniform** — a property of the follower alone, which names no direction and
  is exactly the common level 2026-09-06 said to remove first. **Two general forms.** First: *a model
  rejected on the offset-free partition cannot explain the offset-bearing one either* — the control
  that localises a failure is worth more than the failure. Second: *the competing mechanism the
  non-trading model omits is daily bounce, which drives autocorrelation negative while staleness
  drives it positive; on this universe bounce wins at every grouping, so no staleness-based
  construction should be expected to identify anything here.* **No trial follows**: the surviving
  pairs are the West leading JP/HK, and since those markets close ~13 hours earlier the first print
  that can contain a day-`t` US move is the day-`t+1` close — **exactly the bar the engine's 1-day
  execution lag fills at**, so the information is in the price before the book could trade it.
  **[Corrected 2026-10-08, engine maintenance] The last sentence misread the engine.** Under
  v1/v2 a weight decided on row t earned close(t)→close(t+1): the book bought Tokyo *at the
  day-t Tokyo close*, before the US move it conditioned on — so the day-t+1 Tokyo reaction
  WAS credited to it, which is look-ahead, not "information already in the price". A
  synthetic US→Japan rule scores Sharpe +7.6 under that convention and −0.24 with fills at the
  next real print (protocol v3). The family's regional half closed for the wrong reason;
  any v1/v2 result that conditioned non-US names on same-date US data is suspect.

- **[Measured 2026-09-17, nightly] "Blending beats switching" extends from external state
  variables to a component's own past return, and the designed pair is what makes that a
  finding rather than a level.** Every de-risking overlay this lab has refuted timed the book
  on an *external* state variable (trend, vol spike, drawdown depth, SPY regime), which left
  open the one case `research/SUMMARY.md` #114/#115 proposes: timing each component on *its
  own* trailing return, where the literature says a characteristic sort is positively
  autocorrelated. Twelve long-only sleeves (both legs of six pre-registered characteristics —
  trend, 21-day reversal, Amihud `ILLIQ`, Garman-Klass range vol, volume shock, dollar-volume
  rank; top 20 each, monthly), held always (#93) against held only when their own
  universe-demeaned trailing 12-month return was positive (#92), bit-identical at every other
  node:

      book                              train screen (gross)   validation (net, engine)
      untimed, all twelve               +18.13%/yr  Sh 1.109        0.867
      TIMED on own demeaned trailing    +19.68%/yr  Sh 1.180        0.755
      paired difference                 +1.55%/yr   t = +2.25      -0.112, t = -1.58/-1.74

  **The train screen was as clean as this lab knows how to make one and it still did not
  transfer.** A hash placebo matched to the same 0.521 hold rate landed at -0.00%/yr and the
  observed gain sat at the **100th percentile of 40 independent placebo draws** (mean +0.07,
  sd 0.49); the sign survived **all six** leave-one-characteristic-out drops (+0.99 to +1.96,
  t = +1.38 to +2.98), which is the selection the published reexamination's "a quarter of
  factors carry all of it" complaint is about; and the pre-registered un-demeaned control
  read **below** the untimed book (Sh 1.047), exactly as #114 predicts, so the load-bearing
  step was doing its job. **Fourth consecutive instance of the 2026-08-30 reading that
  outside `price-trend` a train advantage anti-predicts a validation advantage — and the
  cleanest member of that record, not the weakest.**
  **The cost channel is ruled out, which is rare here.** The timing rule costs 1.5x of extra
  annual turnover (6.2x against 4.7x), ~0.23%/yr at this repo's constant, against a 2.10pp
  gap in annual return: **cost explains 11%**. Four consecutive trials had previously found
  turnover dominating every mechanism comparison outside the incumbent's family; this one is
  the exception and the year decomposition says why. The deficit is **2021/2022/2023**
  (+14.2/-17.1/+27.2 against the control's +20.9/-13.3/+30.1) with 2018-2020 near ties — the
  rotation-year signature, arriving on a rule that *switches* rather than one that blurs.
  A twelve-month sign rule re-arms after the turn it needed to see.
  **Two riders.** The published reexamination's central result (timing does not beat
  buy-and-hold of the same factors, on mean or Sharpe, in either of two samples) **reproduces
  here**, and it was re-measured rather than imported — the train screen disagreed with it and
  the validation split did not. And the always-on control at **0.867** is now the second-best
  non-`price-trend` result the lab has recorded, on a book that reads six characteristics and
  times none of them.

- **[Measured 2026-09-17, nightly] The closed-form paired SE transfers outside `price-trend`,
  measured for the first time on a family it was not fitted in.** `SE ~ 0.568*sqrt(1-rho)`
  was calibrated on the four-horizon momentum family and `learnings.md` claimed it transfers
  because it is a property of the 1,562-day window rather than of the construction. On
  tonight's `portfolio-learning` pair (`rho` 0.9843) it reads **0.071** against a paired
  stationary-block bootstrap's **0.065** — the same close agreement recorded inside
  `price-trend`. The claim is now tested rather than asserted. Keep using it as the pre-trial
  screen in any family, and keep carrying it as a **floor** rather than a significance test.

- **[Measured 2026-09-17, nightly] `beta-minus` is the volatility level wearing a risk label
  on this universe, the identity that predicts it is confirmed term by term, and
  `research/SUMMARY.md` #117's own closure condition is met — so the downside-comovement axis
  closes without a trial.** #116 files the raw `beta-minus` sort as an anti-candidate on the
  strength of a replication that reads its high-minus-low spread negative in all eight
  specifications, and #117 says the identity `beta- = rho- * sigma-_i / sigma-_m` names the
  reason: the sort mixes the priced downside **correlation** with the asset's own downside
  **volatility**. Both halves measured on train against the equal-weighted universe (never a
  US index, per #117's non-optional rider), 252-day window:

      statistic     mean spearman to 252d vol   top-15 overlap with the vol sort
      beta-                  +0.603                        0.655
      rho-                   -0.016                        0.310

  **The volatility term is essentially the whole of `beta-` here.** Its train profile is
  +5.23%/yr (t = +2.04) over ranks 1-15 long-high, against the plain 252-day volatility level
  sort's **+11.42%/yr (t = +3.84)** on the same grid — `beta-` is a *diluted* version of the
  level sort, at 0.655 name overlap. Note the sign: the replication finds high-`beta-`
  **losing**, this universe finds it winning, and the identity explains the flip without
  amendment, because a current-constituents universe is where the high-volatility names are
  the survivors (the +19.4%/yr high-minus-low vol spread already on record).
  **`rho-`, the term with the volatility divided out, is flat.** Unconditionally its profile
  is non-monotone and asymmetric (long-high ranks 1-15 -3.24%/yr t = -2.97, long-low ranks
  1-15 -0.71%/yr t = -0.38, i.e. the two sides do not mirror), and **inside a single trailing
  volatility tercile — the control this family has now failed ten times — it collapses to
  -1.54%/yr (t = -0.98) against a placebo at -1.23%/yr (t = -0.93) on the identical
  restriction.** That is #117's stated closure condition in the form this universe can
  deliver it: the confound explanation holds, and the family closes on evidence.
  **Free diagnostic nobody had run, reported whatever the screen said:** the champion's own
  `beta- - beta` is **-0.101** and `beta+ - beta-` is **-0.054** against the equal-weighted
  universe. The incumbent is **not** loaded on downside comovement; if anything its beta falls
  slightly on down days. So this was never a diversification opportunity for the seat either.

- **[Measured 2026-09-17, nightly] Coskewness is a null on this universe in every subperiod,
  its theory-pinned sign is absent, its pre-registered directional falsifier failed, and the
  incumbent turns out not to be short systematic skewness — which retires the scoreboard
  worry `SUMMARY.md` #118 attaches to it.** All four knobs were pre-registered before
  measurement because the source's own authors report the estimate moving by a factor of two
  across that grid: `beta_SKD = E[eps_i*eps_M^2]/sqrt(E[eps_i^2]*E[eps_M^2])` from **60
  monthly** returns (never daily returns inside one month, which is the specification the
  standard replication reads as a null), **30/70** breakpoints, **equal** weighting,
  missing-value limit **12**. The theory pins the sign: the most-negative-coskewness third
  must be *paid*, so its excess must be positive.

      most-negative third   1968+ -1.82%/yr (t=-1.40)   1998+ -2.64 (t=-1.70)   2008+ -1.87 (t=-1.21)
      most-positive third   1968+ +0.19%/yr (t=+0.16)   placebo bottom third -0.02 (t=-0.02)

  **Wrong sign in every subperiod, significant in none**, and the marginal rank profile is
  flatter than its own placebo (live |t| <= 0.76 across four slices; placebo reaches 1.56).
  Inside the middle volatility tercile it reads +0.44%/yr (t = +0.28) against the placebo's
  +0.61%/yr (t = +0.53) — the live score weaker than noise. The early-sample power caveat does
  **not** rescue it: scoreable names run 11 in the 1960s but **131.8 in the 2010s**, and the
  modern, well-populated subsample is where the point estimate is *most* negative.
  **The pre-registered directional falsifier failed and is reported as one.**
  Jensen-Kelly-Pedersen find the effect in developed-ex-US and marginally at best in the US,
  so the call written down before the run was "stronger outside the US names". Observed: US
  **-1.49%/yr (t = -1.02)**, non-US **-1.04%/yr (t = -0.59)** — same sign, non-US *weaker*.
  **And the free diagnostic that was to come first did come first, and it changes what #118's
  second half licenses.** The champion's realised coskewness against the equal-weighted
  universe is **+0.0018**, i.e. zero, and its own return skew is **-0.254 against the
  universe's -0.754** — the incumbent is materially *less* negatively skewed than the market
  it trades. Harvey-Siddique's warning that a high Sharpe on a negatively skewed book is
  partly compensation rather than skill therefore **does not bite on this champion**; on this
  universe it bites on the equal-weighted benchmark instead. That is worth carrying, and it
  licenses no change to any frozen threshold, exactly as #118 says.

- **[2026-09-17, nightly] Two new legs priced against the seat on the standing rule, both
  negative at every weight, so no blend candidate follows.** `pl_factor_momentum_untimed`
  (own Sharpe 0.867, `rho` 0.8148, vol ratio `k` 0.761) blends at **-0.005 / -0.013 / -0.024 /
  -0.040** at 10/20/30/40%, and `pl_factor_momentum_timed` (0.755, `rho` 0.8469) at
  **-0.016 / -0.036 / -0.060 / -0.088**. The solved break-even leg Sharpe at 20% weight is
  **0.943** and **0.975** respectively, so the better of the two is **0.076 short** — the
  closest any leg has come, and still short, and still an order of magnitude below the
  1.34-1.42 that would make a 20% blend *resolvable* rather than merely positive. Recorded so
  the next session does not re-derive it: the 2026-09-15 blend board is unchanged in its
  conclusion and now covers two more legs.

- **[Measured 2026-09-18, nightly] The incumbent's entire advantage over an equal-weight book is
  earned OVERNIGHT and it loses money intraday — but read the controls first, because a book
  reading no market data also earns more at night on this universe.** A daily close-to-close
  return factors exactly into a close→open and an open→close leg, and `research/SUMMARY.md` #119
  asked where the champion's premium accrues. Holdings-only, imputed decomposition
  (`r_day = close/open − 1`, night backed out of the adjusted close-to-close return), volume panel
  as the non-trading mask:

      split        book                       night %/yr   day %/yr   night−day     t
      train        champion (K=6)               +15.22      +3.74       +11.48     +4.73
      train        [ctl] equal-weight universe  +10.70      +6.70        +4.00     +2.21
      train        [ctl] placebo hash top-20    +10.45      +6.87        +3.57     +1.87
      validation   champion                     +25.44      +0.85       +24.58     +2.77
      validation   [ctl] equal-weight universe   +9.08      +3.04        +6.04     +1.10

  **Most of the champion's raw split is a universe-level fact, not its own** — the placebo gets
  +3.57. What is its own is the excess over equal weight, and that is the finding: **+9.16%/yr
  overnight (t = +5.24) against −1.75%/yr intraday on train, and +16.36 (t = +4.96) against −2.18
  on validation.** Two riders. The identity `(1+night)(1+day) = 1+r_cc` holds to 2.2e-16 **by
  construction** and is a tautology of the imputation, not a passing check — the real precondition
  is that `close/open − 1` looks like a daily return (median |.| 0.0069, pooled mean +1.90 bps,
  1st/99th −4.50%/+4.80%), which it does. And **none of this is tradeable as stated**: the engine
  holds close-to-close and collects the sum, and the authors' own advice to a long-horizon investor
  is order timing, which this lab cannot do.

- **[Measured 2026-09-18, nightly] Where a book's PREMIUM accrues and which component its SCORE
  should be measured on are different questions, and on this universe the answers are opposite.**
  The Lou-Polk-Skouras map — every past-return strategy earns overnight, everything else intraday —
  was pre-registered as five calls on this repo's own seated scores and came back **4 of 5 on
  validation, 3 of 5 on train, placebo flat on both**. It holds where it matters: momentum,
  reversal and the seasonal score all land overnight (champion +16.36 night / −2.18 day on
  validation), while **region-relative `ILLIQ` lands intraday on both splits** and is the only live
  row with a positive day-leg `t`. The pre-registered refutation condition was a conjunction
  (`ILLIQ` *and* GK volatility both overnight) and was **not met**, so the map stands.
  **Then the mirror measurement contradicts the natural reading of it.** Measured as a *score*,
  21-day reversal's content sits entirely in the **intraday** leg (IC +0.0123, t = +1.01,
  reproducing the close-to-close reading at `spearman` 0.684) while the **overnight leg is a clean
  zero** (+0.0007, t = +0.06). A book whose premium accrues at night is not a book whose signal is
  measurable at night. **Rule: before computing an existing signal "on the component it lives in",
  say whether you mean the component its return accrues in or the component its cross-sectional
  information sits in — this repo has now measured both and they disagree.** All three arms are
  nulls, so nothing follows as a candidate.
  *One miss worth its post-hoc label:* 21-day Garman-Klass volatility was predicted intraday
  (idiosyncratic-volatility class) and lands **overnight** on both splits (+11.35 / +8.94). The
  likely reason is that the class was assigned wrongly — fifteen screens identify that object here
  as a **current-constituents survivorship artifact**, a level bet on survivors, and there is no
  reason such a bet should obey a clientele decomposition. Offered after the fact, recorded as such.

- **[Measured 2026-09-18, nightly] A signed sort whose BOTH ends beat the pool is a dispersion
  object, and on this universe dispersion is the survivorship artifact wearing yet another
  label — the ninth door onto the same room.** `SUMMARY.md` #120's low-overnight-return tilt has a
  real top band at the horizon it is held (forward 12 months, +3.96%/yr at t = +3.67 over ranks
  1-10, marginal slices flat after) — and its **bottom band earns +8.28%/yr (t = +5.75)**, which
  inverts the source's own identifying claim that the long leg carries the effect alone. Both ends
  positive is a U-shape. `spearman(mean |overnight|, 252d realized vol) = +0.706`, and the plain
  |overnight| sort's top-10 earns **+9.75%/yr (t = +5.87)**, larger than anything the signed score
  produces. Inside volatility terciles the source's sign returns on **both** sides in the low and
  mid cells (+0.59, +1.24 long-low; −0.37, **−1.47 at t = −2.22** long-high) and only the high-vol
  cell keeps the U-shape, so the signed effect is real, small and vol-conditional while the
  headline is the artifact on top of it. **Operational rule, and it composes with the standing
  `SUMMARY.md` #84 instruction to print the bottom band: when both bands of a signed sort are
  positive, stop and correlate |score| with the volatility level before writing anything — the
  bottom band is not just the other half of the bet, it is the diagnostic.**

- **[Measured 2026-09-18, nightly] A holding period fixes a book's breadth by arithmetic, exactly
  as a long-only affine policy's clip does — check it before choosing a band, because the band may
  not be yours to choose.** A twelve-month hold with monthly formation *is* twelve overlapping
  tranches; there is no version that is not. Measured before the candidate was written, distinct
  names run **28.8 / 49.1 / 65.0 / 78.8** at 1/2/3/4 names per tercile per tranche, against a score
  whose marginal slices go flat after rank ~10 of a ~118-name pool. **Every reachable point is past
  the score's own depth and the tightest is 2.9x past it.** This is the same shape as the
  2026-09-11 affine-breadth floor (where the answer was "about half the pool") and the 2026-09-06
  intersection rule (breadth quadratic in the band): **a construction node other than the band can
  set breadth, and when it does, the depth profile becomes a constraint you have already violated
  rather than a parameter you are setting.** State what sets breadth before writing the file.

- **[Measured 2026-09-18, nightly] The first leg to reach its own solved break-even — 0.002 short —
  and it still buys nothing, which is the cleanest demonstration yet that break-even was never the
  bar.** `lv_overnight_sentiment_reversal` (validation 0.822, `rho` 0.6947, vol ratio `k` 0.724)
  blends into the seat at **+0.0017 / −0.0003 / −0.0073 / −0.0205** at 10/20/30/40%, `|t| <= 0.20`,
  against a solved break-even leg Sharpe at w = 0.20 of **0.824**. Previous closest was 0.076 short
  (`pl_factor_momentum_untimed`, 2026-09-17). A 20% blend sits at `rho` 0.993 to the seat, so the
  resolution floor still demands the leg's own Sharpe at **1.34-1.42**. **The gap between what the
  gate would accept and what the split can resolve is unchanged at roughly a factor of 1.6 in
  required leg Sharpe, and it is now measured at the exact point where the point estimate crosses
  zero.** The 2026-09-15 blend board's conclusion stands and covers one more leg; do not re-derive it.

- **[Measured 2026-09-18, nightly] ⚠ `strategies/lib/sleeve_book.py:41` calls
  `garman_klass_vol` with the wrong arity, and the object it produces is unrelated to the one it
  names. Tenth instance of this repo's oldest habit, and the FIRST in a `strategies/lib/` file the
  lab wrote itself.** The signature is `(open_, high, low, close, window=21)` — five parameters,
  four of them panels — and the call passes `(aux["high"], aux["low"], prices, 21)`, so it binds
  `low = close` and **`close = 21`, the integer**. It does not raise; it returns finite numbers;
  and it rank-correlates **+0.0586** with a correctly-called `garman_klass_vol`. It supplies **two
  of the twelve sleeves** in trials #92/#93 (2026-09-17), so the **0.867 untimed control — the
  second-best non-`price-trend` result on the board — is a book over ten characteristic sleeves
  plus two driven by a mis-specified one, and should be described that way.** That session's
  *conclusion* is untouched: timed-versus-untimed is a designed pair carrying identical sleeves, so
  the contrast differences the error out exactly. **Not fixed, deliberately** — `CLAUDE.md` forbids
  editing an existing `strategies/lib/` file and the reason binds here precisely, since repairing
  it in place would silently change two recorded trials. Any future candidate needing a
  range-volatility characteristic must carry its own corrected call; a human may want to retire the
  file by name.
  **The concrete, transferable coding rule that found it, and that bit this session twice:**
  **`rolling(window).mean()` defaults to `min_periods = window`**, so on any panel with holes — and
  every foreign name here has holiday holes in the un-forward-filled volume panel — it silently
  restricts a score to names with a **complete** trading calendar. That is the `dropna`-cohort
  artifact which cost four trials on the champion's trim, reachable in one line of pandas. It moved
  this session's scoreable train dates from **76 to 226** when fixed. **Set `min_periods`
  explicitly on every rolling window, and print the scoreable-name count per date over time before
  believing any screen** — a bimodal count (here 33 against 113) is the signature.

- **[Measured 2026-09-19, nightly] The reference-point vein closes on three pre-registered readings
  and zero trials, and the general lesson is about identification rather than about overhangs: a
  construction argument that identifies one arm of a two-armed score says nothing about the other
  arm, and the other arm can be the larger one.** `research/SUMMARY.md` #123–#126 supplied
  Grinblatt–Han's capital gains overhang `g = (P − R)/P` with `R` a turnover-weighted average of past
  prices, An's `VSP = Gain − 0.2·Loss`, and Riley et al.'s claim that the purchase price is not
  special. The folder ranked #124 as the first challenger-shaped object it had supplied in a session,
  **because `−0.2·Loss` is anti-momentum by construction and therefore cannot be trend in costume.**
  That is true of the loss arm and it was never a claim about the gain arm: measured here,
  `spearman(Gain, 12-1 momentum) = +0.676` against `spearman(−Loss, 12-1) = −0.507`, and the **gain
  arm carries the larger band excess** (+5.55 at t = +2.27 against +4.38 at t = +1.36). **The
  identification covered the half that was not the problem.** Generalise it as a checklist item:
  when a score is a signed combination of two arms, run the trend/artifact screen on **each arm
  separately** — an argument that one arm is orthogonal by construction is not an argument about
  their sum.
  **Three readings, each with its rule fixed before the number.** *(a)* **The volume weighting is
  nearly inert.** The turnover-weighted `g` against the identical formula with `V_t` held constant —
  which collapses exactly to a fixed-decay EWMA of past prices, i.e. a distributed lag of returns and
  nothing else — reads `spearman` **0.9773** and top-20 overlap **0.919** against a pre-registered
  kill line of 0.98/0.95. Live by the rule, honoured, and **two points of rank correlation is the
  whole of what turnover buys on this universe**. On the *magnitude* object it buys nothing at all:
  `|g|` turnover-weighted against `|g|` constant-`V` is `spearman` **0.9631** at 0.892 overlap, with
  the constant version scoring slightly *better* (+19.22 against +17.10 on ranks 1-10). *(b)* **An's
  V is present and its identifying asymmetry is absent.** The mechanism predicts both arms positive
  with the gain arm steeper by 3–6x; observed both positive at a ratio of **1.27** (1.12 on the top
  slice), inside the 0.5–2.0 window pre-registered as the artifact condition, with the `−Loss` arm
  going **negative in the low-volatility tercile**. *(c)* **Raw `VSP`'s entire tail excess is
  momentum plus the volatility level.** Residualising on rank(12−1) and rank(252d vol) — two
  regressors, pre-committed before any number, chosen over the source's six on the parameter-count
  triage rule — carries **R² = 0.562** and takes the top-15 excess from **+12.74%/yr (t = +3.57) to
  +0.71 (t = +0.43)** with the residual **placebo above it at +1.54**, while the book's
  trailing-volatility percentile falls **0.733 → 0.510**. By the house rule that only an ordered
  shape with a flat placebo licenses a band, **no band could be set and there was no candidate to
  write**; the trial was allotted and was not spent.
  **Two riders worth more than the closure.** `RefMax` — the one genuinely decorrelated member at
  `spearman` 0.60 to both others and 0.43 to momentum — is **dead and wrong-signed** (marginal slices
  −3.14 / −1.69 / −4.48 / +0.95, `spearman` to the volatility level **−0.535**, book volatility
  percentile 0.322), which closes `SUMMARY.md` #126's `CGOCom1` branch for free and replicates Riley
  et al.'s "the purchase price is not special" in the direction that kills the vein rather than the
  one that broadens it. And the residual was **not** a degenerate object — dispersion printed before
  the conclusion, per the rule the SUV episode bought: 44% of the score's rank variance survives the
  two regressors and predicts nothing.

- **[Measured 2026-09-19, nightly] To find out whether a time-varying weighting scheme does anything,
  replace its weights with NOISE OF THE SAME MEAN — if the noise reproduces the constant-weight
  object, then whatever separation the real weights produce is their systematic component and not
  estimation error.** Tonight's placebo was a hash-derived pseudo-turnover reading no market data,
  substituted into the overhang's decay weights. It reproduces the **constant-`V`** ranking at
  `spearman` **0.9999** and top-20 overlap **0.996**, because 1,260 independent draws around `v̄`
  average back to the constant — so the 0.977 that real volume buys is autocorrelated volume
  structure, not noise injected into the weights. **This is the first placebo in this repo built to
  calibrate a *weighting scheme* rather than a *score*,** and it is cheap and general: any
  construction here with a time-varying kernel (the tranche overlap, the horizon bracket, any
  EWMA-with-a-state decay) can be screened the same way before its kernel is credited. Note which
  direction it runs — a weight placebo that *fails* to separate is what licenses reading the real
  separation as content; the usual score placebo is read the opposite way. **Say which kind of
  placebo you have run before quoting it.**

- **[Measured 2026-09-20, nightly] The salience vein closes on five pre-registered readings and zero
  trials, and it is the FIRST behavioural score here to close as a clean null rather than as the
  volatility level in costume — which means the lab's standing screen was not the thing that killed
  it.** `research/SUMMARY.md` #127–#130 supplied Cosemans–Frehen's `ST` — rank a month's daily
  returns by `σ(r, r̄) = |r − r̄|/(|r| + |r̄| + 0.1)`, weight `∝ 0.7^k`, subtract the plain mean —
  with laboratory-calibrated constants that **fit nothing**, the best grade available under the
  parameter-count triage. Five readings: the context ablation is **LIVE** (a-vs-c `spearman`
  **0.7677**, bottom-20 overlap 0.740, against a 0.95/0.90 kill line); the open-to-open falsifier
  **fails in the "neither" branch** (close-to-close IC **+0.0075 at t = +0.99**, open-to-open
  **+0.0080 at t = +1.03**, paired difference t = −0.09, and the predicted sign was **negative**);
  the ETF-level version is the only place the sign appears (**IC −0.0177, t = −1.02**) and is not
  distinguishable from zero; the depth profile **alternates sign with no significant slice while the
  placebo's largest slice (t = −2.12) beats anything the score produces**; and the two-regressor
  residualisation carries **R² = 0.170**, *lower* than the overhang score's 0.562.
  **The transferable half is the shape of the closure, not the score.** The previous five
  behavioural scores — 52-week-high proximity, information discreteness, overnight sentiment,
  `VSP`/overhang, and by construction `ST` — were all expected to reduce to momentum plus the
  volatility level, and four did. This one **does not**: its context genuinely moves the ranking, it
  loads on the volatility level only moderately (`spearman(|ST|, 252d vol) = +0.518`), and its
  residual R² is the lowest of the group. It still predicts nothing. **A score can fail this lab's
  confound screen and still be empty, and a score can pass it and still be empty — "not an artifact"
  was never the same claim as "informative", and this is the first object here that separates them.**
  Carry it as a reading rule: when an ablation says LIVE, that licenses the *next* test, never the
  band.

- **[Measured 2026-09-20, nightly] A claim about a ranking INSIDE a window is not a claim about the
  cross-sectional score built from that window, and reading them as the same would have retired a
  live instrument tonight.** `SUMMARY.md` #127 states that zeroing the salience context "collapses
  the function to a monotone function of `|r|`", i.e. a pure magnitude ranking — this repo's
  standing confound. Checked at the **score** level it looks false: `spearman(ST_c, −mean|r|)` is
  only **−0.164**. Checked at the **day** level, where the claim actually lives, it is true and
  consequential: the market context and the zero context pick a **different most-salient day for
  0.598 of names**, and `δ = 0.70` concentrates **0.657 of the kernel's weight on the top three
  days**, so the day-ranking change propagates to the score. Both numbers are right; they are about
  different objects. `ST` is a **difference of two means over the ranked days**, and a monotone day
  ranking does not make a monotone cross-sectional score. **Rule, and it composes with the
  2026-09-19 per-arm rule: before testing a source's claim, say which object the claim quantifies
  over — the within-name ordering, the arm, or the cross-section — and measure it there. Three
  different objects have been confused in this repo in two nights.**

- **[Measured 2026-09-20, nightly] A discriminating test is worth nothing when its BENCHMARK is a
  null, and this is now the second free test the lab ran whose value was destroyed by its control
  rather than by its subject.** The folder recorded a live tension between two Tier-1 JFE papers —
  Cosemans–Frehen devote three tests to showing `ST` is distinct from short-term reversal,
  Cakici–Zaremba's first limitation is that it substantially *is* reversal — and ranked the
  skip-month test as the free discriminator. It is free; it is not a discriminator here. `ST`
  through month `t−1` orders month `t+1` at **IC +0.0038, t = +0.48**, and the plain 21-day reversal
  control against which the whole question is posed is **itself a null on this universe's train
  split (t = +0.82, and wrong-signed for reversal)**. "Is X really Y?" carries no information when
  Y pays nothing. **Rule: before running a test whose output is a comparison to a named alternative,
  measure the alternative FIRST and confirm it is alive on this universe — otherwise the test can
  only return the alternative's own absence wearing the subject's name.** The literature could not
  have supplied this: both papers' samples have a live reversal effect and this universe's ~145
  large global survivors do not.

- **[Measured 2026-09-21, nightly] A better forecast is not a better input once the forecast is
  traded, and on this universe the gap is 27x.** HAR(3), HExp and a centered cross-instrument
  panel were scored against the repo's standing 21-day trailing window by
  Bollerslev–Hood–Huss–Pedersen's realized-utility metric, which uses **no return data at all**
  (132 instruments, 704k scored cells, train only). All three beat the trailing window **gross**
  (+0.096 to +0.126 %/yr), and two accuracy metrics computed independently of the utility rule
  agree — QLIKE 0.406 (HAR) vs 0.449 (trailing), RMSE on log variance 0.874 (panel) vs 0.915. **Net
  of 15 bps/side all three lose**, by −2.45 to −3.38 %/yr at `t` = −5.6 to −8.4, and the pooled
  panel loses on **0 of 132 instruments**. The mechanism is turnover of the implied exposure:
  8.78/yr for the trailing window against 25.8–32.2 for the challengers, so a 3–3.7x turnover
  multiple is charged against a gross edge two orders of magnitude smaller. **The transferable
  rule: score a risk input by what it costs to hold, not by how well it forecasts.** An accuracy
  statistic (QLIKE, RMSE, `R²`) ranks these models in exactly the reverse of the order that
  matters here, and would have licensed a candidate.

- **[Measured 2026-09-21, nightly] Smoothing the exposure is worth ~14x choosing the estimator,
  and this is the first thing to try on any future scaling overlay.** Under Gårleanu–Pedersen
  partial adjustment (trade fraction `φ` toward target daily), realized utility on the *incumbent*
  trailing window rises monotonically **1.659 → 2.522 %/yr as `φ` goes 1 → 0.02 (+0.86)**, while
  the best model-choice margin at any `φ` is **+0.061**. All four models converge as `φ → 0`,
  because heavy smoothing destroys the responsiveness that distinguished them — so the two levers
  are not additive, and the cheap one dominates. Corollary for `learnings.md`'s own standing entry
  that **de-risking overlays on momentum reliably backfire**: all three refuted overlays traded
  their scale at `φ = 1`. That is a shared, measured, and fixable property of the three
  constructions, and it is a different diagnosis from the one the repo has been carrying.
  **CORRECTION [Measured 2026-09-22, nightly]: the corollary in the last three lines is WRONG and
  the standing de-risking entry stands as written.** Re-screened on the champion's own book, train
  only, holdings-only. The overlay does bind here (its 21-day vol is above a 0.15 target on 50.6% of
  train days), but **mean gross exposure is 0.813 at every `φ` from 1.00 to 0.02 — identical to three
  decimals.** `φ` changes the churn, not the exposure path. Smoothing 1 → 0.05 saves **0.45%/yr** of
  cost, about **0.02 of Sharpe**, against a refutation gap of **0.15–0.35**. What the overlay
  actually costs is the **18.7% of average exposure permanently surrendered to cash at 0%** — about
  **4.9%/yr of foregone return, eleven times the saving.** The `φ` result above is real and its 14x
  ratio is real; it is simply an order of magnitude too small to reach a first-order dilution cost.
  **General form, and it is why this correction is worth its space: a ratio between two levers says
  nothing about whether either lever is large enough to matter. Price the dominant lever in the units
  of the thing you are trying to fix before concluding a refutation is reopenable.**

- **[Measured 2026-09-21, nightly] `research/SUMMARY.md`'s "the lab's null is the literature's
  prediction" reconciliation was checked on the source's own instrument and does NOT hold here.**
  The folder argues (2026-09-21) that volatility scaling backfires in this repo because roughly
  half its benefit on risk assets is a short-horizon trend overlay the `price-trend` champion
  already holds, citing Harvey et al. Their instrument is `corr(past 21-day return, 1/σ̂)`, and on
  this universe it reads **+0.057** (20-day half-life) and **+0.008** (90-day), against the folder's
  own `+0.20` threshold — the predicted *sign*, a twentieth of the needed *magnitude*. **Volatility
  scaling is not trend in costume here**, so the trend-overlap cannot be what killed those
  overlays, and the turnover explanation above replaces it. **The general rule this makes twice
  over: when a literature mechanism is offered to explain a lab null, run the source's own
  instrument before adopting the explanation.** An explanation that fits the null without being
  measured is worth less than the null was.

- **[Methodology, 2026-09-21] Fit volatility models in logs, and floor forecasts causally — an
  OLS in raw variance is unusable with any ratio-based metric.** HAR/HExp fitted by OLS on raw
  variance produce negative and near-zero fitted values; the realized-utility metric's `−4%·RV/Ê`
  term is unbounded below, so a 2.4%-of-cells tail drove measured utility to **−29,000 %/yr** on
  the first run and would have read as a spectacular kill for the right reason by accident. Fitting
  in log variance with the `+½σ²` log-to-level correction, and flooring every model identically at
  the 1st percentile of the instrument's own **expanding** `RV` history, fixed it. The general
  habit this belongs to is the one already in this file — check the precondition before believing
  a screen — with a specific addition: **when a metric has an unbounded tail, print its extreme
  quantiles before reading its mean.**

- **[Measured 2026-09-22, nightly] A sign falsifier resolves where a magnitude comparison does not —
  run the reversal, not the extension, when a one-trial improvement needs checking.** Trial #96 added
  a type-demeaned hedgeable-fraction term to the seated `liquidity-volume` lead and gained +0.112.
  Trial #97 reversed that one sign with every other byte identical and **lost 0.217**. Memmel's paired
  SE on all three comparisons: the gain is **t = +0.79** (not resolvable), the mis-signed loss is
  **t = −2.38** (resolvable), the two signs against each other **t = +1.70**. **The only reading that
  clears |t| = 2 is the negative one.** The asymmetry — damage roughly twice the gain — is what you
  get when the correct sign points roughly where the base score already leans while the wrong sign
  fights it, and it means **a conditioning variable's direction is testable on this repo's splits
  even when its contribution is not.** The reversal also kills the dull alternative for free: if a
  second standardized term helped mechanically by spreading ties, the reversed one would have helped
  too; it came in **below the one-term lead it was built from**, so the term is direction, not
  dispersion. Two trials bought a result no number of one-sided comparisons could have delivered.

- **[Measured 2026-09-22, nightly] The ±0.05 construction floor is NOT the error bar on a Sharpe
  difference, and this repo has now made that mistake in writing once.** Trial #96's lesson line was
  first written reading +0.111 against the family's ±0.05 construction noise and calling it "about
  twice that". Memmel's paired SE for that comparison is **0.142**. The construction floor answers
  "how much of a result is the construction rather than the idea" (2026-09-09) — a different question
  from "can this split resolve a difference between two books". **Use `metrics.sharpe_diff_se` for the
  second; it is already in the engine and it is what the holdout veto uses.** The correction is left
  visible in the journal rather than rewritten.

- **[Measured 2026-09-22, nightly] The blend route does not become more resolvable as the leg becomes
  more decorrelated — it moves along a ray.** The 2026-09-15 board is unchanged and was not
  re-derived; the one cell whose input changed tonight was priced from stored series. As the best cell
  goes **+0.018 → +0.034 → +0.059** (ρ 0.715 → 0.732 → 0.708, standalone 0.942 → 1.008 → 1.053), the
  paired SE goes **0.076 → 0.101 → 0.134** and **t barely moves: +0.24 → +0.33 → +0.44.** Memmel's SE
  is dominated by its `(1 − ρ)` term, so a more decorrelated leg widens the error bar on the very
  comparison it was supposed to win. **What the blend route needs is a leg that is decorrelated AND
  much better standalone — not one that is merely more decorrelated.** Tonight's leg nearly doubled
  the best cell on the board and the challenger was still declined at t = +0.44, below the floor, with
  the weight chosen ex-post. This strengthens rather than reopens the board's conclusion.

- **[Measured 2026-09-22, nightly] A pre-registered orthogonality gate is what converts a positive
  result from a suspicion into a finding, and it costs no trial.** `E/Var` (the hedgeable fraction of
  a name's variance against its 4 most-correlated substitutes) was screened on train before any book
  was built, against thresholds fixed in the journal in advance: `|ρ(E/Var, 21d Garman–Klass vol)| =
  0.148` and `|ρ(E/Var, rank 12−1)| = 0.015`, both far under the 0.50 bar; the 250-day realized-vol
  **level** reads 0.238 for contrast. Because those numbers existed first, trial #96's 1.053 means
  what it says instead of being the survivorship artifact in a new costume. This is the difference
  between that entry and `beta-minus` (2026-09-17) and `VSP` (2026-09-19). **Rider, and it is the
  part that generalises: when a new variable passes a precondition by separating two groups sharply,
  that separation is the next confound.** `E/Var` separates ETFs from single names at rank-AUC 0.815 —
  and single names are where survivorship bias is worst — so it must be demeaned **within instrument
  type** before scoring, exactly as `lv_illiq_region_relative` demeans within region.

- **[Measured 2026-09-22, nightly] A de-risking overlay can only be tested where its constraint
  binds; calibrate the target against the book's own volatility before spending a trial on it.**
  Trial #95 put a `min(1, 0.15/σ̂)` overlay on an equal-weight 42-ETF sleeve and the overlay was
  **nearly inert**: mean gross exposure **0.952**, median 0.999, **64% of validation days at full
  exposure**, because a diversified basket's own volatility sits near or below a 0.15 target most of
  the time. The same overlay on the champion's book binds on half of all days at mean exposure 0.813.
  A trial spent on the smoothing of a scale that never moves measures nothing about the smoothing.

- **[2026-09-22, nightly] The survivorship artifact predicts the same sign in BOTH bands, which is
  what makes an ordered test worth more than a stronger one.** `SUMMARY.md` #136's falsifier ran the
  Stambaugh–Yu–Yuan sign flip on train: high-minus-low idiosyncratic volatility, forward 21 days,
  within each half of a 12−1 mispricing split. **Overpriced (losers) +0.646% (t = +1.94), underpriced
  (winners) +1.486% (t = +4.60) — both POSITIVE.** SYY require the overpriced band to be negative. The
  vein closes for zero trials and anti-candidate #138 is now measured rather than argued. **The
  magnitude ordering came out in SYY's direction and identifies nothing**, because the artifact is
  unbounded in strength and can produce any magnitude ordering — which is precisely why the sign, not
  the gap, was pre-registered. Do not let a later session read the gap as support.

- **[Measured 2026-09-23, nightly] A book can be de-risked by choosing names that REPLICATE EACH
  OTHER LESS, and that lever is neither de-concentration nor breadth — the two this repo has
  priced. First construction here to cut book volatility without cutting exposure.** Trial #98
  added a type-demeaned hedgeable fraction `−E/Var` to the seated champion's per-leg score, every
  other node byte-identical, and **promoted: validation 1.120 → 1.269, train 0.970 → 1.073,
  holdout 1.393 → 1.411**, validation maxDD −27.8% → **−22.8%**, turnover 3.11x → 3.01x.
  Holdings-only, 75 sampled validation dates, 252-day trailing covariance:

      book                            positions   HHI      eff risk bets   mean pairwise corr   ex-ante vol
      mom_zscore_overlap6_hzn_avg4      62.3     0.0614        8.43              0.242             0.220
      pt_mom_evar_arbrisk               48.0     0.0618        8.45              0.174             0.171

  **23% fewer names at bit-equal HHI (+0.7%) and bit-equal effective risk bets (+0.2%), and 28%
  less co-movement.** The de-concentration price (~0.05 Sharpe per 30% of HHI) is not engaged at
  all — the dial did not move. The mechanism is definitional rather than estimated: `E/Var` is
  the share of a name's variance its four closest substitutes span, so ranking it downward
  selects names the rest of the universe cannot replicate. Note what this is **not**: it is not
  an exposure overlay (the three refuted de-risking overlays all worked on scale, and 2026-09-22
  priced their real cost at 18.7% of exposure surrendered to cash); it is a **membership**
  change, and it is the first de-risking mechanism to survive here.
  **The hypothesis was right about the variable and wrong about the channel, and saying so is the
  point.** The pre-registration argued a *mean* channel (continuation persists where arbitrage is
  risky) and pre-registered "a small move the split cannot resolve". The book earns **less than
  the incumbent in every one of the six validation years** (2020 +112.8% against +126.9%):
  ann_ret 25.65% → 23.79% while ann_vol 22.71% → 18.12%. **Every basis point is denominator.**
  **Rider that must travel with this entry.** `research/SUMMARY.md` #142 — written the same
  morning — forbids building for the variance channel and expecting this gate to reward it. This
  candidate was aimed at the mean channel and won on the variance channel by accident, so it is a
  lucky instance of the forbidden shape, **not a refutation of it**. The durable reading stays
  the folder's: the statistically detectable channel and the scored channel are different
  channels, and here they happened to agree. Do not aim at variance on the strength of this.

- **[Measured 2026-09-23, nightly] The risk-contribution count records a third miss and this one
  names its blind spot exactly: it measures how risk is DIVIDED, never how much there is.**
  Effective risk bets moved **8.43 → 8.45** across #98, predicting **+0.01pp** of drawdown at the
  re-fitted K=6 slope; observed **+5.0pp** (−27.8% → −22.8%), four times the ±1.2pp
  unfalsifiability floor, so this is a real miss and not scatter. The shape is structural: the
  statistic is a Herfindahl over **normalised** risk shares, hence scale-free in the correlation
  **level** — a uniform fall in pairwise correlation cuts total variance without redistributing
  risk shares at all. Third recorded blind spot, and it composes with the two already on file
  (exposure scalars; formation-date diversity), which have the same root — the statistic reads a
  normalised, single-date weight vector. **Operational rule: print the held set's mean pairwise
  correlation beside effective risk bets on every concentration or drawdown claim from now on.**
  The two answer different questions and #98 is the case that separates them maximally.
  **[RULE SUPERSEDED IN FORM 2026-09-24 — the substance stands, the statistic was underspecified.
  Read the diversification-ratio entry below before applying it.]** The correlation to print is the
  **volatility-weighted** `ρ̄`, not an unweighted mean pairwise correlation (the unweighted version
  does not satisfy the identity and misread a book by 0.12 on its first use), and neither term
  ranks books on its own — `DR = [ρ̄(1−CR)+CR]^(−1/2)` is what combines them.

- **[Measured 2026-09-23, nightly] The ⚠ standing concern acquires its first contrary data point,
  on a candidate designed without reading the holdout table — and one point does not retire a run
  of four.** The ladder, extended:

      #    promotion                          train    validation   holdout
      42   mom_zscore_overlap6_hzn_avg4       0.970      1.120       1.393*
      43   mom_zscore_hzn_avg4_k1             0.935      1.187       0.875
      45   mom_hzn_avg4_k1_cohort_trim        0.942      1.201       0.813
      51   mom_hzn_avg4_nobuffer              0.931      1.229       0.691
      98   pt_mom_evar_arbrisk                1.073      1.269       1.411

  (*#42 re-scored on the 2026-09-23 store, 709 holdout days; its card's 1.292 was scored on 689.)
  **All three columns move up together for the first time since #42**, and the concern's
  signature — validation monotone up, holdout monotone down — is absent. The corroboration runs
  through the column this file already identified as the one that tracks holdout
  (`corr(train, holdout) = +0.887`): train is the best of the magnitude-weighted era.
  **What this does and does not license.** It does **not** retire the concern: four points raised
  it and one contrary point does not undo them, and the two levers that would fix it still live
  in frozen files. It does mean the standing advice — *in this family, a candidate that clears
  the gate is evidence about the gate rather than about the strategy* — now has a counterexample
  and should be quoted with it.
  **And the margin itself is still unresolvable, which is the honest half.** Paired against the
  seat: `rho` **0.9583**, `metrics.sharpe_diff_se` **0.1164** against the closed form's **0.1160**
  (a third confirmation that `SE ≈ 0.568·sqrt(1−rho)` transfers, now on the promotion the lab
  most wanted to believe), `d` **+0.1492**, **t = +1.28** — second-largest promotion `t` ever
  recorded here after the baseline→#32 step's +1.62, and short of both `|t| = 2` and the
  required-gain table's **+0.283** at that `rho`. **A result can be credible on three agreeing
  splits and unresolvable on the one that decides it; those are compatible statements and both
  belong in the record.**

- **[Measured 2026-09-24, nightly] `research/SUMMARY.md` #1's parameter-count triage rule transfers
  outside `price-trend`, its price there is +0.421 of validation Sharpe, and the mechanism is
  CONCENTRATION rather than the scatter the rule is usually paraphrased with.** Trials #99 and #100
  are the same book with one node changed: the Clarke-de Silva-Thorley long-only minimum-variance
  sizing `w_i ∝ (1/σ²_εi)(1 − β_i/β_L)` against **equal weight** over the identical long set
  (measured 52.31 vs 52.33 names — the membership rule is byte-identical and the diagnostic
  confirms it). Validation Sharpe **0.313 → 0.734**; `range-variance`'s lead goes 0.494 → 0.734
  after sixteen sessions of screens. `CLAUDE.md` forbids carrying this file's constants into a new
  family by analogy, and this is the re-measurement it asks for: the rule holds, with a **larger**
  gap than any reading of it inside the incumbent's family. **What is new is the failure mode.**
  Holdings only, 75 sampled validation dates, 252-day trailing covariance:

      book                            n      HHI     eff risk bets   rho_bar(volwtd)   CR       DR      ex-ante vol
      rv_minvar_closedform  (#99)   52.31   0.1926       9.40            0.2960       0.0669   1.7952     0.0334
      rv_minvar_equalweight (#100)  52.33   0.0269      42.25            0.1718       0.0320   2.3042     0.0888

  `1/σ²_ε` sizing raises **HHI 7.2x** and cuts **effective risk bets 4.5x** on the same names. The
  estimation error is not noise around a sensible weight vector; it is weight piled onto the few
  names whose residual-variance estimate came out smallest, so the **de-concentration price is the
  right lens on any estimated weighting scheme**, not a separate consideration from the triage rule.
  Do not read #99's −10.4% drawdown as safety bought at equal return: ann_ret is +1.1% vs +8.1%.

- **[Measured 2026-09-24, nightly] The diversification-ratio identity reconciles exactly, it sees
  the promotion the risk-bet count missed, and it replaces a rule this file wrote one day earlier.**
  `DR(w) = Σw_iσ_i/σ(w)` decomposes **exactly** into `[ρ̄(1−CR)+CR]^(−1/2)` with `ρ̄` the
  volatility-weighted average pairwise correlation of the holdings and `CR` a Herfindahl on risk
  contributions. Measured on four books, 75 sampled validation dates: `max |DR_identity −
  DR_direct| = 4.44e-16`. Three durable readings.
  **(i) It captures #98.** Across the #42 → #98 promotion effective risk bets moved 8.40 → 8.55
  (+1.8%) while `DR` moved 1.726 → **2.032 (+17.7%)**. The count is the `CR` half alone and `CR`
  barely moved (0.1009 → 0.1045); `ρ̄` is what moved (0.2761 → 0.1719).
  **(ii) The weighting is load-bearing and its cost is measured.** For #99 the unweighted mean
  pairwise correlation reads 0.1771 against the weighted **0.2960** — reading the unweighted number
  would have called the highest-co-movement book of four a low-co-movement book.
  **(iii) Neither term ranks books alone.** #100 and the seat have bit-equal `ρ̄` (0.1718/0.1719)
  and are not remotely the same book: `DR` 2.304 vs 2.032 on `CR` 0.0320 vs 0.1045.
  **Operational rule, superseding the 2026-09-23 wording: report `DR` with `ρ̄` and `CR` beside it
  on every concentration or drawdown claim.** And carry the caution the table already supplies:
  `DR` is scale-free in the volatility **level** exactly as the risk-bet count is scale-free in the
  correlation level — #99 has the second-lowest `DR` and by far the best drawdown — so `DR` is a
  composition descriptor and has **not** been shown to predict drawdown. Do not let it acquire that
  status by repetition the way the risk-bet count did over three misses.

- **[Measured 2026-09-24, nightly] The seated `E/Var` term and a direct market-correlation score
  are ONE object at different locality, locality is a single monotone dial, and it is what keeps the
  seat out of a family this repo has refused.** `research/SUMMARY.md` #145 added a third
  orthogonality gate — `|ρ(score, β̂)|` against the standing 0.50 bar — on the argument that
  `β = ρσ/σ_m`, so a co-movement score can pass the volatility gate while being a **low-beta bet**.
  216 train month-ends, type-demeaned scores throughout:

      K in the substitute basket    1      2      4(SEAT)   8      16     32     64    all
      |rho(score, beta-hat)|      0.379  0.380   0.395   0.485  0.557  0.608  0.635  0.660
      |rho(score, vol level)|     0.157  0.146   0.141   0.134  0.133  0.147  0.164  0.153
      rho(score, K=4 score)       0.922  0.968   1.000   0.934  0.863  0.800  0.715  0.675

  **Monotone, crossing the 0.50 bar between `K = 8` and `K = 16`, and converging at the global limit
  to 0.660 — which is the standalone market-correlation score's 0.675 to within 0.015.** The
  volatility gate never moves at any `K`, so locality is the only thing changing. Consequences:
  the direct co-movement book (`SUMMARY.md` #146) **closes for zero trials**; the seat passes a gate
  that did not exist when it was seated (0.395) while its apparent successor fails it (0.675); and
  `spearman(mc, −E/Var) = +0.629` says the two are relatives sharing ~40% of rank variance, not the
  same variable. **The general form: when two scores differ by a neighbourhood size, measure the
  gate along that dial before treating them as separate ideas — one of them may be the other's
  limit.** **Anti-candidate that must travel with this entry: no `K` may be chosen off this curve.**
  An eight-name basket looks like free margin under the beta gate; it is a champion parameter
  selected on a screen, and `K = 4` was fixed before any of these numbers existed.

- **[Measured 2026-09-24, nightly] `liquidity-volume` is closed on the mean channel by a direct
  measurement, and the `δ` half of a spanning test needs `K ≥ 2` or it is a volatility-level
  comparison in disguise.** `SUMMARY.md` #139's step-down decomposition, `K = 1` (champion),
  `N = 1` (`lv_illiq_evar_riskcost`), train only, T = 14,261, `ρ = +0.509`.
  **`F₁` does not reject and is nowhere near it**: 0.346, p = 0.557 (0.045, p = 0.831 after the
  elliptical correction at `κ̂ = 6.63`); at the **optimal** weight chosen with 56 years of hindsight
  the lead moves the tangency Sharpe **1.0727 → 1.0755, +0.0028**, and the appraisal ratio is
  **+0.078** annualised. That is `SUMMARY.md` #140(a) holding exactly — a leg with no alpha moves
  the noncentrality not at all however decorrelated it is — and it means six declined blends across
  six sessions were declining a leg with nothing additive to give. **`F₂` rejects at p ≈ 0 and the
  rejection is degenerate**: with one benchmark asset the benchmark's global minimum variance *is*
  its own variance, so the test asks only whether the test asset is less volatile (9.03% vs
  17.55%); the GMV puts **99.6%** of its weight on the lead and that book earns train Sharpe 0.619
  against the champion's 1.073. Both solutions are long-only feasible, so this is not an
  attainability objection — the "variance channel" here is *hold the lower-volatility book*, and on
  this universe the volatility level is the survivorship artifact. **Never read a `K = 1` spanning
  `δ` as evidence about diversification.**

- **[2026-09-24, nightly] Two free rules of the kind that remove a trial from a plan before it is
  written.** Both were used tonight and both generalise past their vein.
  **(i) A bias in a LEVEL need not survive into a RANK, and this repo scores ranks.** `SUMMARY.md`
  #143's non-synchronous-close objection to every correlation the lab computes is real in the level
  — recomputing `E/Var` from overlapping 3-day log returns raises it in **all 15 regions without
  exception** (mean +0.030, largest HK/AU/DK/NL/UK, US second-smallest) — and **invisible in the
  rank**: cross-sectional `spearman(1d, 3d) = 0.955` mean, 1 of 216 dates below 0.90. The objection
  is retired for the scores and **still owed to any correlation LEVEL the lab prints** (a `ρ̄`, a
  `DR`, a covariance figure), which should be assumed biased low by ~0.03 of `E/Var` units and more
  outside the US. The calendar route itself stays closed: `learnings.md` 2026-09-16 rejects
  non-trading at its signature moment and the surviving West→JP/HK pairs are already filled by the
  engine's 1-day execution lag.
  **(ii) A THRESHOLD on a variable IS a rank slice on that variable — check the algebra before
  building the rank-slice control.** The minimum-variance long set is `{i : β̂_i < β_L}`, so a
  same-sized bottom-`k`-by-`β̂` control is byte-identical rather than merely similar, and the trial
  was cancelled on paper. What that leaves is the honest description of trial #100: **equal-weight
  the low-beta ~37% of the universe**, with Clarke-de Silva-Thorley contributing only *where the
  cutoff falls* from a parameter-free fixed point. It also falsifies the source's own composition
  prediction — CdST say the threshold sits inside the **lowest-beta quintile**; measured here it
  sits at the **36.4th percentile on validation and 41.7th on train**, so the book holds 37–43% of
  available names rather than under 20%. The likely cause is this universe: 42 of ~140 instruments
  are ETFs and an ETF is a positive linear combination of names already in the pool, which
  compresses the low-beta tail the derivation assumes is sparse. **Corollary for the leaderboard:
  `range-variance`'s lead is now held by a book that is arguably not a `range-variance` object at
  all; the family's genuine content (range volatility, HAR-RV, vol-of-vol, dispersion) is still at
  0.494 after fifteen screens, and the standing recommendation to amend or retire it is unchanged
  in substance.**

- **[Measured 2026-09-25, nightly] A conditioning test can CONFIRM an ordering and KILL its
  explanation in the same table, and those are two different results.** `SUMMARY.md` #148 proposed
  that this file's 2026-08-30 refutation of residual reversal — residualising made 5-day reversal
  monotonically worse here, against two Tier-B sources finding the opposite — was the volatility
  survivorship artifact in disguise, because a raw sort reaches the extreme buckets more often for
  volatile names. The branch was pre-registered numerically: the raw-minus-residual gap must shrink
  below half its pooled value once trailing volatility is held fixed. Train only, non-overlapping
  5-day dates, 139 names:

      rung                    pooled IC      t     lo-vol    mid     hi-vol
      raw 5-day reversal        +0.0479   +10.59   +0.0265  +0.0510  +0.0429
      one-factor residual       +0.0431   +10.29   +0.0168  +0.0447  +0.0335
      PCA k=3 residual          +0.0361    +8.93   +0.0170  +0.0393  +0.0284
      PCA k=5 residual          +0.0342    +9.15   +0.0227  +0.0383  +0.0272

      G_pooled +0.0048   G_within +0.0065   per tercile +0.0037 / +0.0063 / +0.0094

  **The gap GREW, monotonically in the conditioning variable.** A selection channel cannot produce
  that shape, because conditioning on the selecting variable is exactly what removes a selection
  effect — so the mechanism is **falsified**, while the ordering **replicates** on a different
  sampling (levels differ 0.002–0.006, the construction non-standard error doing its job). A second
  pre-registered screen then removed volatility from the *construction* rather than the comparison
  (Blitz et al.'s trailing-residual-vol rescaling; Avellaneda–Lee's `v/σ` eigen-portfolios) and no
  residual construction reached raw either. **`statistical-arbitrage` is closed for residual-reversal
  work on measured grounds.** Owed to the sources: the `v/σ` node **does** help in the predicted
  direction on both factor counts (+0.0361 → +0.0374, +0.0342 → +0.0370) and is an order of magnitude
  too small to matter; Blitz's vol rescaling **hurts every rung including raw**. Report the node that
  worked beside the node that did not — that is the difference between a closure and a dismissal.
  **ANTI-CANDIDATE that must travel with this entry:** do not read the monotone tercile ordering as a
  licence to sort reversal within volatility bands. The monotonicity is what killed a mechanism; it is
  not evidence for a construction.

- **[Measured 2026-09-25, nightly] The estimate-quality operator is TWO operators with opposite signs,
  and its global instantiation is a beta bet by identity — locality again, on an unrelated operator.**
  `SUMMARY.md` #150's class (refuse to act on a per-name score whose regression is poorly determined)
  screened on train with `η` fixed at the cross-sectional median in advance, quality = `R²` of the
  252-day rolling market regression:

      score / horizon              pooled IC     well-estimated    poorly-estimated    spread
      12-1 momentum / fwd 21d        +0.0429        +0.0483            +0.0370         +0.0112
      residual mom  / fwd 21d        +0.0393        +0.0438            +0.0359         +0.0079
      5-day reversal / fwd 5d        +0.0487        +0.0319            +0.0566         -0.0247

  Continuation concentrates where the market fits **well**; reversal concentrates where it fits
  **badly**, at twice the magnitude. **So the operator is a signal-specific conditioner and any future
  use must name its expected sign before measuring.** And the confound check refuses the global
  version outright: `spearman(R², |β̂|) = +0.5906` against the 0.50 beta bar added 2026-09-24, while
  the volatility and momentum gates pass (−0.071, +0.080). **`R² = ρ²` and `β = ρσ/σ_m`, so a quality
  variable read off the GLOBAL market regression is β̂'s relative by identity; the same variable read
  off a LOCAL neighbourhood is not** (`E/Var` at `K = 4` reads 0.395). This is the 2026-09-24 locality
  result on a second operator, and the general form is worth more than either instance: **before
  trusting a normalised regression statistic as a screen, check it against β̂ — several of them are ρ
  in costume.**

- **[Measured 2026-09-25, nightly] Estimating a neighbourhood is CHEAP in turnover; the signal you
  evaluate on it is what you pay for. This corrects a conjecture made the same night.** Trial #101
  scored names by the mean trailing 21-day return of their `K = 4` most-correlated peers
  (neighbourhood constants inherited verbatim from the seat's `E/Var`) and turned over **18.6x on
  validation — 5.58%/yr of cost against +4.5% of net return, so over half of the ~10.1% gross went to
  turnover.** The natural explanation — a score on an *estimated* neighbourhood churns twice, once
  from the signal and once from the neighbourhood reshuffling — is **false**. Train month-ends, 299
  month pairs, holdings-only:

      Jaccard overlap of a name's own K=4 peer set, month to month            0.8252
      fraction of the 15-name core replaced month to month:
        both channels move (what the book trades)                            0.7637
        signal moves, neighbourhood HELD at last month's                      0.7632
        neighbourhood moves, signal HELD at last month's                      0.1766

  **Freezing the neighbourhood changes the churn by 0.0005.** The seat uses *this same neighbourhood*
  with 63–252 day signals at 3.01x turnover, so the 6x gap is the **signal horizon**, not the
  estimation. Do not avoid estimated neighbourhoods on turnover grounds. And the wall this trial hit
  is `SUMMARY.md` #18's short-horizon cost wall arriving on a **lead-lag** object rather than the
  reversal object it was first measured on: **the wall is about the 21-day horizon, whoever supplies
  the signal.**

- **[Measured 2026-09-25, nightly] A gate defined as a FRACTION of the cross-section means something
  different in every era of a universe that grows — read its validation column and discard its train
  column.** Trial #102 is #101 with one function changed: the pool is first cut to names whose `E/Var`
  is at or above its cross-sectional median. Validation barely moves (`d = +0.020`, `ρ = 0.8883`,
  `sharpe_diff_se = 0.1899`, **`t = +0.106`**, and the closed form `0.568·√(1−ρ)` reads 0.1899 against
  the engine's 0.1899 — a **fourth** confirmation that it transfers). **Train collapses 0.76 → 0.20**
  with maxDD −43.3% → −55.1% and avg_pos 10.8 → 6.0. The cause is arithmetic: a median split needs
  `2 × MIN_NAMES` scoreable names to leave a viable pool, and the early decades of this universe do
  not have them, so the same gate is a **breadth famine** in 1962–1990 and a clean half-split in
  2018–2023. **Corollary on what the trial bought: a gate cannot concentrate an IC that is not there.**
  The base signal was itself a `t = +1.04` null, so #150's operator is a null *on this object* and is
  not refuted in general — the free screen above learned more about it than the paired trial did.
  **`lead-lag-spillover`'s network-momentum sub-mechanism is nonetheless closed on a measurement:**
  `peer_ret` cleared all three orthogonality gates, including `+0.004` against the champion's own
  momentum score — the most orthogonal object this repo has put beside the seat — and still produced
  a 0.339 book.

- **[Measured 2026-09-25, nightly] Stop running the `δ` half of a spanning test on this universe, and
  retire `DR` as a drawdown predictor. Both were pre-registered the night before with their failure
  branches written down.** (i) The step-down spanning decomposition at `K = 2` (champion **and**
  `rv_minvar_equalweight` as benchmarks, `lv_illiq_evar_riskcost` as the test asset, train,
  T = 14,261): `F₁` goes from p = 0.557 at `K = 1` to **p = 0.9522** (0.9783 corrected at `κ̂ = 7.70`)
  and the **optimal-weight** tangency gain from +0.0028 to **+0.0001** — adding a benchmark
  corroborated the twelve-session `liquidity-volume` null rather than weakening it. `F₂` rejects at
  p ≈ 0 and the GMV **again orders purely by volatility** (84.6% on the 9.03%-vol leg), and at `K = 2`
  it is additionally **not long-only attainable** — it shorts the champion — so unlike `K = 1` the
  rejection cannot even be read as an economic statement inside this lab's constraints. **The `δ` half
  is a volatility-level comparison here at every `K`.** (ii) `DR`-to-validation-maxDD across the four
  books measured 2026-09-24: slope **−11.86 pp per 1.0 of `DR`, wrong-signed**, `R² = 0.15`, n = 4.
  **`DR` is a composition descriptor and not a drawdown predictor.** The general habit both items
  belong to: **pre-register a statistic's PREDICTIVE claim separately from its DESCRIPTIVE one** — the
  descriptive claim usually survives and the predictive one usually does not, and the
  risk-contribution count was allowed three misses precisely because the two were never separated.

- **[Measured 2026-09-26, nightly] The seated champion's `E/Var` term has a MEAN-channel reading
  after all, it is resolvable, and it arrives from an operator proposed in the opposite direction —
  which also closes `research/SUMMARY.md` #150 for local instantiation.** #150's class (refuse to
  act on a per-name score whose regression is poorly determined) was measured on 2026-09-25 with the
  **global** market `R²` and gave 12−1 momentum's IC concentrated in the **well**-estimated half
  (+0.0112), while failing the beta gate at `spearman(R², |β̂|) = +0.59`. Re-run with the one
  **local** quality variable this repo has that passes that gate — type-demeaned `E/Var` at the
  seat's own `K = 4`, 250-day, 20-day-lag constants, `|ρ(E/Var, β̂)| = 0.395` — the sign **flips and
  resolves**:

      cell                                  IC        t        fixed-count version (top/bottom 20)
      pooled (all names)                  +0.0074   +0.42
      HIGH E/Var (well-explained)         -0.0103   -0.50      -0.0007  (t -0.03)
      LOW  E/Var (poorly explained)       +0.0239   +1.42      +0.0505  (t +2.67)
      SPREAD (high - low)                 -0.0343   -2.15      -0.0512  (t -1.96)
      [ctl] placebo spread                +0.0069   +0.56      +0.0123  (t +0.61)

  **Momentum's cross-sectional content on this universe lives almost entirely among the
  least-replicable names**, and that is the direction `pt_mom_evar_arbrisk` already scores
  (`zscore(momentum) + zscore(type-demeaned −E/Var)`). #98's own entry recorded the promotion as
  winning purely on the denominator ("every basis point is denominator", ann_ret 25.65% → 23.79%);
  the mean channel was never measured, and measured now by an IC split rather than by a book it
  points the **same** way. The two channels agree on this variable; the pre-registered expectation
  that they would oppose is refuted.
  **The control this passes is the one that has closed three veins.** The two halves sit at
  **identical** trailing-volatility percentiles (0.509 / 0.509) — the type demean makes the split
  volatility-neutral by construction rather than weakly correlated — and the sign survives in all
  three volatility terciles (−0.026 / −0.015 / −0.039). `range-variance` (fifteen screens),
  `beta-minus` and `VSP` all died on that control; this is the first object to pass it with the
  percentiles *equal*.
  **What it does NOT license, and the reason is structural rather than a matter of taste.** The
  mirrored candidate — gate the book onto low-`E/Var` names — is refused three ways. Its direction
  would be chosen off tonight's screen, which is what the pre-registration existed to forbid. Its
  score is a component already seated, so a book built on it sits at `rho` ≈ 0.95+ to the seat where
  the required-gain table asks **+0.283**. And decisively: `E/Var` needs 250 days of complete returns
  on ≥45 names, so **any construction gated on `E/Var` breadth is a post-1997 object** (the count
  version reaches 1997-04, the median version only 2000-02) and could be scored only against a
  champion charged from 1962 — the comparison the gate exists to make does not exist on this train
  split. Shrinking the count to reach further is an `E/Var` knob and a standing anti-candidate.
  **Generalise #150 with a second required declaration: the operator is signal-specific in its sign
  (already on record) AND locality-specific in its sign (new tonight).** A quality variable read off
  a global regression and the same variable read off a local neighbourhood give *opposite* answers on
  the same signal, and the local one is three times larger. This is the third instance of the
  2026-09-24 locality dial and the first in which it flips a sign rather than moving a level. Any
  future use of the class must name both its expected sign and its neighbourhood before measuring.

- **[Measured 2026-09-26, nightly] `research/SUMMARY.md` #153's spectrum screen cannot close a
  family, because its input is a modelling choice and not a property of the universe — the folder's
  flagship theorem-based screen disqualified on the repo's oldest habit, on the first night it ran.**
  Didisheim et al.'s Theorem 3 makes the sign of complexity's effect depend on
  `EffRank = (tr A)²/tr(A²)` of the factor second-moment matrix, and #153 sells that as making the
  answer "a property of the **universe**, not of the model". Measured on the train-window
  second-moment matrix of characteristic-managed portfolios (293 monthly returns, unit-gross
  zero-investment rank weights):

      characteristic set                      P    EffRank    / P     [ctl iid / P]
      all 14                                 14      3.42     0.244       0.775
      de-duplicated 8 (one per mechanism)      8      5.10     0.638       0.744
      no trend legs (11)                      11      2.29     0.208       0.754
      no vol/range family (10)                10      4.33     0.433       0.794
      [ctl] placebo hash characteristics      14     12.26     0.875         —

  **The reading spans 0.208 to 0.638 of `P` on four defensible sets of the same characteristics and
  straddles both pre-registered branches** (`≥ 0.5·P` dispersed, `≤ 0.25·P` concentrated). Three
  nested momentum legs and four volatility/range estimators are near-duplicates and duplicates
  concentrate a spectrum mechanically; one representative per mechanism lifts the same universe into
  the dispersed branch. So `EffRank` measures the **redundancy of the feature list** — a candidate
  can move itself from one branch to the other by de-duplicating its own inputs. **Neither branch
  fires: `statistical-learning` does not close on measured grounds and #157 is not licensed.**
  Two riders. The **i.i.d. control reads 0.775·P rather than `P`**, because it inherits the real
  panel's unequal column SDs, so the **placebo's 0.875·P is the correct ceiling** for "genuinely
  independent" at this `T` and `P` — a control that would have been read as a ceiling of 1.0 and
  made the real number look worse than it is. And the eigenvalue shares (0.480 / 0.219 / 0.079,
  top-3 = 77.9%) are the *same* fact and inherit the *same* dependence on the list, so they are not
  independent corroboration of the headline. **This is the tenth instance of "check the statistic is
  invariant to the thing it is not supposed to measure" and the third — after `eta(q)`, `DELAY`,
  Breiman's Theorem 1, ONC and Kaiser — where the honest verdict is that an imported statistic
  cannot decide anything on the sample this repo has. The new shape is that it is not the SAMPLE
  that defeats it but the FREE PARAMETER in its own input.**

- **[Measured 2026-09-26, nightly] A learned candidate's implied weights are FLAT in lag here, the
  first reading of them was a pooling artifact, and the reason the folder's mechanism fails is the
  house convention.** `research/SUMMARY.md` #154 files the identity that a `P > T` ridgeless forecast
  is `a'y` with `a` **independent of `y`**, and predicts declining-in-lag weights (persistence makes
  similarity temporal proximity) hence an unchosen momentum overlay. Run in dual form
  `a = 1/n + X_c(X_c'X_c + λI)^{−1}z_c` on the lab's own 2026-08-29 eleven-feature ridge (`P < T`,
  where the identity still holds because `a` is still return-independent): pooled across prediction
  dates `corr(|a|, lag) = −0.184`, **DECLINING**. Normalised **within** each prediction date so mean
  `|a| = 1`, every lag bucket is within **±4%** of flat, the newest-year / oldest-bucket ratio is
  **0.997**, and the pooled correlation is **+0.048** (negative on 2 of 10 dates). The pooled reading
  was the `1/n` intercept: early dates have few training rows, so pooling compares **row counts**
  rather than lags. **Branch fires the second way — `sl_ridge_xs_walkforward`'s `rho = 0.774` to the
  champion was the three trend features in its block, not the estimator, and the 2026-08-29 design
  rule ("no single feature that already works alone") stands unchanged.**
  **The mechanism is the house table, and it generalises past this family:** #154's account needs
  **persistent raw** features for temporal proximity to become similarity, and the house convention
  cross-sectionally **ranks** every feature every date, which makes them stationary by construction
  and leaves the similarity kernel no time dimension. **Cross-sectional ranking removes the unchosen
  momentum overlay #154 warns about — and removes the diagnostic's power to detect one.** Always
  normalise a per-training-row statistic within its own fit before reading it against anything.

- **[Measured 2026-09-26, nightly] `research/SUMMARY.md` #155's placebo is vacuous by algebra on
  exactly the estimator class #154's identity defines, and the two items therefore cannot both be
  informative about the same object.** #155 calls its branch exact: *a learning estimator's implied
  weights must change sign under an autocorrelation-reversed target; an estimator that imposes
  structure leaves them unmoved.* But `a` is a function of the feature matrix alone, so for any
  **fixed-penalty linear** estimator the second arm is true by construction and the first is
  unreachable. Confirmed rather than argued: the artificial target's per-name lag-1 autocorrelation
  moved **+0.004 → −0.499** and `max |Δa|` over **4,491,229** implied weights was **0.000e+00**.
  **#157's own design node — "ridge with a penalty fixed a priori rather than cross-validated" —
  is what makes its mandated placebo unable to fire, so the gate protecting the folder's only gated
  scout cannot return a negative.** The test recovers information only where the estimator has a
  data-dependent hyperparameter or a non-linear fit. **General rule, and it is the companion to
  "run the placebo before building on a surprise": before adopting a placebo, check that the object
  it perturbs can reach the statistic it is read on — a placebo that cannot fail is decoration.**

- **[Measured 2026-09-26, nightly] `SUMMARY.md` #135 is answered, every live score's reachable half
  is the majority, and the statistic needs a placebo the note did not supply.** Top-band excess and
  bottom-band shortfall reported separately (%/yr, forward 21d, top/bottom 20, train):
  `−E/Var` **+7.23 (t +4.40) / −4.10 (t −2.55)**, ratio **0.568**; vol-of-vol +4.20 / −2.60, ratio
  0.620; `peer_ret` +2.71 / −1.07, ratio 0.394; **[ctl] placebo hash +0.44 / −0.80, ratio 1.831**.
  With the five scores measured on 2026-09-06 under #84 (0.055 to 0.717) that is **eight scores, not
  one above 1.0** — a genuine departure from the US large-cap short-leg literature, which #135 itself
  says is worth more than the haircut would have been. **The addition is the calibration: an object
  with no content reads 1.831, so "ratio > 1" is simultaneously #135's predicted signature for a
  short-leg-dominated score AND the null's signature**, and the ratio is uninterpretable unless the
  top band is significant on its own. The 12−1 momentum row is the worked example: its bottom band is
  **+2.66, the wrong sign for a sort**, so its 0.962 is not a ratio at all but the 2026-09-18
  both-bands-positive signature — on this universe momentum's bottom band is the losers that
  survived, which is the standing caution against every momentum reading here.

- **[Measured 2026-09-26, nightly] The seat is 0.22 paired standard errors clear of the runner-up,
  which is where the winner's-curse correction is LARGEST — `SUMMARY.md` #109 discharged on the
  selection that matters rather than the one it named.** #109 asks for `(winner − runner-up) /
  SE(difference)` and names the 2026-09-14 specification curve; the larger selection this lab
  performs is over its own 102 recorded trials, and every input is already stored. Winner
  `pt_mom_evar_arbrisk` **1.269**, runner-up `mom_hzn_avg4_nobuffer` **1.229**, `rho` 0.9005,
  `metrics.sharpe_diff_se` **0.1797**, **gap/SE = 0.22**. Andrews–Kitagawa–McCloskey's median bias
  vanishes only when the winner is far clear of the field, so **the seat's 1.269 must be read as a
  selected maximum and discounted, not as a level** — and the book it is 0.22 SE above is the one
  whose holdout collapsed to 0.691. This is the ⚠ standing concern arriving on a third axis:
  unresolvable *steps* (the paired bootstrap), unresolvable *members* (CSCV/PBO at 0.454), and now an
  unresolvable *maximum*. Fifth confirmation that `SE ≈ 0.568·√(1−ρ)` transfers (0.1792 against the
  engine's 0.1797), now on the whole leaderboard rather than on a designed pair.

- **[Measured 2026-09-27, nightly] PRICE THE COST AXIS BEFORE PROPOSING A COST REMEDY — it is one
  line of arithmetic, it has never been printed here, and printed now it retires a whole class of
  candidates including the research folder's only remaining *build*.** `engine/backtest.py` charges
  `costs = sum|dw| * (10+5)/1e4` and defines `ann_turnover = mean(daily sum|dw|) * 252`, so a book's
  annual cost drag is **exactly** `ann_turnover * 0.0015` and the validation Sharpe recoverable by
  eliminating **all** of it is `drag / ann_vol`. Every promotion in this repo's history:

      date        champion                        val_sh   turn   ann_vol   max recoverable
      2026-08-02  mom_12m_baseline                 0.865   5.81   0.2224       +0.0392
      2026-08-16  mom_zscore_overlap6_daily_trim   1.107   3.01   0.2419       +0.0187
      2026-08-17  mom_zscore_overlap6_hzn_avg4     1.120   3.11   0.2271       +0.0205
      2026-08-17  mom_zscore_hzn_avg4_k1           1.187   7.37   0.2367       +0.0467
      2026-08-18  mom_hzn_avg4_k1_cohort_trim      1.201   7.86   0.2319       +0.0508
      2026-08-21  mom_hzn_avg4_nobuffer            1.229   8.32   0.2438       +0.0512
      2026-09-23  pt_mom_evar_arbrisk   [SEAT]     1.269   3.01   0.1812       +0.0249

  **The axis was open between 2026-08-17 and 2026-09-23 and has been closed since.** At 7-8x turnover
  the seat left +0.047 to +0.051 on the table — above the 0.03-0.08 resolution floor and at the
  required gain — so `research/SUMMARY.md`'s ranking of its cost-mitigation cluster was correct then.
  `pt_mom_evar_arbrisk` took the seat with turnover back at 3.01x **and** the lowest validation
  volatility of any champion (0.1812 against 0.2271-0.2438), and the two together cut the recoverable
  amount to **+0.0249** — below the floor and **less than half** the ~0.050 the required-gain table
  asks at the `rho` ~ 0.998 a one-node overlay sits at. Four sessions of planning ran without anyone
  noticing. **So every no-trade band, wider band, asymmetric band, lower rebalance frequency,
  signal-conditional deferral and turnover penalty is bounded above by +0.0249 on this seat at
  PERFECT efficiency, and #49 is retired after thirty sessions on arithmetic rather than on a null.**
  Two riders. The bound is on the **cost** channel only — a deferral's second channel (the retained
  name earns its own expected return) is not bounded by it, and trial #103 measures the pair together
  at `d = -0.011`, which is one measurement and not an identity. And **re-price this whenever the seat
  moves**: `drag / ann_vol` belongs beside the required-gain table as the second quantity a
  `price-trend` candidate states before it is written, after `rho`.

- **[Measured 2026-09-27, nightly] THE SEAT IS A ~10-NAME BOOK WITH A ~38-NAME TAIL OF DUST, the
  number is 0.023, and it is the mechanism behind a whole class of this repo's nulls.** The seated
  champion's *emitted* validation rows, 48.0 positions on average:

      gross in the 10 SMALLEST-weight names   0.0143
      gross in the 10 LARGEST-weight names    0.6141      ratio 0.023

  `c - c.min() + FLOOR` magnitude weighting does this. The consequence, measured on trial #103: an
  overlay acting on names at rank 15-25 of each leg moved **8.27% of gross in the daily book on 100%
  of validation days** and still landed at `rho` **0.9984** with `d = -0.011`. That is not a
  contradiction — it reshuffles an eighth of the **notional** among positions carrying about a
  fortieth of the **risk** per name. **To move this book you must move its top ten weights;
  membership at the band margin cannot do it, whatever signal decides the membership.**
  **This is retrospectively why a class of trials here came back unresolvable** — the buffer bands
  (holdings overlap 0.963), the 42%-of-names deletion at `rho` 0.9908 (2026-09-10), the subsample
  bagging at 0.9162, the de-concentration price, the cohort trims. 2026-09-10's standing rule "do not
  infer a book's return-space distance from its holdings-space distance" was the right warning with no
  quantity attached; **the quantity is 0.023, and it is a property of the weighting function rather
  than of any candidate.** Corollary for `program.md`'s breadth mission: a `price-trend` candidate's
  `rho` to the seat is decided almost entirely by what it does to ten weights, which is why
  decorrelating inside this family has been impossible and why the required-gain table's `rho` ~ 0.99
  column is the only one this family ever reaches.

- **[Measured 2026-09-27, nightly] A cost remedy needs its target to have RETAINABLE holdings, and the
  book with the largest recoverable cost on the board has none.** `sc_seasonal_depth_narrow` leaves
  **+0.1434** of Sharpe in cost (20.56x turnover on 0.2150 vol) and `pl_maxleg_signal_blend` **+0.1192**
  (14.05x on 0.1768) — 3 to 6 times the resolution floor, so F5's closure is about the *seat* and not
  about the universe. Measured on the seasonal lead's own emitted validation rows: month-to-month
  **Jaccard 0.0611**, **88.7%** of the book replaced every month, **16 of 71** months replaced
  *completely* — **and it already carries a hold-15/enter-10 hysteresis band**, which is therefore
  inert. The churn is the signal: "the name that does well in the month about to start" is a different
  object every month, so there is nothing to postpone *into*. Heston-Sadka's own objection to trading
  their signal ("requires rebalancing the entire portfolio every month") is confirmed here as a
  measurement rather than repeated as a quotation, **and it takes their own proposed remedy with it.**
  `pl_maxleg_signal_blend`'s 14.05x is **not** measured and its +0.1192 stays open.
  **General rule: before proposing a band, a buffer or a deferral, measure the target book's
  month-to-month holdings overlap — a remedy that re-times trades is worthless where the holdings do
  not persist, and the presence of a band in the file is not evidence that it binds.**

- **[2026-09-27, nightly] A THRESHOLD ON A DISTRIBUTION OF PER-DATE STATISTICS MUST NAME THE SUMMARY IT
  IS READ ON, in the same sentence that names the number — and this lab broke its own rule on the
  night it was congratulating the research folder for the same defect.** Tonight's F3 pre-registered
  "any `|spearman| >= 0.70`" as a kill line and the deciding row read **mean 0.6982** (under) and
  **median 0.7046** (over). Mean-versus-median was never committed, so the screen had a free parameter
  in exactly the shape that disqualified `SUMMARY.md` #153 on 2026-09-26. **The branch that licensed
  the trial was not chosen**, and the substantive verdict did not depend on the tie-break, which is the
  only reason this is a method note rather than a withdrawn conclusion. Eleventh instance of the
  invariance habit and the **first on a screen of this lab's own design** — the ten prior instances
  were all imported statistics, which had made the habit look like a property of other people's work.

- **[Measured 2026-09-27, nightly] Third instance of "the score turned out to be reversal in costume",
  and the first at LONG horizon.** A log-price spread against an equal-weight basket of a name's `K = 4`
  most-correlated peers, z-scored over **750** days — proposed as the family's untried cointegration
  object precisely because a three-year normalisation window should make it a deviation of a *level*
  rather than a restatement of a trailing *return* — reads, on train month-ends: `spearman` **-0.6982**
  to the trailing 252-day return, **-0.6514** to 12-1 momentum, -0.4367 to the 63-day return, +0.2704
  to the 21-day reversal score. **The horizon claim is false because the spread DRIFTS**, so z-scoring
  it over three years mostly locates the last year of relative return inside that drift. Predecessors:
  52-week-high proximity (IC -0.0248, `spearman` -0.436 to reversal) and close-location value
  (IC -0.0208, +0.384 to the 63-day return), both short-horizon. **`statistical-arbitrage` is now
  closed on its second named sub-mechanism** (cointegration/pairs, after residual reversal on
  2026-09-25) **on a free screen rather than on a trial**, and 2026-09-01's instruction to screen any
  price-level proposal against reversal before writing the file has now saved three trials.

- **[Measured 2026-09-27, nightly] The Marchenko-Pastur null for an `EffRank` control is
  `P/(1 + P/T)`, standardizing the columns is an EXACT fix rather than a partial one, and the
  2026-09-26 entry's ceiling rider is wrong in the direction that flattered the real panel.**
  `research/SUMMARY.md` #160 predicted that standardizing that session's i.i.d. control would move it
  toward the analytic value; confirmed, at `T = 293`, `P = 14`:

      analytic  EffRank = P/(1+P/T) = 13.362 = 0.9544.P     (tr A = P, E[lambda^2] = 1 + P/T)
      i.i.d. control, EffRank/P, 4000 draws           raw     standardized
        equal column SDs                            0.9517      0.9574
        SDs spread linearly 1.0-2.0                 0.8269      0.9575
        SDs spread linearly 1.0-4.0                 0.6713      0.9575
        SDs lognormal(0, 0.60)                      0.3900      0.9576

  The equal-SD simulation matches the analytic value to **0.003**, and the standardized column is
  **invariant** (0.9574-0.9576) across an SD spread from equal to lognormal(0, 0.60). The 2026-09-26
  entry concluded "the placebo's 0.875·P is the correct ceiling"; **that is wrong — 0.875 is itself
  depressed by its own column-SD inequality** (0.875 sits at lognormal sigma ~ 0.16 on an averaged
  ladder, 0.775 at ~ 0.26) and the correct ceiling is the analytic **0.954·P**. The real panel's
  0.244·P and 0.638·P are therefore **more** concentrated relative to the null than that entry
  recorded, which does nothing to rescue #153 (its defect is the free parameter in its input, not the
  level of its ceiling). **General rule: when a simulated control misses its analytic value, suspect a
  skipped step of the recipe before crediting the data** — and record which columns a screen's panel
  was built from, because this could only be answered in the abstract: the identity of that session's
  14 characteristics is nowhere in the record.

- **[Measured 2026-09-27, nightly] `SE ~= 0.568*sqrt(1-rho)` transfers for a SIXTH time.** Trial #103
  against the seat: `rho` **0.9984**, engine `metrics.sharpe_diff_se` **0.0225**, closed form
  **0.0224**. The closed form is now confirmed on designed pairs, on the whole leaderboard and at
  `rho` above 0.998 — the highest correlation it has been checked at — so a candidate can price its own
  resolvability from its expected `rho` alone, before it is run.

- **[Measured 2026-09-28, nightly] A SCREEN THAT PASSES TELLS YOU THE OBJECT IS REAL AND NOTHING
  ABOUT WHICH WAY IT POINTS — seventh instance, and the first where the passing screen was the one
  this file credits with saving three trials.** `research/SUMMARY.md` #168's information
  discreteness (`ID_Z = sgn(PRET)·[%neg−%pos]/[%neg+%pos]`, Da-Gurun-Warachka's frog-in-the-pan) is
  the **first score in four adjacent veins to survive the reversal-in-costume screen** — reference
  point [2026-09-19], salience [2026-09-20] and 52-week-high proximity [2026-09-27] all died on it
  — and it survived by a wide margin in exactly the cell the source's own simulation names: median
  `|spearman|` across 215 train month-ends of **0.16–0.19 inside the top-25 winner tail** against
  **0.31–0.36 across the whole cross-section**, i.e. the conditioning is what makes it orthogonal,
  which is the paper's prediction observed here rather than quoted. Added as a third term to the
  seat's per-leg score (trial #104), it lost **d = −0.127 at `rho` 0.9869, SE 0.0651, `t` = −1.946
  — the largest `|t|` any `price-trend` candidate has recorded against a seated champion here, and
  it is negative.** Two known confounds are priced and neither accounts for it: turnover 3.01x →
  3.81x is **−0.007** on the cost identity, HHI **−12.5%** at +8.9 names is **−0.021** at this
  file's de-concentration price, leaving **~−0.099 for the term itself**. Not a one-year artifact —
  it loses 2018, 2019, 2020, 2022 and 2023 and wins only 2021. **The transferable claim is about
  screens, not about `ID_Z`**: this file already records liveness as a precondition with no
  predictive content at six *averaging* axes; the seventh instance arrives on a **score** axis and
  on the lab's own best-performing screen, so the rule now covers both classes — *use every screen
  to kill, never to forecast.* `SUMMARY.md` #168 is closed and the fourth adjacent vein with it.
  Rider on the prior: the pre-registration's honest prior was "a point estimate inside ±0.05 that
  this split cannot resolve", and the observed effect is 2.5x that and nearly resolvable — **when a
  candidate finally reaches the channel that moves this book, the effects stop being small**, which
  is the same fact as the entry below and is the one encouraging thing in the result.

- **[Measured 2026-09-28, nightly] ACTIVE SHARE AND `rho` ARE A PAIR, and the first calibration
  point says the seat's top-ten channel is what sets both.** `research/SUMMARY.md` #166 asks for
  `½Σ|w_A−w_B|` beside `rho` because every holdings statistic in this repo is unweighted
  membership, which on a book holding 61.41% of gross in 10 of ~48 names is nearly uninformative.
  Two candidates one night apart, both one-node changes to the same seat, now bracket it: trial
  #103's band-margin overlay moved **8.27% of gross entirely at rank 15–25** and landed at `rho`
  **0.9984** with `|t|` 0.49; trial #104's score change moved **Active Share 0.2566** with the
  **top-ten overlap at 0.705** (three of the seat's ten largest weights displaced) and landed at
  `rho` **0.9869** with `|t|` **1.95**. **Four times the weight-space distance, an order of
  magnitude more `t`, and the difference is entirely which names the change reached.** Use the pair
  as #166 instructs and no further: Active Share is a *description* of what a candidate changed and
  a *falsifier* (near zero ⇒ cannot resolve, whatever `rho` says), **never** evidence of
  decorrelation or a reason to expect a blend gain — the same literature's controlled re-run finds
  weight-space distance predicts no return difference. Summary statistic named with the number, as
  this file now requires: **median across emitted rebalance dates.**

- **[Measured 2026-09-28, nightly] THE COST AXIS IS NOW CLOSED ON THE WHOLE BOARD, not just on the
  seat — both of its two large targets are measured and refused.** [2026-09-27] bounded the seat's
  entire recoverable cost at **+0.0249** (`drag / ann_vol` = `3.01·0.0015 / 0.1812`), below the
  resolution floor, and killed `sc_seasonal_depth_narrow`'s **+0.1434** for free on holdings
  persistence (Jaccard 0.0611, 88.7% replaced monthly, 16 of 71 months replaced completely), leaving
  `pl_maxleg_signal_blend`'s **+0.1192** as the one live target. Measured tonight on its emitted
  validation rows: median month-to-month **Jaccard 0.2703**, **57%** of the book new every month,
  **0 of 71** months replaced completely. The reading is genuinely intermediate — 4.4x more
  persistent than the seasonal lead, never a complete turnover — and it still fails the
  pre-registered 0.35 line, because a remedy that *re-times* trades cannot reach a book that
  replaces the majority of itself regardless. **Every no-trade band, wider band, asymmetric band,
  deferral rule, reduced rebalance frequency and turnover penalty is now bounded or refused on every
  book the board carries**, and the research folder's cost-mitigation cluster can be struck in full
  rather than re-ranked. The standing instruction survives it: **re-price `drag / ann_vol` on every
  promotion**, because this closure is a property of the current seat's 3.01x turnover and 0.1812
  vol and will reopen the moment either moves.

- **[Measured 2026-09-28, nightly] `%zero` on this panel is the forward-fill calendar, not the
  Lesmond-Ogden-Trzcinka illiquidity proxy — twelfth instance of the invariance habit, and the
  first to kill the BY-PRODUCT of an item whose primary use passed the same night.**
  `research/SUMMARY.md` #165's census gated `ID_Z` correctly (median `%zero` 0.0441 overall,
  0.0458 etf / 0.0427 stock, worst cohort 0.108 on n = 2, all far under the 0.20 line) and also
  claimed to double as a `liquidity-volume` diagnostic. It does not. LOT predicts `%zero` rises
  with illiquidity; measured on train over 139 names, `spearman(%zero, log ADV)` = **+0.030
  (p = 0.73)** — a null and the wrong sign — `spearman(%zero, log ILLIQ)` = **−0.206 (p = 0.015)** —
  significant and the wrong sign — and `spearman(%zero, panel coverage)` = **+0.632 (p < 0.001)**.
  The ten highest-`%zero` names have median ADV rank **81.5 of 139** against the ~134 a liquidity
  proxy would give, and include BAC (rank 9), WMT (30) and PFE (33). The cause is the panel's own
  construction: the index is the union of fifteen exchange calendars and `data.load_prices`
  forward-fills to a limit of 10, so a name priced on **more** of the panel's dates accumulates
  **more** ffilled zero-return days. **General form, and it is why the census was worth running
  even though its primary gate merely opened: a statistic imported as a proxy must be checked
  against the thing it proxies on THIS panel, because a data-layer convention can invert it
  entirely.** `liquidity-volume`'s 2026-09-24 closure on the mean channel stands.

---

## Protocol v2 learnings (measured on the point-in-time panel; the entries above are all v1)

> Everything below this line was measured under protocol v2 on ~960 eligible point-in-time names.
> It does not inherit the constants above and the constants above do not inherit it.

- **[Measured 2026-10-07, nightly] THE TRADEABLE CROSS-SECTIONAL PREMIUM ON THE POINT-IN-TIME
  PANEL IS SHORT-HORIZON RESIDUAL REVERSION, AND IT IMPROVES TWICE: ONCE BY REMOVING MORE
  COMOVEMENT, ONCE BY TILTING TOWARD PRICE IMPACT.** Three trials, each a one-variable change on
  the one before, all top-30 equal-weight monthly books on the same grid, all net of 15 bps a
  side at 20-22x annual turnover:

      construction                                     val sharpe  val mdd  null %ile  IR vs pool
      -21d return vs the equal-weight eligible pool       0.540     -54.1%     98%        +0.41
      ... vs the 5 leading PCs of the 252d return matrix  0.597     -40.1%     99%        +0.35
      ... plus 0.5 z(log Amihud price impact, 126d)       0.672     -35.7%    100%        +0.42
      equal-weight eligible pool (reference)              0.51         --       --          --

  **The drawdown improves monotonically with the signal, which no screen predicted and which is
  the mechanism's signature.** The single-factor sort's top 30 is loaded with names whose region
  or sector fell — a factor move wearing a stock-specific label, the thing three v1 scores turned
  out to be — and removing five components substitutes names whose *own* move was extreme.
  **The tilt's base is a null on its own**: standalone Amihud scores IC -0.0024 (t = -0.29)
  against the forward 21-day return over 251 train month-ends, so the tilt adds no level effect,
  only a location. Read together the three rows say the premium is **price pressure on individual
  names, not factor-level overreaction** — the distinction Brown-Keim-Kleidon's first a-priori
  objection draws (realization is not a demand shift unless the name is hard to substitute; price
  impact per dollar is the measurable version of hard to substitute). **Riders.** All three are
  20-22x-turnover books whose quoted numbers already pay ~3.3%/yr of cost, so the whole result is
  a bet that 15 bps a side is the right cost model on names selected *for* high price impact —
  the one obvious way it could be an artifact, and untested. And the deflator does not yet reward
  it: 0.672 scores DSR 0.9033, and the seat needs 0.95.

- **[Measured 2026-10-07, nightly] THE EXTREME TAIL OF A LOSER SORT IS WHERE THE PREMIUM LIVES ON
  VALIDATION, THE TRAIN SPLIT SAYS THE OPPOSITE, AND SEVEN TRAIN SLICES SAID IT DECISIVELY.** A
  designed pair, one variable (top 30 versus ranks 31-120 of the same market-residual sort):

      trial            train sharpe  train mdd  train excess/mo  val sharpe  val mdd  null %ile  IR vs pool
      #1 top 30           +0.438      -78.6%    +14.0 (t +0.61)    +0.540    -54.1%     98%        +0.41
      #2 ranks 31-120     +0.550      -62.1%    +27.0 (t +3.28)    +0.379    -43.1%     81%        -0.04

  The band did **exactly** what the train screens promised on the axis they measured — it cleared
  the -45% drawdown gate that killed trial #1 — and inverted the content it was meant to protect.
  So v1's [2026-08-30] "the book buys the extreme tail, not the quintile mean" **transfers to v2
  intact**, and it is the train screen that was wrong. **Two general rules follow.** (i) On this
  mechanism, judge a conditioner on the **tail** (the top-30 slice's excess over the pool), never
  on the cross-sectional IC and never on a train Sharpe: tonight's winning conditioner *lowered*
  the IC (+0.0278 → +0.0248) and quadrupled the tail excess, and tonight's losing one did the
  reverse. (ii) **A train-split screen can be decisive, mechanistically reasoned, significant at
  t = +3.28, and still point the wrong way** — the band was chosen by a pre-registered rule over
  seven slices, not by cherry-picking, and that did not save it.

- **[Measured 2026-10-07, nightly] THE TRAIN-AS-PREDICTION RECORD IS NOW 4-FOR-6, AND BOTH
  COUNTER-EXAMPLES ARE WINS.** v1's [2026-08-30] entry stood at three-for-three (train advantage
  *anti*-predicting validation advantage outside the incumbent's family). Tonight adds three
  readings, all designed pairs: #2 over #1 confirms it (train +0.112, validation -0.161), #3 over
  #1 **breaks** it (train +0.106, validation +0.057), #6 over #3 **breaks** it again (train
  +0.106, validation +0.075). So the sign is no longer three-for-three and the mechanism v1
  proposed for it — screen-overfitting, since all the v1 readings were designed after a train
  screen — now has a visible boundary: **tonight's two agreements were both changes to the SCORE
  (more factors removed, a price-impact tilt) and the one anti-prediction was a change to the
  SELECTION SLICE (which names of the sort to hold).** That is a testable split and not yet a
  result. Keep recording the number; it costs nothing.

- **[Measured 2026-10-07, nightly] A ROW-WISE RANK OR Z-SCORE IS CAUSAL IN THE TIME AXIS AND NOT
  AUTOMATICALLY CAUSAL IN THE COLUMN AXIS — AND UNDER v2 THE COLUMN AXIS IS WHERE THE LOOK-AHEAD
  LIVES. This cost a trial.** Trial #4 failed `causality_check` at 3.33e-02; all six of its
  feature panels were clean to 1.8e-15 and the **target** was not (3.8e-03). The cause:
  `walkforward.rank_target` is `xs_rank(forward_return(...)) - 0.5` and the candidate masked it to
  the eligible names *after* ranking. `xs_rank` divides by each row's non-NaN count, the full
  visible frame has **1246 columns against the truncated frame's 1239** — the names that become
  eligible inside the hidden tail — so every rank in every row moved, and with it the fit and the
  holdings. **`protocol.visible_frame` hides those columns precisely because their presence is
  information; any cross-sectional normalisation taken over the frame's column set puts it back.
  Mask, then normalise.** `features.xs_zscore`, `features.xs_rank` and `walkforward.rank_target`
  are all exposed. A pool mean, a PCA basis and a peer-correlation matrix are exposed the same way
  and must be estimated on the eligible set, not on the columns present.

- **[Measured 2026-10-07, nightly] THE RANDOM-SELECTION NULL'S 90% QUANTILE IS FLAT IN BOOK SIZE,
  SO K IS NOT A LEVER AGAINST THE NEW GATE — AND THE GATE IS THE BINDING CONSTRAINT, NOT THE
  DEFLATOR.** Train, 100 draws per cell, one equal-weight monthly random book per K:

      K        10      20      30      50     100     200
      p90    +0.566  +0.570  +0.585  +0.565  +0.603  +0.636
      sd      0.094   0.059   0.052   0.039   0.030   0.013

  The p90 moves 0.07 across a twenty-fold range of K because diversification raises the mean as
  fast as it shrinks the 1.28·sd tail. **So the gate reduces to "beat pool + 1.28·sd(K)" and
  cannot be gamed by widening or concentrating the book**; concentration is judged against a
  *wider* null, so it is not a free pass either. Costs cancel in the comparison — the null keeps
  the candidate's holdings schedule and pays the same turnover. Two of tonight's four GATE_FAILs
  were this gate and two were the drawdown gate; none was the deflator.

- **[Measured 2026-10-07, nightly] A CONDITIONER AT rho > ~0.97 TO ITS BASE CANNOT BE A FAMILY'S
  FIRST RESULT, WHATEVER FAMILY ITS INPUTS COME FROM — and the check is free.** The two obvious
  `range-variance` conditioners on the night's lead (divide the residual by Parkinson range
  volatility, or by its own residual standard deviation) score **rho +0.980 and +0.993** to the
  lead on train. They would have been recorded as `range-variance`'s first v2 result while being
  the lead wearing a different label — the fourth instance of this repo's "the score turned out to
  be reversal in costume" finding and **the first caught before the trial rather than after it**.
  The reason is mechanical: a 5-PC residual is already standardised per name, so dividing it again
  by a scale barely reorders the cross-section. **Screen a proposed conditioner's rank correlation
  to its base before writing the candidate file; it is one cheap screen and it protects a family
  slug from being spent on a relabelling.** The same screen licensed the price-impact tilt at rho
  +0.912, which was declared in the candidate file as a refinement rather than an independent
  mechanism *before* it ran.

- **[Measured 2026-10-07, nightly] FIVE OF SIX v1 LEG SIGNS AND LEVELS DO NOT SURVIVE THE
  POINT-IN-TIME PANEL, AND ONE INVERTS.** Train, 251 month-ends, cross-sectional IC against the
  forward 21-day return, ~900 names per date:

      rev1m +0.0282 (t +3.07)   mom12_1 +0.0128 (t +0.96)   lowidio +0.0088 (t +0.78)
      consistency +0.0043 (+0.41)  volshock +0.0012 (+0.21)  size_dv -0.0021 (-0.25)
      lowvol_pk -0.0028 (-0.20)    seas -0.0142 (t -2.01)

  **The same-calendar-month seasonal is significantly NEGATIVE here, i.e. inverted against the
  sign v1 traded it in** [**CORRECTED 2026-10-15: this measured a MISALIGNED score and is
  not evidence about the published effect.** `features.seasonal_same_month_return` publishes, on
  the last trading day of month *m*, the average of past month-*m* returns -- the month that has
  just ended, not the month a book formed then will hold. Rebuilt properly aligned the seasonal is
  a region-matched **null** (+21.7 bps/63d, t +1.78); the helper's version reads t +3.15 and the
  two are orthogonal (rank rho -0.086). See journal F3, 2026-10-14/15.] — the sharpest single piece of evidence that v1 leg signs do not carry
  over, and it is deliberately *not* traded in its new sign, because flipping a sign because the
  number came out that way is fitting the screen. Low-vol and low-idiosyncratic-vol are **one
  object** (rho +0.82) and both are nulls, matching fifteen v1 `range-variance` screens on 140
  names. **One important non-result: 12-1 momentum's +0.0128 / t +0.96 is statistically
  indistinguishable from the +0.0102 / t +0.97 the same screen gave it on the v1 universe in the
  era when it held the seat at Sharpe 1.2 — so this screen does NOT discriminate v1 from v2 for
  momentum and nothing in it licenses retiring the mechanism.** Imported ideas priced free the
  same night: Grinblatt-Moskowitz **consistency** (the count of positive formation-year blocks) is
  **+0.61 correlated with the cumulative return it was meant to be distinct from** and the
  remainder is a null; peer-basket lead-lag is a null on both signs and is at **-0.450** to own
  residual reversal, i.e. a diluted short in the one mechanism that works; the Halloween seasonal
  is right in sign (+5.44 bps/day, t +1.76) and **unresolvable in size** (a +1.097x Sharpe
  multiple before costs, ~+0.03 to +0.06 net, inside the ±0.05 construction floor).

- **[2026-10-07, nightly] THE v2 SEAT'S PRICE IS A TABLE, AND IT IS WHY A SESSION WITH TWO TRIALS
  OF BUDGET LEFT SPENT NEITHER.** From the five recorded v2 trials that reached a validation
  split:

      candidate annual val sharpe   0.70    0.80    0.90    1.00    1.10
      DSR as the next trial        0.9016  0.9271  0.9454  0.9590  0.9693
      DSR two trials later         0.8958  0.9167  0.9319  0.9438  0.9534

  **The empty seat needs ~0.95 of validation Sharpe now and ~1.05 after two more trials; the
  board's best is 0.672.** A conditioner at rho > 0.9 to the lead buys hundredths of Sharpe and
  costs everyone after it ~0.013 of DSR permanently. So the move that closes a 0.28 gap is either
  a materially different single mechanism or a genuinely decorrelated second leg — and **tonight
  produced no decorrelated leg**: every live score sits in the +0.85 to +0.99 rho band of one
  residual-reversion object, and the only mechanically different candidate is a null. **Compute
  this table before planning the back half of a session, not after it.**

## Protocol v3 learnings (fills at the next real print, drift, per-name costs, cash rate)

- **[Measured 2026-10-08, engine maintenance — not a trial] THE v2 "TRADEABLE RESIDUAL-REVERSION
  PREMIUM" DOES NOT SURVIVE REALISTIC EXECUTION.** Re-measured under v3 (train + validation,
  nothing recorded, rf = 0 pending the T-bill seed): `lv_resid_rev_illiq_tilt` 0.672 → 0.440 and
  `sa_pca_resid_reversion` 0.597 → 0.453, against an equal-weight pool at 0.452 — skill −0.01 and
  +0.00 with 90% intervals of about ±0.33, −0.28 and −0.22 at 2× costs, and negative train skill
  in both 1997–2008 and 2009–2017. They still sit at the 99th–100th percentile of their
  random-selection null, because random books churned 22× a year pay the same costs and earn
  nothing; **beating the null is not beating the pool.** The v2 entry above that calls residual
  reversion "the tradeable cross-sectional premium on the point-in-time panel" is refuted as
  stated. What carried it: fills at the close the signal was computed on (bid-ask bounce on the
  last day of a 21-day reversal), free daily rebalancing, and one flat 15 bps on books tilted
  toward illiquid, 71%-non-US, stamp-duty-paying names. Full table:
  `reports/protocol-v3-methodology.md`.

- **[Measured 2026-10-09/10, nightly — the first session to score a trial under v3] THE CHEAP
  CORNER OF v3's DESIGN SPACE IS REAL AND NEARLY FREE, AND THE TWO MECHANISMS THAT FIT IN IT ARE
  A DISGUISED BETA BET AND A PREMIUM THAT EXISTS ONLY IN NAMES YOU CANNOT AFFORD TO TRADE.**
  Two trials, both `scout`, both GATE_FAIL, both in tier 1 of the two-trial board:

      candidate                 family       train  val   skill   CI90           2x cost  turn   null %ile
      pt_lowvol_gk_quarterly    price-trend  +0.46  +0.30  -0.03  [-0.26,+0.21]   -0.05   1.3x     64%
      sa_resid_rev63_band       stat-arb     +0.52  +0.22  -0.12  [-0.32,+0.04]   -0.23  10.6x     80%
      equal-weight pool                      +0.524 +0.34     --        --           --     --       --

  **The cost result is the durable one and it cuts both ways.** A 100-name book at 1.3x annual
  turnover pays about **14 bps/yr**: doubling the liquidity tier moved its skill by 0.014, against
  the 0.22 the v2 lead lost. So v3's cost model is lethal only to books that trade, and the
  low-turnover corner is open for any future signal. But **nothing put in that corner beat the
  pool**, and the v3 pool is a harder benchmark than the v2 numbers suggest: **+0.34 on validation
  and +0.524 on train** once `RATE_US3M` is seeded and Sharpe is on excess returns (the
  methodology report's 0.452 was computed at rf = 0).

- **[Measured 2026-10-09/10, nightly] SHARPE IS FLAT IN BETA ON THIS PANEL, SO RISK-REDUCTION IS
  NOT A SOURCE OF SKILL — AND A RANK IC CANNOT SCREEN A CLAIM THAT IT IS.** The low-GK-vol
  selection delivered everything it promised on the risk axis: bottom-100 GK vol **0.614x** the
  pool's, mean 252-day beta **+0.623 against +0.983**, validation drawdown **-27.6%**. It earned
  **+4.8%/yr** while the pool earned its 0.34 on three times the beta, i.e. the return fell in
  proportion to the risk, and the null percentile was **64%** — a random 100-name book of the same
  types and regions, carrying beta ~1.0, scored the same Sharpe. **The low-volatility anomaly is
  absent here**, and with it the whole class of de-risking constructions (consistent with v1's
  three de-risking overlays and v2's low-vol IC null, now for a reason rather than by coincidence).
  **The methodological half is the more transferable half.** The trial was built on a flat
  cross-sectional IC (-GK vol against the forward 63-day return: **+0.0005, t +0.04**), read as
  "the low-vol end earns the same money". A **rank** correlation is scale-free in exactly the
  dimension the hypothesis turned on: a flat IC is equally consistent with the anomaly and with
  plain CAPM. **Screen a magnitude hypothesis on the slice's excess in BPS, its BETA, and its
  TURNOVER together.** That triple ended three of the four candidates this session declined before
  writing them, where the rank IC had passed one of them through.

- **[Measured 2026-10-09/10, nightly] RESIDUAL REVERSION'S GROSS ALPHA IS THE SAME SIZE AS ITS OWN
  v3 COST BILL, AND THE PREMIUM IS NOT AVAILABLE IN NAMES THAT ARE CHEAP TO TRADE. THE MECHANISM
  IS CLOSED, NOT JUST ITS 22x CONSTRUCTION.** The v3 audit retired `sa_pca_resid_reversion` (21-day
  formation, top 30, monthly, 22x turnover). Tonight re-engineered it for v3 — 63-day formation
  (which F4 shows dominates 21-day on both the IC, +0.0288 vs +0.0223, and the top-100 level,
  +38.3 vs +35.2 bps/63d, while decaying more slowly), 100 names, and a retention band — and got
  **train skill -0.001**: 21 years of dead heat. The 2x-cost stress prices the bill at **~0.11 of
  Sharpe (~180 bps/yr)**, so gross train skill was about +0.11 and net is zero. Then the liquidity
  cut, which answers the rider the 2026-10-07 entry left open in as many words:

      candidate pool        names  turn/yr  tier bps/side  taxed buys  fwd21 exc    t     net bps/yr
      whole eligible pool    498     3.15        21.7         0.09      +22.2    +3.03      +121
      liquid half (by ADV)   284     1.97        17.4         0.08       +1.9    +0.24       -51
      illiquid half          284     2.06        24.3         0.15      +17.6    +1.89      +102
      illiquid quartile      202     0.67        28.1         0.33       -4.4    -0.26       -97

  **Restricting to the liquid half halves the cost and deletes 91% of the gross excess.** And the
  illiquid corners are not the other answer: the whole pool's excess **exceeds both halves'**,
  because a top-100 drawn from 498 candidates reaches a more extreme tail than one drawn from 284
  — **a liquidity split on a fixed book size is confounded with tail depth**, which is the same
  axis that decided the 2026-10-07 pair. Both restrictions were declined on arithmetic. Note also
  that F4's level screen has **momentum's top-100 slice losing 11-20 bps per 63 days at every
  horizon from 21 to 252 days** on this panel, a stronger negative than v2's IC screen.

- **[Measured 2026-10-09/10, nightly] THE NO-TRADE BAND IS THE ONE CONSTRUCTION THAT PAID, AND IT
  IS NOT A COST/SIGNAL TRADE-OFF.** v3 charges proportional costs, and under proportional costs the
  optimal policy is to trade the minimum that keeps the book inside a band (width ∝ λ^(1/3)), not
  to trade to target — the aim-portfolio partial-move rule already in `research/` solves the
  *quadratic*-cost problem, a geometry v3 does not have. The long-only discrete version is a
  retention buffer: hold the top K, keep a held name while it is inside the top B. At K = 100 on
  the monthly grid, B = 200 cut name turnover **42%** (5.43x → 3.15x/yr) and **raised** the held
  book's train excess from **+17.5 to +22.2 bps/21d** (t +2.32 → +3.03): the names a band declines
  to sell are names whose score has decayed but not reversed, and churning them was paying to
  replace a good holding with a marginally better one. **Carry the band onto any future signal.**
  Two riders. A very wide band (B = 800, 0.17x turnover) produces a near-static book whose monthly
  observations are one draw repeated — its +182 bps/yr is an artifact, and the same
  autocorrelation inflates every row of such a table, so read those t-statistics as upper bounds.
  And **a name-overlap screen is a LOWER BOUND on the turnover you are charged**: F6 predicted
  3.2x one-way, the engine charged 6.6x on train (the metric counts both sides — reconciled) and
  **10.6x on validation**, because 2018-2023 name churn ran **68% above train's** on a panel three
  times as wide. Drift correction was not the gap (6.6x reported against 6.3x of name churn leaves
  ~0.3x/yr), so emitting a full equal-weight row monthly is nearly free. **Pre-register turnover as
  a range with the wider split's churn in it.**

- **[2026-10-09/10, nightly] TWO STRUCTURAL FACTS ABOUT THE v3 GATES THAT SHOULD STOP TWO WHOLE
  CLASSES OF CANDIDATE BEFORE THEY ARE WRITTEN.** (i) **v3 measures Sharpe on returns in excess of
  T-bills and the benchmark pool is fully invested, so a cash position forfeits the equity premium
  the pool keeps earning.** Any timing construction therefore starts a long way behind: a book in
  cash nine months a year needs several times the active return to reach +0.34. This is what makes
  `seasonality-calendar` mostly unreachable *as a timing family* — including the real effect found
  tonight, that the 63-day residual-reversal book earns **+43.9 bps in the month after a
  quarter-end (t +3.32, n 82) against +9.4 bps in other months (t +0.99, n 164)**, which is a flow
  concentration worth knowing and is not a trade. The way into that family is a cross-sectional
  seasonal on a fully-invested book, and v2 already measured the same-calendar-month version as
  significantly *inverted* here. (ii) **A near-full-pool EQUAL-WEIGHT book cannot clear a null gate that
  randomises its own names** [**CORRECTED 2026-10-15 -- the word EQUAL-WEIGHT was missing and the
  general claim is false.** `benchmarks.random_null_v3` draws each entered name's substitute from
  the eligible *unused* names of the same type and region, so a candidate that enters every
  eligible name gets replicas that are within-region **permutations of its weight vector**. A
  permutation of an equal-weight book is the identity (measured null sd 0.0032); a permutation of
  a non-uniform one is not, and null dispersion rises monotonically in the tilt weight (0.0060 /
  0.0135 / 0.0236 at kappa = 0.1 / 0.3 / 0.6), carrying the percentile to 78 / 98 / 100%. So
  `portfolio-learning` is **NOT** closed by this gate, and a pool-plus-tilt blend is a legal,
  gradable candidate. See journal F8, 2026-10-14/15.]: a random relabelling of ~1,000 eligible names is approximately the
  same book, so the null distribution collapses onto the candidate and the percentile sits near
  50%. Any `portfolio-learning` or index-tracking-drag proposal has to be concentrated enough for
  the null to have something to randomise, which is a real design constraint and not a detail.

- **[2026-10-09/10, nightly] ONE EXTERNAL FINDING PRICED AND CLOSED: COMMON IDIOSYNCRATIC
  VOLATILITY BETA IS A NULL ON THIS PANEL.** Built to the note's own recipe (monthly CIV as the
  cross-sectional mean of firm-level residual variance, innovations as first differences, CIV-beta
  from a trailing 60-month regression of monthly returns on CIV **and** market-variance
  innovations jointly), 215 train month-ends, median 327 names: IC **+0.0099 (t +0.99)**,
  lowest-100 slice excess **+8.8 bps/21d (t +0.81) = +105 bps/yr gross**, market beta of the slice
  **+1.004 against +0.989** (so genuinely *not* a beta bet, unlike the low-vol book), rank
  autocorrelation **+0.969** and turnover **0.92x/yr** (so ~44 bps/yr of cost — it does sit in the
  free corner). Declined: ~60 bps/yr net is inside this lab's construction floor, and the sign
  **inverts across the train sub-periods** (-6.8 bps in 1997-2008, +24.6 in 2009-2017) against a
  gate that is on 1997-2017 as a whole. The note's own first caveat predicted the reason: CIV is a
  cross-sectional *average* of idiosyncratic variance, and over 327 large-cap index members that
  average is a portfolio residual, not a universe-wide state. **A literature-derived factor whose
  construction needs a broad panel should be screened for panel width before it is screened for
  signal.**

- **[Measured 2026-10-13/14, nightly] WHOLE-POOL EXCESS AND REGION-MATCHED EXCESS ARE DIFFERENT
  STATISTICS AND THEY DISAGREE IN BOTH DIRECTIONS; READ EVERY SCREEN BOTH WAYS OR THE SCORE AND THE
  GEOGRAPHY STAY WELDED TOGETHER.** v3's random-selection null is **region-matched**; the skill
  statistic is against the whole equal-weight pool, which is **76% US on train — 97% before 2009
  and 48% after**, because the eight non-US indices only join in 2009. So a score correlated with
  listing region produces a book whose excess over the pool is partly geography, and only the null
  prices it. Top-100 slice, forward 63-day excess, 211-222 train month-ends:

      score (slice)          vs whole pool       region-matched     turn/yr   US%
      seasoning_days top      +43.2 (t +3.12)    +5.3  (t +0.66)      0.01   100%
      amihud126      top      +18.3 (t +0.93)   +46.8  (t +3.23)      0.25    50%
      amihud126      bot      -39.4 (t -2.24)   -63.5  (t -3.97)      0.11    92%

  **Both errors are live.** "Hold the longest-standing index members" is the best-looking score ever
  screened here under v3 and is **100% US on all 222 dates** — pure geography, declined free. The
  illiquidity premium is the inverse: real within-market, *hidden* by the whole-pool comparison
  because an unconstrained illiquidity sort is half non-US against a three-quarters-US pool and pays
  for the premium with an opposite-signed geography bet. A candidate can neutralise the axis without
  the region table: `volume` is not forward-filled, so a name's non-print days are its listing
  market's holidays, and grouping the eligible names on that trailing fingerprint
  (`strategies/lib/calendar_peers.py`) recovers it at **0.94-0.96** name-weighted purity. Mask to
  the eligible set **before** deriving the grouping, or its anchors depend on the visible frame's
  column count — the 2026-10-07 leak.

- **[Measured 2026-10-13/14, nightly] THE WITHIN-MARKET PRICE-IMPACT PREMIUM IS REAL ON TRAIN,
  ABSENT ON VALIDATION, AND THE NULL IS WHAT PROVED IT BY SPLITTING THE BOOK INTO GEOGRAPHY AND
  SELECTION.** `lv_illiq_peer_neutral_band` (126-day Amihud, calendar-peer quotas, K=100, top-200
  retention band, monthly) measured **+94.2 bps/63d at t +5.75** on train, positive in both
  sub-periods, and scored **train skill +0.084** — the first positive train skill on the v3 board.
  On validation it sat at the **0th percentile of 200 region-matched replicas**: null median
  **+0.424** against a pool at **+0.337**, candidate **+0.285**. The decomposition is the finding:
  matching the pool's region mix was worth about **+0.09** of Sharpe and selecting on illiquidity
  inside that frame gave back about **0.14**. Not a cost result (2x costs move skill by 0.005), not
  a delisting artifact (the 30% haircut moves it by 0.000, and 0.000% of holdings' series end within
  63 days on train), and not data dust (the slice's trailing median dollar volume is $18-28M/day,
  10th percentile $6.6M). **`zero_days_126` (Lesmond-Ogden-Trzcinka zero-return days, +28.2 bps/63d,
  t +2.39 region-matched) is the same mechanism in a different costume and is refuted with it.** Do
  not flip the sign to trade the liquid half: validation came out that way, and choosing a sign
  because the number did is what the v2 inverted-seasonal entry already refused.

- **[Measured 2026-10-13/14, nightly] THE BENCHMARK IS A PURE TILT: ITS REBALANCING CHANNEL IS ZERO,
  AND NEITHER EQUALITY NOR CONSTANCY IS WORTH ANYTHING. THE WHOLE WEIGHTING AXIS IS DEAD.** The pool
  is monthly-restored equal weight over every eligible name, run through **the same execution model
  and costs as a candidate** (so there is no fill or cost asymmetry to chase). Four train books:

      book                                           sharpe  ann ret  turn/yr  cost/yr
      EW restored monthly  [the protocol's pool]      +0.524  +10.33%     0.89    0.22%
      held from one EW start, drifting                +0.569  +11.16%     0.05    0.01%
      EW restored once a year                         +0.456   +8.89%     0.32    0.08%
      FIXED UNEQUAL weights, restored monthly         +0.529  +10.44%     0.90    0.22%

  The channel is **-0.71%/yr (t -0.49)** against buy-and-hold and **+1.38%/yr (t +1.36)** against
  annual restoration — indistinguishable from zero in both directions, so relative prices among
  eligible large caps do not mean-revert at the rebalance horizon here and the published two-fifths
  attribution does not transfer. A *fixed unequal* vector on the same grid scores the same as equal
  weight (**+0.10%/yr, t +0.56**). And **concentration is flat too**: random region-proportional
  books at K = 25, 50, 100, 200, 400 all score within **±0.03** of the pool. So the train-skill gate
  cannot be cleared without real selection, the pool's own cost bill is only 0.22%/yr (a
  low-turnover candidate competes cost-neutrally), and any "hold more/fewer names, more/less evenly"
  operator is unmeasurable here. **Caveat on method**: a book-size study on this panel must cap K at
  the eligible count rather than skip dates with fewer than K names — the panel runs 139 eligible
  names in 1997 to 906 in 2017, and skipping produced a spurious non-monotone table before the fix.

- **[2026-10-13/14, nightly] THE v3 GATE SET ADMITS EXACTLY ONE KIND OF CLAIM — CROSS-SECTIONAL NAME
  SELECTION WITHIN REGION — AND THIS IS DERIVABLE WITHOUT A MEASUREMENT, SO IT SHOULD STOP THREE
  CLASSES OF CANDIDATE BEFORE THEY ARE WRITTEN.** `benchmarks.random_null_v3` replaces each name a
  candidate *enters* with one of the **same type and, for stocks, the same listing region**, and
  keeps the candidate's **schedule and weight vectors**. Therefore: (i) **region rotation, country
  momentum and cross-region lead-lag are matched move-for-move by their own null** and can never
  move the percentile off ~50%, whatever they earn against the pool — only *within*-region lead-lag
  is reachable, and v2 already measured peer-basket lead-lag as a null on both signs and at -0.450
  to own residual reversal; (ii) **a timing edge is shared by the replicas** too, while the skill
  statistic charges cash against a fully-invested pool, so timing loses at both gates at once;
  (iii) **weighting and breadth buy nothing** (previous entry). What is left is selecting *which*
  names, inside region and type.

- **[2026-10-13/14, nightly] THE STANDING SCREEN TRIPLE NEEDS A FOURTH COLUMN: THE SLICE'S OWN
  VOLATILITY. A LEVEL PREMIUM PASSES A bps SCREEN AND FAILS A RATIO GATE.** The triple adopted on
  2026-10-10 (excess bps / beta / turnover) passed `lv_illiq_peer_neutral_band` through on an excess
  that was positive in **both** train sub-periods in bps (+44.5, +144.5) while its train *skill* was
  **-0.04 in 1997-2008** against +0.11 in 2009-2017. The tell was visible in the screen and not
  looked at: the excess was **flat in horizon at ~1.3 bps/day** (+25.9 at 21 days, +81.7 at 63,
  +164.8 at 126), which is the signature of a risk premium rather than a forecast, and a premium
  earns more *and* risks more. Beta was no help — it was 0.94. **Report the slice's annualised
  volatility as a ratio to the pool's alongside the excess, and treat flatness in horizon as a
  warning that the gate will refuse what the screen accepted.** One thing that did work: a turnover
  **range** pre-registered with the wider split's churn in it (0.2-1.5x/yr predicted, 1.31x charged)
  — the first time this lab's turnover pre-registration was not a lower bound.

- **[Measured 2026-10-13/14, nightly] `statistical-learning`'s HEADLINE QUESTION, ANSWERED FOR FREE:
  A PENALISED LINEAR COMBINATION OF INDIVIDUALLY-NULL FEATURES IS ITSELF A NULL HERE.** A
  walk-forward ridge (alpha 10, quarterly refit, 63-day horizon) over seven features — 126-day
  Amihud, 252-day and 21-day return, 126-day volatility, 252-day skewness, dollar-volume trend,
  Parkinson/close-to-close — each z-scored **within peer group over the eligible names only** and
  trained on the **peer-group-demeaned** forward 63-day return, scores rank IC **+0.0066 (t +0.28,
  n 62)** and a top-100 region-matched excess of **+18.7 bps/63d (t +0.33)**. The sign ordering is
  right and the size is nothing, which is the measured version of "the legs give a combiner little
  to combine". **A mechanical trap worth one line**: the frames handed to
  `walkforward.walk_forward_scores` must live on the **price calendar**, because it uses row
  positions in `target.index` as its clock — a sparse month-end frame makes its embargo count
  *months* instead of days, which is the same class of confound that spoiled the v2 `sl_ridge_six_*`
  trials. A first draft here made that error and produced one scored date.

- **[Measured 2026-10-14/15, nightly] THE REGION-MATCHED NULL PERMUTES A CANDIDATE'S WEIGHT VECTOR
  WITHIN REGION, SO NULL POWER IS CONTINUOUS IN HOW CONCENTRATED THE BOOK IS — AND A POOL-PLUS-TILT
  BLEND IS A LEGAL CANDIDATE THAT CAN CLEAR THE NULL GATE AND TIE THE POOL AT THE SAME TIME.** This
  supersedes the 2026-10-09/10 claim corrected above. Books `w(k) = (1-k)*pool + k*tilt`, 2010-2017,
  40 draws, tilt = 126-day Amihud top-100:

      book          names   own SR   null median   null sd   null p90   percentile
      pool (EW)       809    +0.888      +0.895     0.0032    +0.899         0%
      blend k=0.1     809    +0.888      +0.886     0.0060    +0.894        78%
      blend k=0.3     809    +0.869      +0.849     0.0135    +0.867        98%
      blend k=0.6     809    +0.807      +0.764     0.0236    +0.794       100%
      pure tilt        99    +0.702      +0.623     0.0398    +0.659       100%

  **The two gates pull in opposite directions in `k`**: the null percentile is maximised at `k = 1`
  and decays toward 50% as `k -> 0`, while skill against the pool rises as `k` falls whenever the
  tilt loses to the pool. The `k = 0.3` row is the existence proof that both can hold — **+0.869
  against a pool at +0.866 at the 98th percentile of its own null**. Research `#250` had the
  tension right and the mechanism wrong (it is a smooth decay, not a collapse). **The precondition
  is exact and is the thing to search for: a tilt that BEATS ITS OWN NULL AND LOSES TO THE POOL on
  validation.** A blend cannot rescue a leg that fails its own null. The v3 board's best validation
  null percentiles are 80% (`sa_resid_rev63_band`) and 75% (`pt_decade_reversal_peer_neutral`), so
  nothing qualifies yet. Note the shape `lv_illiq_peer_neutral_band` had on *train* was exactly
  this one; finding it on validation is the open problem.

- **[Measured 2026-10-14/15, nightly] THE NULL MEDIAN'S POSITION RELATIVE TO THE POOL IS A FREE,
  SIGNED READ ON A BOOK'S GEOGRAPHY, AND THE SELECTION TERM IS WHAT IS LEFT — QUOTE BOTH WITH EVERY
  TRIAL.** [**PARTLY CORRECTED 2026-10-16 — the split is real but the term is misnamed
  and the three rows below are contaminated.** The null's replicas inherit the candidate's
  *schedule*, so they inherit any period in which the candidate holds nothing, while the pool is
  fully invested from the first day of train. For a score with a long formation window the
  "geography" term is therefore mostly the candidate's own un-invested warm-up: trial #5's -0.090
  was **80-90% three years of cash**, and scored from its own first emitted row the same book reads
  geography -0.018 and train skill +0.115 rather than +0.033. Re-read all three rows below against
  their candidates' first emitted rows before treating any of them as a region effect. See journal
  F3, 2026-10-15/16.] Every v3 trial already prints its null median and the pool's Sharpe, so the split costs
  nothing: `geography = null_median - pool`, `selection = candidate - null_median`. Three trials now:

      trial                             pool   null med   geography   selection   percentile
      lv_illiq_peer_neutral_band       +0.337    +0.424      +0.087      -0.139        0%
      rv_arbrisk_peer_neutral          +0.337    +0.283      -0.054      -0.179        0%
      pt_decade_reversal_peer_neutral  +0.337    +0.297      -0.040      +0.034       75%

  **The geography term has come out with both signs and no whole-pool train screen predicted either
  one.** The third row is **the first positive selection term v3 has recorded on validation**, which
  is why a dead-heat skill of -0.006 is a better result than it looks. Note that a calendar-peer
  quota does *not* make the geography term zero: it matches the book's region mix to the eligible
  panel's, and the pool is that panel equal-weighted, so the residual is the interaction between
  region weights and within-region returns over the scored window.

- **[Measured 2026-10-14/15, nightly] THE FULL STANDING PRE-TRIAL SCREEN HAS NOW PASSED THREE
  CONSECUTIVE BOOKS THAT VALIDATION REFUSED, AND ON ONE NIGHT IT ORDERED TWO OF THEM BACKWARDS. READ
  IT AS A FILTER AGAINST RELABELLINGS, NOT AS EVIDENCE OF SKILL.** The screen is now six columns —
  region-matched excess on both sides, slice beta, slice volatility as a ratio to the pool's,
  turnover, the relabelling rho against every refuted score, and (new) the train appraisal ratio
  `AR = alpha/sigma_eps` against the pool. Tonight the candidate with the **stronger** sheet
  (`arb_risk`: +27.4 bps/63d at t +2.24, whole-pool and region-matched agreeing to 0.1 bps so no
  geography component at all, beta 0.90, vol 0.92x, AR +0.38, rho <= +0.17 to all three refuted
  objects) landed at the **0th** percentile, and the weaker-looking one at the **75th**. **Two
  specific corrections fall out.** (i) **Flatness of the excess in bps per day across horizons does
  NOT predict the null percentile** — a hypothesis formed mid-session and refuted inside it, since
  both candidates were flat (0.4-0.5 and 1.1-1.4 bps/day across 21-252 days) and landed 75
  percentile points apart. Keep the 2026-10-13 reading of flatness as what it was: a warning that a
  level premium will be judged by a ratio gate. (ii) **A positive train appraisal ratio bounds the
  TRAIN prize and says nothing about validation**: research `#249`'s formula priced `arb_risk`'s
  train prize at ~0.10 of Sharpe and its validation skill came in at **-0.23**. The screen's
  demonstrated value is the one thing it has actually delivered twice — catching a score that is a
  refuted mechanism in costume before a trial is spent on it.

- **[Measured 2026-10-14/15, nightly] COMBINING LEGS DOES NOT CANCEL TURNOVER ON THIS PANEL; IT ADDS
  36% TO THE MEAN LEG'S CHURN.** One-way name churn per year, K=100 region-quota books, monthly, no
  band, train: `arb_risk` 1.35, `decade_rev` 0.87, `amihud126` 0.86, `mom252` 2.58, `low_vol126`
  1.39; mean of the legs **1.41**; the equal-weight z-score combination **1.91**; ratio **1.36**.
  Chen-Velikov's limitation note argues combining helps *particularly through trading costs* because
  the legs' trades partly offset at the name level; here the sign is the other way, because the
  combined score's top-100 is a shifting compromise that no single leg's ranking holds still. So the
  2026-10-13 finding that a combiner has nothing to combine on the **signal** side is not rescued on
  the **cost** side, and research `#253` is closed. Rider: measured at fixed K with no band on the
  legs; banding each leg before combining is the one untested way the sign could move.

- **[Measured 2026-10-14/15, nightly] FOUR MORE FREE-OHLCV SCORES PRICED TO NULLS REGION-MATCHED,
  AND TWO OF THEM CLOSE A FAMILY EACH.** Top or bottom 100, forward 63-day region-matched excess,
  249 train month-ends: **Blitz-Huij-Martens residual momentum** +6.4 (t +0.29) *and* rank-correlated
  **+0.903** to the raw 12-1 momentum already measured as a null here, so it is a refinement of a
  null rather than a new mechanism and the momentum lineage has no variants left; **Hou-Moskowitz
  price delay** (1 - R2(contemporaneous) / R2(+4 weekly market lags), 104 weeks) -12.2 (t -0.70),
  which was `lead-lag-spillover`'s last reachable sub-mechanism after the 2026-10-13 structural
  argument closed region rotation, so that family is now closed on measurement too; the
  **Lo-MacKinlay variance ratio** +5.3 (t +0.32); and the **turn-of-month differential** +21.5
  (t +1.77). **One of them is the cleanest demonstration of the geography lesson yet**: average peer
  correlation reads -44.9 at t -2.43 against the whole pool and **-8.7 at t -0.54 region-matched**,
  so the whole apparent signal was the region mix — and it is also the control proving arbitrage
  risk is not low-comovement in costume, since the *level* of comovement is a null while the
  unhedgeable *share* was not.

- **[Measured 2026-10-15/16, nightly] THE "GEOGRAPHY" TERM IS MOSTLY A CANDIDATE'S OWN UN-INVESTED
  WARM-UP, AND HOLDING THE POOL UNTIL THE SCORE EXISTS IS A FREE OPERATOR WORTH 0.07 OF TRAIN
  SKILL.** The null's replicas keep the candidate's schedule; the pool is fully invested from
  1997-01-01. Any score needing a long formation window is therefore scored **in cash** over its
  warm-up against a fully-invested benchmark, and the whole of that lands in `null_median - pool`.
  Same book, three scorings:

      scoring                                   sr    pool   skill  null med  geography  selection
      trial #5 as it ran (window from 1997)   +0.556  +0.524  +0.033   +0.434    -0.090    +0.123
      same book, from its own first row 2000  +0.601  +0.486  +0.115   +0.469    -0.018    +0.133
      pool held during warm-up, from 1997     +0.628  +0.524  +0.104   +0.514    -0.010    +0.114

  **Do both things from now on**: emit the equal-weight eligible pool on dates where the score does
  not yet exist (causal, free, +0.071 of train skill for -0.009 of selection), and report train
  skill from the candidate's own first emitted row alongside the protocol's number. Scope: this
  **cannot** change a validation verdict — a long-window score is formed on every date in
  2018-2023, so the branch never fires there — so it is a train-gate and train-screen correction,
  and `min_train_skill = 0.0` is a hard gate. The 2026-10-09/10 entry "a cash position forfeits the
  equity premium the pool keeps earning" was written about *timing*; it applies to warm-up too and
  nobody had applied it. **Method rider, and it is how this was found**: a control book that looked
  like a free +0.108 of skill from a pure data-availability filter turned out to hold *identical*
  names to an existing measurement that scored 0.19 lower, the whole gap being three years of cash.
  Reconcile a surprising control against a measurement you already have before believing it.

- **[Measured 2026-10-15/16, nightly] RISK WEIGHTING INSIDE A SELECTED SLICE: THE GATE HALF WORKS,
  THE SIGNAL HALF IS TRAIN-ONLY. A PERMUTATION-MILD WEIGHT TILT IS FREE AT THE NULL, AND THERE IS
  NOTHING TO SPEND IT ON.** Research `#260` argued that v3's null copies a candidate's weight
  *vector* onto permuted names, so a vector fitted to the names actually held cannot be imitated.
  Built and measured. Train, same 100 names and dates, only the vector changing:

      weight vector inside the slice      sr     skill   null med   null sd   selection   margin
      equal weight [baseline]           +0.628   +0.104    +0.514    0.0213     +0.114    +0.096
      1/sigma (126d)                    +0.644   +0.120    +0.499    0.0375     +0.144    +0.100
      1/sigma^2                         +0.665   +0.141    +0.514    0.0584     +0.151    +0.088
      1/sigma floored at the slice p20  +0.644   +0.120    +0.507    0.0210     +0.137    +0.121

  **What the null's dispersion responds to is the vector's TAIL, not its mild non-uniformity.**
  Unfloored `1/sigma` puts 9.4% of the book in its largest name and leaves 33.4 effective names of
  100; floored at the slice's own quintile it is 1.2% and 100.0, the null `sd` drops back to the
  equal-weight floor, and the skill gain is kept — so the floor converts that gain into gate margin
  (+0.121 against +0.096). **That half then transferred**: on validation the floored book's null
  `sd` is **0.0577** against the equal-weight version's **0.0554**. **The signal half did not.**
  Train selection +0.114 -> +0.137 against validation selection +0.034 -> **+0.014**; train skill
  +0.104 -> +0.120 against validation skill -0.006 -> **-0.039**. Risk weighting inside a slice is
  worth +0.016 of train skill and **-0.033 of validation skill** here, so `#260` is closed — and
  `1/sigma^2`, **the largest train skill ever recorded under v3 (+0.141)**, is the cell that decayed
  worst. Two riders. The staleness explanation for the unfloored tail is **wrong**: sigma recomputed
  on printing days only (`volume` is not forward-filled, so a NaN is a non-print) reproduces the
  naive book to three decimals, because print coverage of the eligible names is 1.00 / 0.97 / 0.97
  in 1997 / 2008 / 2017 — this panel is large-cap index members and it is not stale. And the
  2026-10-13 entry "THE WHOLE WEIGHTING AXIS IS DEAD" was measured with *unfitted* vectors on the
  *whole pool*; a fitted vector inside a selected slice does move train skill, which that test could
  not see. The axis is dead out of sample, not dead on train.

- **[Measured 2026-10-15/16, nightly] THE CLEANEST PAIRED PROOF THAT A TRAIN SCREEN CARRIES NO
  INFORMATION ABOUT VALIDATION, AND THE RULE THAT REPLACES IT: THE OPERATOR THAT ADDS THE MOST
  TRAIN SKILL DECAYS THE FASTEST.** Four consecutive nights have ended with "a clean screen is not
  evidence", each comparing two *different* books. The sixth v3 trial compares two books with
  **identical names on identical dates** differing in one operator, so geography (-0.053 against
  -0.040), tail depth, turnover (2.8x against 2.7x), the delisting haircut (0.000 in both) and cost
  (2x costs move skill 0.028) are held fixed by construction. Train selection decay to validation:
  **3.4x for the equal-weight vector, 9.8x for the weighted one.** Stop reading a larger train
  number as a better candidate; read the *increment* a new operator adds on train as the part most
  likely to be window-fitting.

- **[Measured 2026-10-15/16, nightly] THE GATE'S BAR, CALIBRATED: A CANDIDATE NEEDS A TRAIN
  SELECTION TERM NEAR +0.24 TO EXPECT TO CLEAR THE VALIDATION NULL GATE, AND NOTHING THE LAB HAS
  BUILT REACHES HALF OF IT.** [**RETIRED AS A QUALIFICATION RULE 2026-10-16/17 — the window-length
  arithmetic below is right and the bar built on top of it is not.** The `1.28*sd` hurdles and the
  2.3-2.5x train-to-validation `sd` ratio are sampling facts and stand. The step from there to a
  required train selection term used a 3.4x decay measured on ONE paired comparison; across all
  seven recorded v3 trials train skill and validation selection correlate **-0.345** (Spearman
  -0.571, OLS slope -0.70, SE 0.856, n 7), so the quantity the bar is stated in does not predict
  the outcome the bar predicts. Do not pre-register against it. See journal F6, 2026-10-16/17.] The null's `sd` is a *sampling* quantity in the length of the scored
  window and nothing a candidate controls: **0.045-0.062 on validation across six trials against
  0.021-0.024 on train at the same K**, a 2.3-2.5x ratio of which `sqrt(21/6) = 1.87` is pure window
  length. So the validation hurdle `1.28*sd` is **~0.070** where train's is **~0.027** — the
  validation gate is intrinsically ~2.5x harder than the train version of itself, before any signal
  decays. With the measured selection decay of 3.4x that puts the required train selection term near
  **+0.24**; the v3 record's best is +0.151 (and it decayed worst) and its best *transferring* one is
  +0.114. **Pre-register against this bar before writing a file.** Companion reporting rule from
  research `#257`/`#261`(b): quote the gate as a Monte Carlo p-value `(n_at_least_as_good + 1)/(N + 1)`,
  which with `N = 200` resolves no finer than `1/201`, and quote the null `sd` beside every
  percentile as that window's opportunity set. Restated that way the six-trial board's best null
  result is **p = 0.209** and "75th percentile" is **p = 0.254** — one strong refutation, one weak
  refutation and four dead heats, not a search being unfairly gated.

- **[Measured 2026-10-15/16, nightly] THE CONSTRUCTION AXIS IS CLOSED FROM FIVE DIRECTIONS: THE
  MARGIN OVER THE GATE IS MAXIMISED BY WHAT THE LAB ALREADY DOES.** (i) **Book size.** The null `sd`
  falls as `npos^-0.77` (0.0369 / 0.0241 / 0.0140 / 0.0079 / 0.0043 at K = 50 / 100 / 200 / 400 /
  800) but the selection term falls faster (+0.103 / +0.123 / +0.061 / +0.007 / -0.023), so the
  margin peaks at **K = 100** and the hypothesis that a wider book buys an easier gate is refuted.
  The selection term is also **non-monotone** — K = 50 is worse than K = 100, so the very top of a
  sort is not its best part. (ii) **Weight magnitude** and (iii) **weight tail**: the entry above.
  (iv) **Time conditioning.** The fully-invested seasonal that `seasonality-calendar` was supposed to
  be reachable through — the pool in off-months, a residual-reversal tilt in the month after a
  quarter-end, where the lab had measured +43.9 bps against +9.4 — **raises** turnover (10.91x ->
  11.29x), because entering and leaving a ~500-name base four times a year costs more than the eight
  monthly rebalances it replaces; every variant has negative skill and a worse margin than always-on.
  Residual reversal stays closed and this route into the family is closed with it. (v) **Secondary
  selection.** A secondary criterion at fixed K is necessarily a *shallowing of the primary sort*:
  keeping the 100 least mutually-correlated of the top 200 lowered book volatility 7% and lowered the
  null median 0.029 — both predicted effects, so the mechanism is real — and still lost 0.068 of
  skill to the straight top-100 against at most 0.030 bought back. **This is the third time the
  tail-depth confound has decided a construction here** (the 2026-10-07 pair; the liquidity-half
  split of 2026-10-09/10; this), so it is now a standing screen: **price the depth loss of any
  secondary criterion before building it.**

- **[Measured 2026-10-16/17, nightly] BIRRU'S CROSS-SECTIONAL WEEKDAY MOOD EFFECT IS REAL ON THIS
  PANEL — SEVEN OF SEVEN LEGS IN THE PRE-SIGNED DIRECTION — AND IT IS REAL ONLY AT THE LEVEL OF THE
  CHARACTERISTIC. THE SAME MECHANISM MEASURED ON A NAME'S OWN RETURNS IS NOISE.** Daily active
  return of region-quota K=100 books against the equal-weight pool, by weekday, 1085 Mondays, gross,
  sign fixed in advance by which leg holds the speculative names:

      book (long leg)        predicted    all    Mon   rest   Mon-rest      t    beta  alpha/d  Mon alpha
      low ivol126            Mon > rest  -0.70  +3.93  -1.85    +5.78    +3.60   0.73   +0.62     +4.01
      low MAX21              Mon > rest  -0.52  +3.50  -1.52    +5.02    +3.24   0.72   +0.83     +3.59
      near 52w high          Mon > rest  -1.00  +4.51  -2.37    +6.87    +4.22   0.75   +0.22     +4.58
      low beta252            Mon > rest  -1.09  +4.11  -2.38    +6.49    +3.20   0.61   +0.79     +4.22
      low vol126             Mon > rest  -1.01  +4.32  -2.34    +6.66    +3.53   0.65   +0.66     +4.42
      high amihud126         rest > Mon  +1.26  +0.08  +1.55    -1.48    -1.23   1.08   +0.89     +0.05
      decade reversal (#5)   rest > Mon  +1.22  -1.11  +1.80    -2.91    -2.24   1.00   +1.20     -1.10

  bps/day. Five at |t| > 3, and two of the seven are the lab's own family leads rather than
  textbook legs — this is the first imported finding the lab has **confirmed** rather than nulled.
  **Read the `all` column through beta**: the defensive books carry beta 0.61-0.75 and Sharpe is
  flat in beta here, so their negative raw active return is the missing beta. Beta-adjusted they
  all have positive CAPM alpha (+0.22 to +0.83 bps/day) of which **Monday alone supplies +3.6 to
  +4.6** — 85-100% of a week's alpha on 20% of its days, negative on the other four. **That is the
  mechanism under "the low-volatility anomaly is absent here" (2026-10-09/10): it is not absent, it
  is Monday-localised.** And it is unreachable. The only fully-invested harvest is a rotation
  (defensive over Monday, pool the rest of the week, two rows/week), priced through v3's own
  execution model at **-1.216 Sharpe, skill -1.740, 131.7x turnover, 30.67%/yr of cost** against a
  ~300 bps/yr gross prize. Cost scales with the tilt exactly as the edge does, so it is dead at
  every kappa. The same mechanism measured on the name itself — `[mean(r|Mon) - mean(r|Tue-Fri)] /
  sd(r)`, 252d — is a null (+3.3 bps/21d region-matched, t +0.40) and scored the **worst validation
  skill on the v3 board (-0.27)** as trial #7. **Transferable: an effect can be large and
  significant in a characteristic SORT and absent in the per-name estimate of the same quantity,
  because the per-name estimate has the sampling error of its own subsample (~50 Mondays) while the
  sort averages it away. Screen which level a mechanism's prediction is sharp at before building on
  it.**

- **[Measured 2026-10-16/17, nightly] A CHARACTERISTIC OF THE FORM "X ESTIMATED ON A SUBSET OF
  OBSERVATIONS" IS X PLUS NOISE WHENEVER THE SUBSET IS A CONSTANT FRACTION AND X IS STABLE — REPORT
  ITS RANK CORRELATION TO THE FULL-SAMPLE X BEFORE ANYTHING ELSE.** Research `#265`'s mood beta
  (a univariate pool loading estimated on mood-window months only, 120-month window, min 40 obs,
  mood windows labelled calendar-free as the 2 best and 2 worst months of each **completed** year)
  comes out at mean rank correlation **+0.966 to all-month beta** and +0.453 to trailing vol126.
  The note's own caution named the wrong quantity — it warned the subset estimator would load on
  the **volatility level**, and the larger problem is that it loads on **beta**. Its discriminating
  test, which an artifact cannot pass, then fails outright: the high-mood-beta top 100 earns +3.9
  bps/21d region-matched in high-mood months and **+16.0 in low-mood months**, same sign where
  Proposition 2 requires opposite, every cell inside noise (|t| <= 1.38, 167 month-ends). `#265`
  closed. The labelling recipe itself is sound and reusable (Jul/Aug/Sep are the months most often
  low, Feb/Apr/Oct most often high), and it is the estimator that fails, not the mood construct.

- **[Measured 2026-10-16/17, nightly] TRAIN SKILL CARRIES NO USABLE INFORMATION ABOUT WHERE A BOOK
  LANDS AT THE VALIDATION NULL GATE. THE 2026-10-15/16 BAR IS RETIRED AS A QUALIFICATION RULE, AND
  WHAT REPLACES IT IS A DISTINCTION, NOT A NUMBER.** All seven recorded v3 trials, from
  `trials.jsonl`, nothing re-run; `selection = candidate - null_median`:

      trial                            tr skill  97-08   09-17  val skill  nullmed    geo  val sel   pct
      pt_lowvol_gk_quarterly             -0.063  -0.094  -0.011    -0.033   +0.286  -0.051   +0.018   64%
      sa_resid_rev63_band                -0.001  -0.022  -0.017    -0.119   +0.169  -0.168   +0.049   80%
      lv_illiq_peer_neutral_band         +0.084  -0.035  +0.114    -0.052   +0.424  +0.087   -0.139    0%
      rv_arbrisk_peer_neutral            +0.046  +0.013  +0.105    -0.233   +0.283  -0.054   -0.179    0%
      pt_decade_reversal_peer_neutral    +0.033  -0.050  +0.023    -0.006   +0.297  -0.040   +0.034   75%
      pl_decade_invvol_floored           +0.120  +0.136  +0.034    -0.039   +0.284  -0.053   +0.014   60%
      sc_weekday_mood_band               +0.058  +0.060  +0.100    -0.265   +0.319  -0.018   -0.247    0%

      corr(train skill, validation selection) = -0.345   Spearman -0.571
      OLS validation_selection = -0.704 * train_skill - 0.036   (slope SE 0.856, t -0.82)

  **The two trials with the most train skill landed at the 60th and 0th percentiles; the two with
  NEGATIVE train skill landed at the 64th and 80th — the board's best.** With n = 7 this is not
  evidence of an *inverted* relationship and must not be read as one (it is certainly not a licence
  to minimise train skill); it is evidence that the quantity the bar was stated in does not predict
  the outcome the bar predicted. The 3.4x decay behind the bar was measured on ONE paired
  comparison of two books with identical names on identical dates: it describes that pair. Trial #7
  is the counter-example at the extreme — train selection +0.027 to validation selection **-0.247**,
  a sign inversion at ten times the train magnitude rather than a decay. The second pre-specified
  predictor, train sub-period sign agreement (flagged 2026-10-13, not invented after the fact), is
  null as well: mean validation selection -0.069 where the sub-periods agree against -0.052 where
  they disagree. No third predictor was scanned, because with n = 7 two is the honest limit.
  **THE RULE THAT REPLACES THE BAR: a train screen may REFUTE but may not QUALIFY.** Refutations
  hold — the Monday rotation's 30.67%/yr against a ~300 bps/yr prize, mood beta's +0.966
  relabelling correlation, the depth loss of a secondary criterion, a score that is a refuted
  mechanism in costume — because no validation luck overturns arithmetic. Rankings and thresholds
  do not. Seven sessions have now ended with a version of "a clean screen is not evidence"; the
  calibrated-threshold answer to that has been tried and has failed its own board.

- **[Method, 2026-10-16/17] A ROLLING STATISTIC ON A MASKED FRAME NEEDS ITS OWN `min_periods`, AND
  IT FAILS SILENTLY.** A 252-day window holds ~50 Mondays and ~200 other days, so one threshold
  either never fires on the masked frame or is meaningless on the complement. The first draft of
  the weekday score used `min_periods=150` on both and produced an all-NaN score and **zero scored
  dates** with no error. Print the scored-date count and the median scored-name count before
  reading any number off a construction of this shape — the weekday score covers a median of 325
  names against the ~500 eligible, which is itself a fact worth knowing about it. [**CORRECTED
  2026-10-19/20 — that comparison is a median against a MEAN and the coverage deficit it reports
  does not exist.** Over the 252 train month-ends the eligible count has mean **495** and median
  **328** (q10 197, q25 261, q50 328, q75 790, q90 849): the panel roughly triples in 2009 when
  eight non-US indices join, so the distribution is bimodal and the two statistics differ by 51%.
  Re-measured directly, the weekday score is scored on **99.3%** of eligible names per date
  (median 99.6%), scored median 325 against eligible median 328, and its scored subsample's US
  share is 0.759 against the panel's 0.757 — full, region-neutral coverage. **On a panel whose
  width jumps, never compare a median count to a mean count; quote the per-date ratio.** See
  journal F6/F7, 2026-10-19/20.]

- **[Measured 2026-10-17/18, nightly] THE WHOLE RISK AXIS IS WORTH NOTHING UNDER THIS PROTOCOL,
  AND THE REASON GENERALISES TO EVERY FAMILY AT ONCE: THE OBJECTIVE IS SCALE-FREE IN EXACTLY THE
  QUANTITY A COVARIANCE FIT IMPROVES.** The 2026-10-09/10 entry above records "Sharpe is flat in
  beta on this panel" from one low-volatility *selection*. Tonight measures the *weighting* half,
  on the whole eligible pool, through the full v3 execution model (train 1997-2017):

      book                              sr      skill   97-08   09-17   vol    maxDD   turn   1/HHI
      equal-weight pool [baseline]   +0.5238  +0.000  +0.000  +0.000  18.1%  -56.0%  0.89   484.7
      1/sigma, whole pool            +0.5193  -0.005  -0.002  -0.035  17.0%  -52.0%  0.84   419.5
      one-factor minimum variance    +0.5089  -0.015  -0.075  +0.139  11.4%  -32.2%  1.76   129.2
      two-factor minimum variance    +0.5216  -0.002  -0.074  +0.174  11.4%  -33.4%  2.00   127.2

  (One-factor = `Sigma^-1 1` under `Sigma = var_m·ββ' + diag(idio)` by Sherman-Morrison, idio
  floored at its 10th percentile, negatives clipped; two-factor adds the equal-weighted residual
  as a second factor by Woodbury. Both O(N) per date, ~3s for the split.) **A 37% cut in
  volatility and a 24-point cut in drawdown buy -0.015 of Sharpe.** Sharpe is on excess returns,
  gross leverage is capped at 1.0, and uninvested cash earns T-bills and so contributes exactly
  zero excess return — there is no mechanism in this protocol by which a variance reduction
  becomes the objective. **Read the general form, not the instance: this panel's risk-return line
  passes through the origin, so minimum variance, risk parity, maximum diversification,
  hierarchical risk parity and every other scheme that only moves a book along that line is a
  measured null here before any question about the null gate arises.** This closes research `#260`
  — whose rationale was that the permutation null cannot inherit a covariance fit, which is true
  and irrelevant — and it closes the risk half of `portfolio-learning`. A risk fit is still worth
  something as an *amplifier* of an alpha the book already carries (the same active return on a
  0.63x-volatility base is worth 1.6x the Sharpe), which is the only live version of the idea and
  needs an alpha first. **Anti-candidate travelling with this entry: do not re-buy a covariance
  weighting at a different estimator, factor count, shrinkage or blend weight — none of them
  changes the scale-free argument.**

- **[Measured 2026-10-17/18, nightly — ENGINE ISSUE, see the journal entry of 2026-10-18] THE
  RANDOM-SELECTION NULL'S REPLICAS ARE NOT HELD TO THE ELIGIBILITY BOUNDARY THE CANDIDATE IS HELD
  TO, AND IT IS WORTH +0.018 OF SHARPE TO THE NULL — RISING WITH HOLDING LENGTH.**
  `benchmarks.random_null_v3` scores replicas through `simulate` without the `eligible` mask that
  `run_backtest` applies to the candidate, and never re-checks a replacement after it is drawn, so
  a replica keeps holding a name after it leaves the index. Measured over train, 20 draws, with a
  hand-rolled copy of the engine's mapping loop that reproduces the engine's null median to three
  decimals:

      book                    candidate   replicas as run      replicas masked      replica weight on
                                                               to the eligible set  INELIGIBLE names
      equal-weight pool        +0.5238    +0.5419 (sd .0050)   +0.5240 (sd .0049)        4.8%
      one-factor min variance  +0.5089    +0.5130 (sd .0205)   +0.4950 (sd .0196)        3.2%

  The masked pool row *is* the candidate to four decimals, which is the identity a within-region
  permutation of an equal-weight full-pool book must satisfy and which the engine's replicas miss
  by +0.018. One-signed, for a known reason: a name deleted from an index and still priced by
  Yahoo is a survivor. And it scales with how long a name is held — region-proportional **random**
  K=100 books (no signal, only the hold varying): **-0.002** re-formed monthly, **+0.005** at six
  months, **+0.007** at twelve, **+0.017** for the pool, which holds each name for its whole
  membership spell. **Three standing consequences.** (i) The bias makes the gate harder, so no
  recorded `GATE_FAIL` is called into question — but the "geography" term read off a null median
  now has a known holding-length component inside it and is not a clean read on a book's region
  mix. (ii) **Every low-turnover operator buys its cost saving partly out of its own gate margin**
  — the retention band most of all, which cuts turnover 52% by extending holds, and whose ledger
  has never carried this. (iii) The near-full-pool blend of research `#250` faces the maximum
  handicap: its measured margin at kappa = 0.3 was +0.020 of selection and +0.017 of that is this
  artifact, so **do not build it until a human has ruled on the engine issue.**

- **[Measured 2026-10-17/18, nightly] `statistical-learning` IS ANSWERED UNDER BOTH FUNCTIONAL
  FORMS, AND IT IS THE FEATURES.** Holding every element of the 2026-10-13 ridge screen fixed —
  same seven features, same within-peer-group normalisation, same peer-demeaned forward 63-day
  target, same quarterly grid, same top-100 peer-quota equal-weight book — and changing only the
  learner to depth-3 gradient-boosted trees: **train skill -0.100** (negative in both sub-periods,
  -0.13 / -0.11), **validation skill -0.055** [-0.27, +0.10] at the **42nd** null percentile,
  against the ridge's +18.7 bps/63d (t +0.33) top-100 excess on the same inputs. The extra
  capacity bought a *worse* result, which is what fitting a null with interactions looks like.
  `program.md`'s charter question for the family — "which feature groups carry signal" — now has
  the answer *none of them, linear or nonlinear*; the uncovered cell (small neural nets) is a third
  estimator over the same null features. **Also the first v3 trial to fail a gate other than the
  null**: validation drawdown -0.4511 against the -0.45 bar, train drawdown -63.1% against the
  pool's -56.0%. A learned top-100 book is *more* drawdown-prone than the pool, so the
  diversification gates are reachable and "only the null binds" is no longer true.

- **[Method, 2026-10-17/18] A CORRELATION SCORE STANDARDISED BY OWN VOLATILITY IS STILL A
  VOLATILITY SCORE WITH THE SIGN FLIPPED, AND v3's PERMUTATION NULL CONSERVES EVERY MOMENT OF THE
  WEIGHT DISTRIBUTION.** Two independent traps, both cheap to check. (i) Average residual
  correlation — standardise each name's market residual by its own trailing scale, correlate it
  with the cross-sectional mean of those standardised residuals — reads rank **-0.543** to 126-day
  volatility and **-0.571** to idiosyncratic volatility, because the names least correlated with
  the crowd are the volatile ones; its book scored -0.060 of train skill at **20.5%** volatility
  against the pool's 18.1%, i.e. the construction bought the opposite of the diversification it was
  designed for. Standardising removes the level from the numerator and leaves it in the
  denominator's sampling error. (ii) The null permutes the candidate's weight *vector* within
  region rather than resampling the simplex, so the multiset of weights — and therefore the mean
  absolute deviation from `1/n`, and every other moment — is **identical in the candidate and in
  every replica** (measured bit-for-bit: 9.633e-03 vs 9.633e-03 for the pool, 1.318e-02 vs
  1.318e-02 for a K=100 book, max difference 0.00e+00). Research `#268` is therefore
  zero-information against this null, and anything derived from "the null is a measure on the
  simplex" (the 2026-10-15 concentration-of-measure reading included) must be re-derived for a
  permutation null before it is quoted here.

- **[Measured 2026-10-17/18, nightly] THE INDEX-ENTRY PREMIUM IS REAL, CORRECTLY SIGNED AND AN
  ORDER OF MAGNITUDE TOO SMALL — THE WEIGHT IS THE BINDING CONSTRAINT, NOT THE ESTIMATE.** The
  pool is a mechanical tracker of nine maintained indices and pays the entry leg of the index
  turnover cost by construction, while a candidate can decline to buy a name during its first
  months of eligibility — a real effect the region-matched null cannot imitate. From the
  `eligible` panel alone, train: fresh entrants are **1.27%** of the pool at 21 trading days,
  3.38% at 63, 6.03% at 126 and **11.05%** at a year (median tenure 1315 days). Their forward
  region-matched excess is **-55.3 bps/21d (t -1.72)** in the first month — Harris-Gurel's price
  pressure, right sign — and **+17.2 / +33.0 bps** over months 2 to 6, so the net over a name's
  first year is unsigned. The whole prize is **about -9 bp/yr of pool return, ~0.005 of Sharpe**,
  against a null handicap of +0.005 to +0.017 for a book of that holding length. **Declined at
  every horizon**: a different exclusion window changes the estimate and not the weight.

- **[Measured 2026-10-19/20, nightly] `lead-lag-spillover` IS CLOSED ON MEASUREMENT, NOT ON AN
  ARGUMENT — THIRTEEN WITHIN-REGION OBJECTS ACROSS THREE FUNCTIONAL FORMS AND NOT ONE HAS A
  POSITIVE REGION-MATCHED EXCESS IN ITS PRE-SIGNED DIRECTION. EVERY `program.md` FAMILY NOW HAS A
  RECORDED v3 TRIAL, SO THE "AT LEAST ONE IN A COLD FAMILY" RULE IS SPENT.** The cross-region half
  was already structurally unreachable (the null is region-matched, 2026-10-13). The within-region
  half, screened free on train (249 month-ends, forward 63 days, top/bottom 100, peers = the 10
  most-correlated eligible names in the same region):

      form                  object                regmatch bps      t    turn/yr   note
      peer returns          peer_r21 top              -16.3     -0.80    8.28     network momentum, null
                            peer_r63 top               -8.3     -0.43    5.37
                            peer_r21-own top          +39.2     +1.74    8.26     rho -0.857 to own r21
      peer activity         peer_volshock5 top         -2.2     -0.14    7.90
                            peer_volshock63 top       -23.1     -1.38    3.54
                            peer_volshock126 top      -28.4     -1.68    2.90     bot +31.5 (t +2.06), inverted
                            peer_dvtrend top          -37.7     -2.33    3.82
                            peer_parkshock top        +10.6     +0.49    5.79
      diffusion level       peer_delay(104w) top      -10.4     -1.11    5.66     rho +0.441 to mkt delay
                            mkt_delay(104w) top       -15.0     -1.22    5.20     replicates the -12.2 on record
                            beta_lag top               +3.1     +0.26    5.33
      diffusion interaction delay_x_peer63 top         -5.8     -0.38    6.31
                            delay_x_peer21 top         -6.3     -0.41    8.14

  **Three refutations that generalise beyond the family.** (i) The only positive number in the
  block, laggard catch-up, is **-0.857 rank-correlated to the name's own 21-day return** — 21-day
  reversal with the sign flipped — at 8.3x one-way churn, so ~360 bps/yr of cost against a ~155
  bps/yr gross prize. (ii) The only side clearing |t| = 2 is `peer_volshock126`'s **bottom**, i.e.
  the side the Gervais-Kaniel-Mingelgrin hypothesis signed against, and its sub-periods invert
  (+67.0 at t +3.08 in 1997-2008 against -17.2 at t -0.87 in 2009-2017). Not traded. (iii) **A
  characteristic whose sign depends on its own lookback is not a characteristic**: the delay share
  reads +3.6 bps at 52 weeks and -8.3 bps at 104 weeks on an otherwise identical construction.
  The own-name controls were run for the 2026-10-16 "which level is the prediction sharp at"
  screen and are nulls too (`own_volshock63` top +15.9 t +0.94, `own_dvtrend` bot +26.5 t +1.34),
  so unlike the weekday-mood case there is no characteristic-level effect hiding behind a noisy
  per-name estimate here.

- **[Measured 2026-10-19/20, nightly] ORTHOGONALITY IS A NECESSARY CONDITION FOR A RESULT AND
  CARRIES NO INFORMATION ABOUT ITS SIGN. THE MOST ORTHOGONAL SCORE THE LAB HAS MEASURED SCORED
  LAST.** The standing diagnosis of the v3 board has been that every new score turns out to be a
  refuted one in costume, and the standing screen's most valuable column has been the relabelling
  rho. Trial #9's score — the share of a name's weekly response to its own most-correlated
  same-peer-group basket that arrives one week late — is rank-correlated **-0.005** to the name's
  21-day return, **+0.035** to its 126-day volatility and **+0.003** to its peer basket's return:
  the cleanest new object this lab has put on the board. It recorded **validation skill -0.340**
  [-0.512, -0.185], the 0th percentile of its own null, and the worst result of the nine v3 trials
  (previous worst -0.265). The lesson is not that orthogonality is bad; it is that the relabelling
  column **screens out dead ends and does not screen in live ones**, exactly like every other
  column of the pre-trial sheet (2026-10-14/15, 2026-10-16/17). Add it to the list of things a
  train-time screen may refute with and may not qualify with.

- **[Measured 2026-10-19/20, nightly] THE RETENTION BAND'S TURNOVER SAVING IS A PROPERTY OF THE
  WINDOW, NOT OF THE OPERATOR — PRE-REGISTER A BANDED BOOK'S TURNOVER FROM ITS UNBANDED CHURN.**
  The band (hold the top K, keep a held name while it stays inside the top B) cut trial #9's
  one-way train churn **53%**, from 5.74x to 2.72x/yr at K = 100, B = 200 — close to the 42% the
  2026-10-10 entry recorded. On validation the engine charged **10.5x** against train's 5.8x, 81%
  higher, and against a pre-registered range of 4.5-9.5x that had already been widened for this
  effect. **The band releases a name when its score rank decays, so the saving is bought out of the
  score's rank persistence, which is a window property.** This is the sixth consecutive trial whose
  pre-registered turnover was a lower bound, and the one rule that has worked (2026-10-13: a range
  with the wider split's churn in it) does not survive a banded book. Note this compounds with the
  2026-10-18 engine issue in the same direction: a band buys its cost saving partly out of its own
  gate margin by extending holds, and now partly not at all out of sample.

- **[Measured 2026-10-19/20, nightly] `null_median - pool` IS NOT A "GEOGRAPHY" TERM. TWO CANDIDATE
  EXPLANATIONS REFUTED FREE, AND THE REGION CONTENT IS NOW BOUNDED AT ABOUT 5% OF BOOK MASS.** The
  2026-10-14/15 decomposition (`geography = null_median - pool`, `selection = candidate -
  null_median`) has already been corrected once, for warm-up cash (2026-10-16). Tonight's trial
  carried **-0.140** on that term *despite* a calendar-peer quota built to zero it, which is the
  second-largest negative on the board, so the two mechanical explanations were tested:

      candidate explanation                           test                           result
      the score's coverage is region-dependent,       scored subsample's US share    0.758 vs panel 0.757,
      so the quota matches the wrong distribution     vs the eligible panel's        coverage 99.5%  -> REFUTED
      a calendar-peer quota matches CLUSTER counts    total variation distance,      mean TVD 0.048-0.050,
      while the null matches TRUE listing region      book mix vs panel mix          p90 0.067, US +1.8pp -> BOUNDED

  18.5 true regions collapse into 7.1 calendar clusters and the resulting mix error is ~5% of the
  book's mass (largest single deviations: US +1.8pp, IT +0.8pp, GLOBAL -1.0pp, FR -0.8pp) — far too
  small to produce 0.14 of Sharpe. What is left in the term is **book size/breadth, holding length
  (the 2026-10-18 eligibility artifact, which pushes it the other way), type mix and the null's own
  sampling error**, and the lab has only a train bound on the first (random region-proportional
  books at K = 25-400 score within ±0.03 of the pool, 2026-10-13) against validation terms spanning
  -0.17 to +0.09. **The term is not identified. Quote it as `null_median - pool` and stop calling it
  geography**; a signed region bet is not what it measures.

- **[Measured 2026-10-19/20, nightly] THE OBJECTIVE-FUNCTION BRANCH OF `statistical-learning` IS
  CLOSED FOR ZERO TRIALS: AN ORDINAL LOSS CANNOT CREATE ORDERING INFORMATION THE FEATURES DO NOT
  CARRY, AND THE LAB'S OWN NULL SCREENS WERE ALREADY ORDINAL.** Research `#276`-`#279` proposed a
  pairwise-logistic ranker over within-group forward-return **decile grades**, with pairwise feature
  products as the flexibility channel, on the grounds that a pointwise squared-error loss elicits
  the conditional mean and spends its capacity on the middle of the cross-section the sort discards.
  The construction is sound and was built to the note's own recipe, walk-forward, deterministic,
  five free-OHLCV characteristics with the momentum lineage barred as the note requires:

      learner / loss                       features  rank IC    t     top-100 regmatch      turn/yr
      pointwise ridge   [2026-10-13]           7     +0.0066  +0.28   +18.7 bps (t +0.33)     1.71
      depth-3 GBM       [trial #8]             7        --      --    train skill -0.100      4.41
      pairwise logistic, linear                5     -0.0110  -1.08    -9.9 bps (t -0.55)     2.99
      pairwise logistic, + 10 interactions    15     -0.0052  -0.56    +1.1 bps (t +0.06)     3.63

  Every cell is inside noise and the ordinal loss is, if anything, the worse of the two.
  **The reason is structural and is the transferable part: Gneiting's theorem says the loss names
  which functional of the predictive distribution the model estimates, so changing it can only
  help if the features order the cross-section and the pointwise objective was mis-reading that
  order. A rank IC screen is itself ordinal, and the lab's rank IC screens on these features were
  already nulls** — there is no ordering for a ranking loss to recover. The source's own mechanism
  ("better ordering -> steeper spread between extreme buckets") therefore has nothing to act on
  here, and the interaction channel the note named as the next step moves the IC by 0.006. **General
  rule to carry: before importing a loss-function improvement, check whether the lab's refutation of
  the features was measured with a statistic in the same equivalence class as the proposed loss. If
  it was, the proposal is answered already.** This retires the whole 2026-10-19 research cluster
  (three notes, four ideas, one of them a proposed trial) without spending a trial, and leaves
  `statistical-learning` answered on estimator, functional form and objective alike.

- **[Measured 2026-10-20/21, nightly] A bps SCREEN AND A SHARPE SCREEN DISAGREE ABOUT THE SIGN OF A
  RESULT ON THIS PANEL, AND THEY DISAGREE MOST WHERE THE bps NUMBER IS BIGGEST. EVERY FREE
  MEASUREMENT BLOCK IN THIS JOURNAL BEFORE TONIGHT WAS READ IN bps.** Eight paired observations,
  train, K = 100 monthly, region-matched excess beside the realised Sharpe skill of the same book:

      object                regmatch bps/63d     t     churn    SR skill   vol/pool
      sd_e high                  +53.6        +2.17   0.86x      -0.041      1.288
      sd_e low                   -41.5        -2.27   0.93x      +0.006      0.857
      r2 high                    +39.2        +2.34   1.10x      +0.022      1.164
      r2 low                     -64.6        -3.15   1.37x      -0.136      0.953
      beta to group, low         -96.3        -3.87   0.99x      -0.181      0.870
      cheap spread (-z)          +15.3        +0.66   3.63x      -0.032      1.219
      eg_t most stationary        -1.3        -0.14   2.73x      +0.006      1.006

  **Every object clearing |t| = 2 in bps carries a volatility ratio at least 0.14 from 1.00, and its
  Sharpe skill is inside the noise floor or negative.** `sd_e high` earns +53.6 bps per 63 days and
  **-0.041** of Sharpe. The 2026-10-13 entry adopted "report the slice's volatility ratio beside the
  excess" as a caution after one case; with eight it is stronger than a caution — the bps screen is
  not a weak version of the gate's statistic, it is a **different statistic with a different sign**.
  **Quote Sharpe skill and the volatility ratio with every screened object, and treat a bps excess
  alone as uninterpretable.** A free retrospective pass re-reading the existing F-blocks in Sharpe
  units is outstanding and may move objects in both directions.

- **[Measured 2026-10-20/21, nightly] THE EXCHANGE RATE BETWEEN A RANK IC AND A SHARPE, AND ITS
  NOISE FLOOR — THE LAB CAN NOW PRICE A CANDIDATE BEFORE WRITING THE FILE. THE SCREEN IS ONE-SIDED:
  IT REFUSES AND IT CANNOT QUALIFY.** A synthetic score `s = a*t + sqrt(1-a^2)*noise`, with `t` the
  within-region normal score of the realised forward 63-day return, K = 100 monthly equal weight,
  gross, train:

      rank IC    0.002   0.011   0.020   0.030   0.049   0.077   0.115   0.192   0.336   0.583
      skill     +0.016  +0.029  +0.062  +0.097  +0.165  +0.261  +0.384  +0.652 +1.132  +1.900

  **train skill = 3.37 x rank IC**, linear to three figures across the usable range. The floor under
  it, from AR(1) random scores carrying no information (16 seeds each): **sd ~= 0.025, flat in
  persistence** across churn from 0.91x to 8.58x, centred a little below zero. So the smallest IC a
  train book can resolve at 2 sd is **~0.015** and the smallest worth a trial is **~0.03**.
  **But `3.37 x IC` is a CEILING.** Across seven objects priced the same night the realised fraction
  ran **6% to 38% and was negative once** (slope 38%, 3-leg blend 21%, r2 20%, r2|vol 10%, 4-leg
  blend 6%, cheap spread negative), because a rank IC is a whole-cross-section statistic and a top-K
  book is a tail statistic, and they come apart wherever a score's information sits in the middle of
  the sort. **Use it as a refusal rule only** — it would have refused eight of the ten v3 trials on
  the board — and never as a qualification, which is the same shape as the 2026-10-16/17 retirement
  of the previous bar and the same shape as the holdout veto. The one chain that *was* confirmed end
  to end is harness-to-engine: `sa_coint_slope_volneutral` pre-registered net train skill ~+0.008 and
  the engine returned **+0.018**, on a quantity whose floor is 0.025.

- **[Measured 2026-10-20/21, nightly] `statistical-arbitrage`'s ESTIMATION HALF IS CLOSED ON
  MEASUREMENT, AND THE BETA AXIS IS NOW CLOSED AS A SELECTION AS WELL AS A WEIGHTING.** The family's
  residual-reversion half was closed 2026-10-09/10; its estimation half — Engle-Granger
  cointegration, the OU speed, the dynamic hedge ratio — had no note in `research/` and no
  measurement here, and `research/SUMMARY.md`'s 2026-10-20 entry named it the best-aimed remaining
  choice. Cointegrating each eligible name's 504-day log price on its own calendar-peer-group index
  (98.3% per-date coverage; `eg_t` median -2.33, 24.9% below -2.89; half-life median 34 days):
  **the spread level is a null** (+15.3 bps/63d, t +0.66, IC +0.0091), **the stationarity statistic
  is a null** (IC +0.0045), **the OU half-life is a null** (IC +0.0015), and **the level-by-speed
  interaction loses to its own tail-depth control** — cheap-z inside the most-stationary tercile
  reads +29.8 bps (t +2.20) against **+19.1 (cross-seed sd 12.0) for a RANDOM tercile of the same
  size**, 0.9 sd apart, with the ordering non-monotone in the tercile and the sub-periods inverting
  between K = 60 and K = 100. Three estimation windows (252 / 504 / 1008) and an EWMA dynamic beta
  all land inside noise and move the level 10 bps, so the 2026-10-19/20 lookback rule applies.
  `program.md`'s charter question for the family is answered: **the cheap side is the side that
  survives long-only, and it is a null — the long-only constraint is not what binds.** What was left
  standing was the cointegrating *slope*: IC **+0.0412**, **+0.0328** after within-group
  volatility-orthogonalisation (and the group-explained share `r2` collapses from +0.0332 to
  **-0.0028** once the slope is removed, so `r2` was the slope in costume). Traded as
  `sa_coint_slope_volneutral`: validation skill **-0.154** [-0.366, +0.014], **4th** percentile of
  its own null, `null_median - pool` -0.059 and `candidate - null_median` -0.095. The entry
  "Sharpe is flat in beta on this panel" was measured from a low-volatility *selection* and from
  covariance *weighting*; **the axis is now closed from the selection side too, at the highest rank
  IC this lab has recorded for any object.** Anti-candidates travelling with this entry: the spread
  level, the stationarity statistic and the half-life at any window or estimator; the interaction at
  any tercile or K; the spread amplitude `sd_e` and the group-explained share `r2`; the slope itself.

- **[Method, 2026-10-20/21] NEVER POOL WITHIN-GROUP PERCENTILE RANKS ACROSS GROUPS — COMPUTE THE
  STATISTIC INSIDE THE GROUP AND AGGREGATE THE STATISTIC. THE FREE DETECTOR IS AN OBJECT'S OWN
  NEGATION.** The first implementation of tonight's IC board ranked score and forward return
  `pct=True` within region and correlated the pooled result. It returned **+0.035 to +0.087 for
  every one of sixteen objects**, with momentum and reversal both positive and low-volatility and
  high-volatility both positive. The cause is arithmetic: a one-name region ranks 1.0 on both axes
  and a two-name region 0.5/1.0, so pooling over 18 regions of which most are small manufactures
  agreement. Corrected (Spearman inside each region of >= 20 scored names, name-weighted, then
  averaged over dates) the same board reads momentum +0.0104, low-vol **-0.0140**, Amihud +0.0190 —
  consistent with every recorded v3 result. **Run the negation of every score through any new
  statistic before reading a number off it: an object and its own negation cannot both be positive.**
  This is the second instrument-validation catch in two nights, and unlike the 2026-10-19/20 one it
  was caught by a free invariant rather than by a replication against a recorded figure.

- **[Measured 2026-10-21/22, nightly — FILED AS AN ENGINE ISSUE, see the journal entry of 2026-10-22]
  THE STORED PRICE LEVEL AND VOLUME LEVEL EMBED FUTURE CORPORATE ACTIONS. THEY ARE THE LARGEST
  SIGNAL THIS LAB HAS EVER MEASURED AND THEY ARE A LOOKAHEAD, AND SIX OF THE LAB'S OWN
  CHARACTERISTICS ARE THEM IN COSTUME.** The store holds Yahoo's dividend- and split-adjusted bars,
  back-adjusted to the fetch date, and no raw close (`scripts/update_data.py` docstring;
  `load_ohlcv` has open/high/low/close/volume). So `adj_i(t) = raw_i(t) * D_i(t)` where `D_i(t)` is
  the product of every distribution factor **after** `t`, and `volume_ratio_for` puts the split half
  of the same factor into the volume level with the opposite sign. `D_i(t)` is a per-name
  multiplicative **constant**: it cancels in every ratio of two prices inside the window, it is
  swamped in every trend (the 504-day trend of an adjusted log price is dominated by the realised
  return over the window, IC +0.0115, flat in horizon), and **it dominates only where a statistic
  has no other cross-sectional scale — the price level and the volume level.** Measured, train, 252
  month-ends, within-region normal-score IC against the forward 63-day return:

      object                    IC          top-100 train skill   vol/pool
      log price level        -0.0878 (t -12.59)     +0.163          1.082
      log median volume      +0.0383 (t  +4.82)       --              --
      previous lab record    +0.0412 (coint slope);  +0.141 (1/sigma^2 weighting)

  **Two signatures, neither with an economic reading.** (i) `|IC| ~= 0.0043 * (years of store left
  after the decision date)` — -0.1231 / -0.1151 / -0.0652 / -0.0490 across train's four five-year
  buckets at 27.8 / 22.8 / 17.8 / 11.8 years remaining, monotone across all four while the panel's
  composition changes once. (ii) **The IC grows like sqrt(horizon)** — -0.0497 at 21 days to -0.2222
  at 504 — which is what a leaked deterministic drift does (linear in the mean, sqrt in the
  dispersion) and the opposite of what a forecast does; every leak-free object decays instead.
  **Neither v3 defence can see it**: `causality_check` hides the tail of the frame, which does not
  change stored numbers, so a level score recomputes bit-identically; `static_check` looks for named
  instruments and membership files, and a level names nothing.
  **The reach.** With the level's IC at -0.0878, an object exposed only through a correlation should
  carry `rho * -0.0878`:

      object       rho to level   leak-predicted   measured            partial | level
      amihud126       -0.236         +0.0207       +0.0194 (t +2.27)   -0.0086 (t -1.10)
      ladv126         +0.181         -0.0159       -0.0139 (t -1.54)   +0.0102 (t +1.19)
      park126         -0.172         +0.0151       +0.0154 (t +1.08)        --
      vol126          -0.146         +0.0128       +0.0169 (t +1.16)   +0.0102 (t +0.71)
      ivol126         -0.158         +0.0139       +0.0090 (t +0.71)        --
      hi52            +0.166         -0.0146       -0.0098 (t -0.73)        --

  **One number reproduces six of the lab's characteristics to within 0.004.** The standing reading
  that "several of the lab's features collapse onto the volatility axis" is better stated as: they
  collapse onto the price level, and the price level is contaminated. **No recorded verdict changes**
  — no trial ever scored on a level, the `lv_*`/`sl_*` lineage uses `dollar_volume = close x volume`
  where the split half cancels and only the weaker dividend half remains, and trial #10, which
  regresses levels on levels and was the obvious place for it to hide, is clean (rho +0.006 to the
  level, its IC rises when the level is projected out, its horizon profile turns over at 252 days).
  **What changes is inference, in one direction**: the contaminant decays at ~0.0043 of IC per year
  of remaining store, so it is about **twice as strong on train as on validation**, which is a
  mechanical contributor to seven sessions of "a clean train screen is not evidence".
  **Standing operating rule until a human rules on the engine issue: a candidate may use ratios,
  returns and trends of the stored panels and may NOT use their levels — and may not orthogonalise
  against a level either, since projecting on a contaminated regressor moves the contaminant into
  the residual.** Anti-candidates travelling with this entry: the price level and the volume level
  at any transformation, and any score whose construction has no cross-sectional scale other than a
  level.

- **[Measured 2026-10-21/22, nightly] THE WITHIN-MARKET PRICE-IMPACT PREMIUM DOES NOT SURVIVE A
  PRICE-FREE RESTATEMENT, WHICH CLOSES THE LAB'S ONLY POSITIVE-TRAIN-SKILL MECHANISM.** Amihud
  divides `|ret|` by **dollar** volume, so its denominator carries the dividend half of the
  back-adjustment contaminant. The same economic claim with no price in it — `|ret|` divided by the
  name's volume **relative to its own trailing median**, which is scale-free in share counts and
  therefore uncontaminated — reads:

      object                          marginal IC        partial | level     horizon profile
      amihud126 (|ret| / $vol)     +0.0194 (t +2.27)   -0.0086 (t -1.10)   +0.009 -> +0.060 monotone
      impact126 (|ret| / rel.vol)  +0.0167 (t +1.17)   +0.0097 (t +0.69)   peaks at 63d, then decays

      impact126 high (illiquid), K=100 top:  +52.7 bps/63d (t +1.90), SR skill -0.023, vol/pool 1.386
      impact126 low  (liquid),   K=100:      -64.1 bps/63d (t -2.34), SR skill +0.020, vol/pool 0.763

  **The contaminated and the clean version of one claim have different horizon signatures and
  different verdicts.** The clean one is a null (t +1.17, under the 0.03 bar an object needs to be
  worth a trial), it buys +52.7 bps with a 39% volatility increase for **-0.023** of Sharpe, and its
  liquid side is the better Sharpe. The 2026-10-13 entry "THE WITHIN-MARKET PRICE-IMPACT PREMIUM IS
  REAL ON TRAIN" — which produced trial #3, train skill +0.084, the only positive train skill the
  v3 board has recorded — is **refuted as stated**: what was real on train was a price-level
  exposure, and the premium is absent in the one construction that cannot carry it. One piece of
  evidence points the other way and is recorded as such: Amihud's sub-period IC runs +0.0082 then
  +0.0343, against the level's own gradient. The restatement is what decides it, not the gradient.

- **[Measured 2026-10-21/22, nightly] RESEARCH `#284` ANSWERED AND THE THREE `statistical-learning`
  CLOSURES STRENGTHENED: THE BLOCK'S JOINT STRUCTURE IS REAL, NO MARGINALLY-NULL FEATURE IS JOINTLY
  IMPORTANT, AND A CAUSALLY FITTED COMBINATION IS A NULL TO WITHIN 0.003 OF THE RIDGE ON RECORD.**
  `#284`'s theorem names the one failure mode a marginal screen and a one-pass lasso share. Tested
  with an iterated-residual (partial-IC) screen on the **leak-free** 12-feature block, against the
  identical procedure run on 12 iid random scores:

      step   selected   its |partial IC|   big ratios among the rest    NULL max |partial|: mean / p90
        1    beta252        0.0216          --                                0.0064 / 0.0078
        2    r252_1         0.0217          maxret21 3.3x                     0.0055 / 0.0071
        3    r63            0.0260          skew252 5.6x, hi52 2.2x           0.0045 / 0.0060
        4    skew252        0.0095          --                                0.0042 / 0.0058

      in-sample multiple R, p=12:  observed +0.4291   null +0.2412 (sd 0.0020)

      block                           in-sample direction   CAUSAL expanding-window   implied skill
      leak-free (p=12)                  +0.0337 (t  +3.47)     +0.0039 (t  +0.35)         +0.013
      plus the two level columns        +0.0960 (t +14.92)     +0.0744 (t +10.52)         +0.251

  **The three largest partials belong to the three largest marginals**, and every feature with a
  large partial-to-marginal *ratio* tops out at |partial| 0.0213 — over the 0.015 a train book can
  resolve, under the ~0.03 worth a trial. So the failure mode was looked for and **not found**, which
  the note itself called the more likely outcome. The causal combination at **+0.0039** sits within
  0.003 of the recorded walk-forward ridge (+0.0066, t +0.28) on a different block, a different
  normalisation and a different estimator — as close to an independent replication as this lab gets.
  **And adding the two contaminated level columns multiplies it by nineteen**, so the whole apparent
  upside of a learned combination on this panel is the lookahead. Anti-candidate: a linear
  combination of the free-OHLCV block at any estimator, fitted causally — now measured twice.

- **[Method, 2026-10-21/22] TWO FREE DETECTORS FOR A LOOKAHEAD THAT RECOMPUTES BIT-IDENTICALLY, AND
  ONE MORE PANEL-WIDTH TRAP.** (i) **A leaked deterministic drift's IC grows like sqrt(horizon); a
  forecast's decays.** Run every new score against forward returns at 21 / 63 / 126 / 252 / 504 days
  before reading anything off it: monotone growth to the longest horizon is the signature, and it
  separated the contaminated and clean versions of the identical economic claim tonight (Amihud
  +0.009 -> +0.060 against the price-free version peaking at 63 days). (ii) **A contaminant sourced
  from the end of the store scales with the distance to it.** Split any suspicious IC by five-year
  buckets of the decision date and divide by the years of store remaining; a constant ratio is the
  tell (0.0043/yr across four buckets here). Both are cheaper than the construction they refuse, and
  both work on a score that passes `causality_check` at 1e-6. (iii) **The lab's most-quoted screen
  number is convention-dependent.** The recorded Amihud top-100 figure (+33.3 bps/63d, t +2.41, n
  249) reads **+45.0 (t +3.13)** if narrow early dates are skipped and **+27.5 (t +1.92)** if K is
  capped at 40% of the scored count — because the panel runs 197 eligible names at its 10th
  percentile against 849 at its 90th, so the date rule decides which regime the average is over.
  Third instance of the panel-width family after the 2026-10-13 book-size caveat and the 2026-10-19/20
  median-versus-mean correction: **on a panel whose width triples, a date-selection rule is a
  parameter — quote it with the number.**

- **[Measured 2026-10-24/25, nightly] A POSITIVE IC WITH A NEGATIVE SHARPE SKILL IS THE RULE ON THIS
  PANEL, NOT THE EXCEPTION — THE IC RANKS A BLOCK CLOSE TO BACKWARDS, AND THE TWO CAUSES ARE BOTH
  FREE TO MEASURE BEFORE A TRIAL.** K = 100 equal-weight monthly books, gross, train, against the
  same harness's equal-weight eligible pool (+0.6700 gross; the engine's net pool is +0.5238 on the
  same split, so these are relative numbers inside one harness):

      score set                 IC63      t   GROSS skill   act/yr   vol ratio  turn/yr
      rev21 only             +0.0217  +2.23      -0.2272   -2.38%      1.218     8.34
      dayrev21 only          +0.0188  +2.26      -0.1497   -1.08%      1.173     8.00
      mom252 only            +0.0175  +1.33      +0.0838   +1.16%      0.973     2.66
      rngimp126 only         +0.0142  +1.08      -0.0696   +2.96%      1.387     1.11
      stale126 only          +0.0075  +2.23      -0.1293   -1.25%      1.117     3.07
      slow 2leg (rngimp+mom) +0.0202  +1.86      +0.0168   +2.12%      1.145     2.15
      3leg (best of 91)      +0.0292  +2.93      -0.1035   +0.31%      1.213     5.59
      4leg                   +0.0245  +2.28      -0.0682   +0.12%      1.129     6.25

  **Six of eight sets are IC-positive and Sharpe-negative; the highest-|t| leg is the worst book; the
  two positive-skill sets carry the two least significant ICs.** The causes: **(i) the volatility
  ratio** — every negative set 1.12–1.39, the one clearly positive set 0.973, and `rngimp126` earns
  the block's largest active return and still loses 0.070 of Sharpe to its 1.387; **(ii) turnover** —
  8.34x/yr against the pool's 0.89x. Realized fraction of the `3.37 x IC` ceiling for the blend:
  ceiling +0.098, realized **-0.1035**, i.e. **-106%**, outside the recorded 6%-to-38% range.
  **OPERATIVE CHANGE: the pre-trial screen is now the gross book, not the IC — require gross train
  skill > 0, volatility ratio <= 1.0 and churn <= ~2x/yr, and use the IC only to explain why.** Three
  of 28 objects priced that night passed the IC bar; none passed this one. Third instance of the
  bps/IC-versus-Sharpe family after 2026-10-13/14 and 2026-10-20/21, and the first with both causes
  named.

- **[Measured 2026-10-24/25, nightly] ORTHOGONALITY IN IC SPACE BUYS IC AND COSTS SHARPE. AN
  EQUAL-WEIGHT BLEND OF DECORRELATED LEAK-FREE LEGS IS AN ANTI-CANDIDATE ON THIS PANEL AT ANY LEG
  COUNT.** Three mutually orthogonal legs (|rho| <= 0.02: 21-day reversal, range-per-relative-volume
  illiquidity, 12-month momentum skip-1) combined to IC **+0.0292** from +0.0217 / +0.0142 / +0.0175
  — `sqrt(3) x 0.017`, the diversification arithmetic to three figures — while the combined **book**
  scored **-0.1035** against `mom252` alone at **+0.0838**. The blend inherits the *union* of its
  legs' volatility tilts (1.213) and close to the *max* of their turnovers (5.59x), neither of which
  the correlation matrix can see. The standing reading of blends here ("naive dilution is already
  priced, and already loses") located the failure in dilution; this locates it one level down.
  **Consequence for `portfolio-learning`: its "ensembles of decorrelated signals" clause does not
  follow from a decorrelation measurement, and a leaderboard `rho` is not a reason to blend.**

- **[Measured 2026-10-24/25, nightly] `liquidity-volume` IS A NULL ON CLEAN INSTRUMENTS — A DIFFERENT
  AND STRONGER CLAIM THAN "ITS INSTRUMENT WAS CONTAMINATED".** The 2026-10-22 engine issue showed
  `amihud126` falling from +0.0194 (t +2.27) to -0.0086 conditional on the contaminated price level,
  and left open whether a clean restatement recovers the family. Measured on ratio-only objects in
  which **both** halves of the back-adjustment factor `D_i(t)` cancel exactly — not merely the split
  half that cancels in `dollar_volume` — the whole family is a null at forward 21 / 63 / 252 days:
  volume shock 21d **-0.0038** and 63d -0.0021, turnover trend -0.0041, volume dispersion +0.0000,
  up/down volume asymmetry -0.0089, gap frequency -0.0034, range-per-relative-volume +0.0142
  (t +1.08), Parkinson +0.0132 (t +0.91). Max |IC| 0.0142 and the two largest objects are
  volatility-class and individually insignificant. **There is nothing underneath the contaminant;
  the family is closed on clean measurement, not merely suspended.**

- **[Measured 2026-10-24/25, nightly] THE OVERNIGHT LEG OF THE SHORT-HORIZON REVERSAL IS A PURE NULL,
  WHICH IS *WHY* THE SESSION DECOMPOSITION LOSES TO NOT DECOMPOSING — v1'S FINDING REPLICATED ON THE
  WIDE PANEL WITH A MECHANISM.** Forward 21d / 63d: close-to-close `ret21` **-0.0219 / -0.0217**, its
  overnight leg `nsum21` **-0.0002 / -0.0015** (t -0.03 / -0.25), its intraday leg `dsum21`
  **-0.0209 / -0.0188** (t -2.37 / -2.26). The 21-day reversal is **entirely intraday** — and because
  the overnight leg is a null rather than a counter-signal, dropping it removes noise and signal in
  the same proportion and nets slightly *worse* than not decomposing (0.0209 < 0.0219; 0.0188 <
  0.0217). Also priced and null: night/day means at 63/126/252 days, night-minus-day at all four
  horizons (best +0.0135), overnight-positive frequency (+0.0098). Every leg decays to ~0 by 252 days
  and flips by 504 — a forecast's horizon profile. **Anti-candidate: the two session legs at any
  horizon, signed or differenced.**

- **[Method, 2026-10-24/25] THE SELECTION-BIAS NULL FOR A COMBINATION SEARCH: A BEST-OF-91 IS WORTH
  +0.0115 OF FREE IC, TWO sd ABOVE THE SINGLE-SCORE FLOOR. QUOTE A BLEND SEARCH AGAINST THE SEARCH'S
  OWN NULL, NEVER AGAINST THE SINGLE-SCORE ONE.** AR(1) random scores at each leg's **own** measured
  month-to-month persistence (which ran -0.01 to 0.98 across seven legs — matching it matters), the
  identical 91-subset two/three/four-leg search, 8 seeds: null |best-of-91| mean **0.0115**, sd
  0.0023, max 0.0145, against a single random score's mean +0.0012, **sd 0.0054**. The real winner
  reached 0.0292, **z +7.67**, so the instrument refused nothing that night — but the lab's standing
  0.025-in-skill / 0.0054-in-IC floor is the wrong null for any statistic that picks a winner. Free
  tell that the null is working: its winning pair differs by seed. Companion to the 2026-10-20/21
  exchange rate and the direct answer to research `#290`/`#298` in this lab's units.

- **[Measured 2026-10-24/25, nightly — CORRECTS THE 2026-10-09/10 BAND ENTRY] THE NO-TRADE BAND'S
  "CARRY IT ONTO ANY FUTURE SIGNAL" IS WRONG AS STATED: THE BAND'S BENEFIT IS SCORE-SPECIFIC.** On
  12-month momentum skip-1 the retention band (hold top K = 100, keep a held name while inside top B)
  cut turnover **62%** (2.66x → 1.01x) and cut gross train skill **84%** (+0.0838 → +0.0138), and at
  B = 400 turned the block's only clearly positive object **negative** (-0.0850, turnover 0.46x). On
  the slow 2-leg: +0.0168 → -0.0357 → -0.0649. This does not contradict the recorded result (B = 200
  cut turnover 42% and *raised* residual-reversal train excess from +17.5 to +22.2 bps/21d) — it
  bounds its scope. **The band pays where a decayed-but-not-reversed holding still earns (a
  mean-reverting score) and costs where the information *is* the freshness of the ranking (a
  trend-persistence score, where a stale holding is a name whose run is already over). Carry it onto
  a reverting signal; price it before carrying it onto a trending one.** Second standing learning
  narrowed by re-measurement rather than refuted, after the 2026-10-15/16 bar's retirement.

- **[Method, 2026-10-24/25] A HORIZON SCREEN QUOTED "ON TRAIN" IS ONLY CLEAN TO THE HORIZON IT
  REACHES — SAY WHICH COLUMN IS CLEAN.** A forward return from a late-train month-end crosses
  2017-12-31: measured, **3 of 252** decision dates at h = 63, 6 at 126, 12 at 252 and **24 of 252**
  at h = 504 (last target 2019-12-06), so the long columns of every `sqrt(horizon)` lookahead
  detector this lab runs take validation-period prices as a diagnostic target. Re-running the
  headline h = 63 screen on the 249 month-ends whose target stays inside train moves every object by
  <= 0.0010 (the 3-leg blend +0.0292 → +0.0285), so it changes nothing — but quote it rather than
  assume it, and rest refusals on the short columns. Also recorded: the 2026-10-22 engine issue's two
  signatures reproduced on an independently built harness — `logprice` IC growing monotonically in
  horizon to **-0.2055** at 504 days (recorded -0.2222) and holding a constant **0.0043/yr** ratio to
  years-of-store-remaining across four five-year buckets (recorded 0.0043/yr). Third independent
  confirmation of that issue.

- **[Measured 2026-10-25/26, nightly] THE PRE-TRIAL SCREEN SHOULD BE THE ENGINE'S OWN BACKTEST ON
  TRAIN. EVERY HAND-ROLLED HARNESS THIS LAB HAS SCREENED WITH MIS-PRICES THE BENCHMARK AS WELL AS
  THE CANDIDATE, AND THE ERROR DOES NOT CANCEL.** Running a book through
  `engine.backtest.run_backtest` with `setup.execution`, train only, costs ~10 s and reproduces a
  **recorded** engine figure to four decimals (`pt_decade_reversal_peer_neutral`: train sharpe
  +0.5564 against the recorded +0.5560, train skill +0.0326 against +0.0330, turnover 2.02x against
  2.02). The 2026-10-24/25 harness put its **gross pool at +0.6700 against the engine's +0.5361**,
  and the one object in 28 that passed its screen — 12-1 momentum at gross skill +0.0838 — reads
  **-0.0067 selection and -0.0667 net** through the engine, negative in all eight constructions
  tried (monthly/quarterly x K 100/200 x plain/region-quota) on **both** the net and the gross
  statistic. Turnover reconciles under the both-sides convention (2.66x one-way against 5.5x
  engine-counted); the skill does not. The cause is the execution model v3 was built to impose:
  next-real-close fills and charged drift, which the 2026-10-08 audit introduced *because* the
  same-close convention flatters books that trade — and a monthly book trades. **The 2026-10-24/25
  operative change ("make the gross book the primary screen") is right and was stated in the wrong
  instrument; the instrument is now validated and cheap, so use it.** This also answers that entry's
  idea 2 without the human ruling it asked for: plain 12-1 momentum fails `min_train_skill` on the
  gate's own statistic, so no holdout question about the momentum lineage arises.

- **[Measured 2026-10-25/26, nightly] THE BINDING CONSTRAINT ON THIS PANEL IS TURNOVER, NOT
  SELECTION — SIX OF SIXTEEN LEAK-FREE OBJECTS HAVE A POSITIVE SELECTION TERM AND THE COST SCHEDULE
  TAKES ALL OF IT IN EVERY ONE EXCEPT THE LOWEST-CHURN BOOK.** Net train skill split into SELECTION
  (gross skill over the **gross** pool) and COST (net minus gross), K=100, calendar-peer quota,
  monthly, pool held through warm-up:

      object             selection     cost    net      turn      object        selection    net
      decade reversal      +0.1202  -0.0163  +0.1039   2.20x      mom252_21       -0.0067  -0.0667
      maxret21 (low)       +0.0761  -0.2027  -0.1265  12.40x      impact126       -0.0542  -0.0747
      lowvol126            +0.0386  -0.0464  -0.0078   3.06x      clv252          -0.0815  -0.1287
      lowsemishare252      +0.0123  -0.0497  -0.0373   5.12x      rev21           -0.0323  -0.1976
      fracpos252           +0.0092  -0.0577  -0.0485   5.04x      skew252         -0.0415  -0.0836
      residrev63           +0.0048  -0.0959  -0.0910  10.09x      rev756_21       -0.0493  -0.0765

  The standing diagnosis — "every score is a null, the pool cannot be beaten by selection" — is too
  strong as stated. **Fifteen of the sixteen still fail the `min_train_skill = 0.0` hard gate**, so
  the practical conclusion is unchanged, but the *reason* is not the one on record and it points
  somewhere different: the search should be for a positive-selection score that is **cheap to hold**,
  not for a bigger selection term. Four of the sixteen are new objects priced here for the first
  time (close location in the daily range, return consistency, the downside share of total
  volatility, the short/long volatility ratio) and all four are negative on both signs.

- **[Measured 2026-10-25/26, nightly — trial #11, PAIRED ON VALIDATION] THE RETENTION BAND IS
  CLOSED AS A VALIDATION OPERATOR: IT BOUGHT +0.080 OF TRAIN SKILL FOR -0.049 OF VALIDATION SKILL
  ON THE LAB'S BEST MECHANISM.** `pt_decade_reversal_band_warm` differs from trial #5 on validation
  by the band **alone** — same score, dates, K, quota and geography, and the warm-up operator
  cannot fire on validation because a 120-month score is formed on every date there:

      operator            train skill   val skill   null median   selection   pctile   MC p    turn
      no band (#5)           +0.033       -0.006       +0.297       +0.034      75%    0.254  2.71x
      band B=200 (#11)       +0.113       -0.055       +0.276       +0.006      52%    0.483  1.44x

  The cost axis delivered — a 47% turnover cut, and **the first pre-registration in seven trials to
  come in as an UPPER bound** (1.5-4.5x predicted, 1.4x charged) rather than the lower bound the
  previous six were, which narrows the 2026-10-19/20 entry: a band's saving under-delivers out of
  sample on a *fast* score and over-delivers on a slow one. The signal axis did not: the board's
  only positive validation selection term fell to +0.006. **Fourth instance of "the operator that
  adds the most train skill decays the fastest" (2026-10-15/16) and the first measured as a paired
  comparison on validation rather than on train.** Scope: this does not touch the 2026-10-10 result
  that a band *raises* a reverting score's train excess — that replicated here (+0.1202 selection
  unbanded, +0.1148 banded, cost -0.0163 to -0.0022). It says the train gain is not a validation
  gain. **Anti-candidate travelling with this entry: any banded construction of a
  positive-selection object in the block above — low volatility + band (net train skill +0.0556,
  the best of them) most of all.**

- **[Measured 2026-10-25/26, nightly] THE LOTTERY-DEMAND OBJECT IS LOW VOLATILITY IN COSTUME, AND
  THE CONTROL THAT SHOWS IT IS THE REFUTED OBJECT CARRYING THE SAME OPERATOR.** `maxret21`'s
  selection term (+0.0761) is the block's second largest and survives a slower construction, but
  its within-peer-group rank rho to **-vol126** runs +0.638 / +0.740 / +0.796 / +0.738 at the 21 /
  63 / 126 / 252-day formation, and with an identical band plain low volatility is strictly better:
  selection +0.0583 against +0.0573, **turnover 0.94x against 2.46x**, net +0.0555 against +0.0279.
  Same selection, 2.6x the churn, half the skill — so the MAX effect adds nothing over the
  volatility axis here, and that axis is closed on its own record (trial #1; "Sharpe is flat in
  beta"), with a 0.765 volatility ratio marking it as exactly the de-risking construction that
  entry refused. **General form: when a new object's relabelling rho to a refuted one is high but
  not decisive, do not argue from the rho — run the refuted object through the new object's own
  construction. If it does as well, the new object is the old one.** Also measured: six AR(1)
  random scores through the same band and K earn net **-0.0369** (sd 0.0279, max +0.0024), so a
  band manufactures no net skill of its own.

- **[Method, 2026-10-25/26 — CORRECTS THE 2026-10-21/22 DETECTOR] HORIZON GROWTH ALONE IS NOT A
  LEAK TEST; IT FALSE-POSITIVES ON ANY SLOW MEAN-REVERTING SCORE. THE FIVE-YEAR-BUCKET GRADIENT IS
  THE DISCRIMINATING SIGNATURE.** The ten-year reversal's within-region IC grows monotonically with
  the forward horizon — +0.0080 / +0.0062 / +0.0194 / +0.0521 / +0.0815 at 21 / 63 / 126 / 252 /
  504 days — which the 2026-10-21/22 entry names as the back-adjustment lookahead's signature. It
  is not one: the score is a mean of monthly **returns**, so `D_i(t)` cancels algebraically, and
  the second signature separates them outright. Five-year buckets of the decision date, h = 63,
  targets kept inside train:

      bucket       log price LEVEL [contaminated control]    decade reversal [clean]
      1995-1999              -0.0591                               -0.1200
      2000-2004              -0.1555                               +0.0913
      2005-2009              -0.0603                               +0.0104
      2010-2014              -0.0268                               +0.0181
      2015-2019              -0.0073                               -0.0073

  **The control is single-signed at every bucket; the clean score alternates.** A contaminant
  sourced from the end of the store cannot change sign with the decision date, whereas a slow
  mean-reverting score predicting a long horizon better than a short one is the mechanism, not a
  leak. **Keep the horizon profile as the cheap flag and rest the refusal on the bucket gradient.**
  Rider worth carrying separately: that same alternation is a statement about the score's own
  stability across decades, and for this score the 2000-2004 value-rebound bucket carries much of
  the train result.

- **[Measured 2026-10-26/27, nightly — trials #12 and #13, PAIRED ON VALIDATION] THE TEN-YEAR
  REVERSAL'S TWO HALVES ARE NOT EQUAL CONTRIBUTORS: THE OLD HALF CARRIES ALL OF IT AND THE RECENT
  HALF IS A NULL ON TRAIN *AND* ON VALIDATION. CUTTING THE NULL HALF AWAY GAVE v3 ITS FIRST
  POSITIVE VALIDATION SKILL AND ITS FIRST CLEARANCE OF THE RANDOM-SELECTION NULL GATE.** On train,
  K=100, calendar-peer quota, monthly: selection **+0.135** for months -120..-61 against **+0.012**
  for months -60..-1, where the full decade mean (trials #5/#11) reads +0.120 — the traded score
  averaged a signal with noise. Tested on validation as a one-node paired experiment (identical
  schedule, name universe, peer-group x depth-tercile quota and K, the recent-half score masked to
  the old half's own scorable set so only the window differs):

      trial  window        val SR   skill    CI90            null %ile  train skill  turn
      #12    -120..-61     +0.407  +0.070  [-0.17, +0.35]       97%       +0.026     3.4x
      #13     -60..-1      +0.269  -0.068  [-0.34, +0.19]       32%       -0.055     3.8x

  A paired spread of **0.138** in validation skill and **65 points** of null percentile, with the
  old half failing no gate and the control failing three. **So the result is the score window, not
  the construction** — not the depth-neutral quota, not the nine-year availability rule, not the
  warm-up operator, the three nodes that changed with it. Scope, and it is not optional: all
  thirteen v3 trials remain in tier 1, #12's 90% interval straddles zero widely, and its train
  2009-2017 sub-period is **-0.02** — the half of train closest to validation disagreed with
  validation. **This is a positive point estimate that clears a permutation gate, not a measured
  edge**, and its DSR is 0.1053 against the 0.95 a challenge needs. **Anti-candidate travelling
  with this entry: the recent half of the decade window, and the 0-40 and 40-80 month slices, at
  any construction.**

- **[Measured 2026-10-26/27, nightly] THE LARGEST SINGLE CONFOUND ON THIS PANEL IS PRICE-HISTORY
  DEPTH, IT USES NO RETURN INFORMATION, AND IT MEASURES THE DATA VENDOR RATHER THAN THE MARKET.**
  With no score at all, taking the K=100 eligible names with the deepest realized monthly history
  under the usual peer quota earns net train skill **+0.045** (>=60 months), +0.040 (>=108), +0.048
  (>=120) and **+0.075** (>=180), at **0.96-1.00x** turnover — better than all but two of the
  twenty-four objects this lab has priced. Two structural facts fix what it is. **(i) It is not
  avoided delistings**: measured on the engine's `traded` panel (real prints — a measurement on the
  forward-filled `prices` frame reads 0.000 everywhere for a different and uninformative reason),
  the share of eligible names whose series terminates within the next 1 or 3 years is **0.000 in
  every depth group at every train date**, which is also why every recorded trial's
  `skill_delist30` equals its `skill`. **(ii) It is confined to 2009-2017** (+0.178 against +0.000
  at the 15-year threshold), i.e. to exactly when eight non-US indices join an S&P-500-only panel
  carrying much shallower Yahoo coverage; within a calendar-peer group "deepest history" is
  "longest covered", and coverage depth is a property of the vendor and the fetch date.
  **Declined as a candidate deliberately rather than for want of a number** — it would probably
  clear these gates. Third member of the family that includes the 2026-10-22 price-level lookahead:
  a quantity that is causal, passes every guard, and is about the store rather than the market.
  **Operative change: neutralise depth the way region is already neutralised — a (calendar peer
  group x depth tercile) entry quota — in every candidate from here.**

- **[Measured 2026-10-26/27, nightly — CORRECTS A HYPOTHESIS OF MY OWN, STATED BEFORE MEASURING]
  A LONG WINDOW'S `min_periods` DOES NOT IMPORT THE DEPTH PREMIUM; CORRELATION WITH DEPTH DOES.**
  Equal-weighting every eligible name that merely *qualifies* is worth **+0.002** at 60 months and
  **-0.005** at 120 — the filter is free, it is the *sort* that pays. Depth-tercile neutralisation
  costs the decade mean 0.004 of selection (+0.120 -> +0.116) and the old half 0.008 (+0.135 ->
  +0.127), so **the lab's one positive object is exonerated, not explained away.** The deep-lag
  slices are the opposite case and the general rule is read off them: **a clean monotone profile in
  a window's age collapsed entirely once the candidate NAME UNIVERSE was held fixed as well as the
  dates.** Slid back from the decision date, selection ran +0.009 / +0.011 / +0.024 / +0.042 across
  40-month slices at 0-40 / 40-80 / 80-120 / 120-180 months on a common date set; masked to the
  names a 15-year score can be computed for it goes **+0.056 / +0.063 / +0.063 / +0.042** — flat,
  with the deepest window now the worst. **Method, standing: a profile in any parameter that changes
  what the score can be computed for is a profile in the scorable set until a common-universe
  control says otherwise. Fixing the dates is not enough.**

- **[Measured 2026-10-26/27, nightly — ANSWERS THE 2026-10-25/26 IDEA 2 AND REFUTES ITS PREMISE]
  A NATURALLY PERSISTENT RANKING DOES NOT BUY LOW TURNOVER, BECAUSE A TOP-K BOOK PAYS FOR BOUNDARY
  CROSSINGS AND A BOUNDARY CROSSES EVEN WHEN THE RANKING BARELY MOVES.** Eight leak-free objects,
  month-to-month Spearman rank autocorrelation **0.947 to 0.993**, engine-counted churn **1.57x to
  2.96x** against the pool's 0.89x — and no relation between the two within the block (the highest
  AC1, 0.993, churns 2.13x; the lowest, 0.947, churns 2.37x). So the search for "a positive-selection
  score that is *naturally* cheap to hold" has no target: the only operator that cuts boundary churn
  is a retention band, which the 2026-10-25/26 paired trial closed as a validation operator. Six of
  the eight have a positive selection term and four clear `min_train_skill`, against one of sixteen
  the night before — the objects improved, not the screen. **Consequence: stop treating turnover as
  a property of the score. It is a property of the selection rule, and the two rules this lab has
  (hard top-K, banded top-K) are respectively expensive and refused.**
  **[SUPERSEDED IN PART, 2026-10-27/28 — see the "third selection rule" entry at the foot of this
  file.] The measurement above stands (no relation between rank persistence and churn within the
  block), but the conclusion drawn from it does not: there is a THIRD rule. Overlapping sleeves
  cut churn 2.36x -> 1.31x on train and 3.4x -> 1.6x on validation and defer no trade — a band
  re-times a trade on an unchanged target, smoothing changes what the target is.**

- **[Method, 2026-10-26/27] A FREE SCREEN PRE-REGISTERS THE BOOK IT ACTUALLY PRICED, AND AN
  AVAILABILITY RULE IS PART OF THE BOOK.** The screened old-half score required 60 of the last 120
  months plus 48 of the last 60 (~5 years of history); the shipped candidate required 48 of months
  -120..-61 (~9 years). Algebraically the same window, a different scorable set, and the shipped
  rule read **+0.026 of train skill against the screened +0.103** — while scoring *better* on
  validation (+0.070). Sixth instance of train skill carrying no usable information about
  validation (2026-10-16/17) and the first pointing the other way. **Quote a screen against the
  candidate's own `min_periods`, not the screen's, and re-run the screen on the shipped file if the
  two differ.** The instrument itself is sound and was confirmed a second time tonight: trial #5
  verbatim reads train sharpe +0.556 against the recorded +0.5560 and train skill +0.033 against
  +0.0330, and last night's F7 row reproduces to three decimals.

- **[Measured 2026-10-26/27 late, nightly — trials #14 and #15, PAIRED ON VALIDATION] A TWELVE-WAY
  MATCHED PERMUTATION RANKED TWO BOOKS FIRST AND LAST ON TRAIN, AND VALIDATION RANKED THEM THE
  OTHER WAY ROUND. A BETTER-DESIGNED TRAIN SCREEN IS STILL A TRAIN SCREEN.** The old half of the
  decade window (months -120..-61) was cut twelve ways: exclude the five lags at `k = phi (mod 12)`.
  Every phase removes five of the same sixty months, so churn (4.06-4.37x), cost (-0.039 to -0.043),
  scorable set, book size and rank correlation to the parent score (+0.9348 to +0.9355) are held
  fixed **by construction** and only the calendar phase varies. Phase 0 — the lags sharing the
  holding month's own calendar month, pre-signed from Heston-Sadka before anything was run — came
  **1 of 12** on selection (+0.088 against the eleven placebos' mean +0.045, sd 0.012, **z +3.50**),
  1 of 12 on net skill (+0.046 against +0.003) and 1 of 12 on 2009-2017, where it was the only
  non-negative value (+0.032 against a mean of -0.082). MC `p = 1/13 = 0.077`. Shipped as trial #14
  against its antipode phase 6 (last of twelve on train) as trial #15, the two files differing in
  **one integer**:

      trial  phase          train rank   train skill   val skill   null pct   MC p    2x cost   turn
      #14    0 ANNIVERSARY     1 of 12      +0.046       +0.021       98%     0.015    -0.047   6.4x
      #15    6 ANTIPODE       12 of 12      -0.015       +0.088      100%     0.005    +0.016   6.5x

  **The ordering inverts.** #15 is the best validation skill on the v3 board (above #12's +0.070),
  the only trial ever to reach the 100th percentile of its own region-matched null, and the only v3
  trial to keep positive skill at 2x costs — **while failing `min_train_skill`**. Ninth instance of
  "a train screen may refute but may not qualify" (2026-10-16/17) and by a distance the strongest:
  the previous eight compared different books, and this one is a designed permutation with every
  nuisance axis pinned. **The lesson is not that the screen lacked power. It is that no amount of
  design makes train skill transfer.** Anti-candidate travelling with this entry: any calendar-phase
  exclusion of the old half at any phase — **phase 6 included**, and the discipline there is the
  point. Its +0.088 is one unregistered draw of twelve on validation, obtained only because it ran
  as a control for someone else's hypothesis; building on it is the "choose the sign because the
  number came out that way" the v2 inverted-seasonal entry refused, and resolving it would take a
  ten-trial sweep of the one split not yet spent.

- **[Measured 2026-10-26/27 late, nightly — CORRECTS THE 2026-10-16/17 FIGURE] WITH FIFTEEN v3
  TRIALS, `corr(train skill, validation skill)` IS -0.074, NOT -0.345. "WEAKLY INVERTED" WAS AN
  n = 7 ARTIFACT; THE RIGHT STATEMENT IS NO INFORMATION IN EITHER DIRECTION. AND ON THIS RECORD THE
  TRAIN GATE SELECTS THE WORSE HALF OF ITS OWN BOARD.** All fifteen, read out of `trials.jsonl`,
  nothing re-run:

      corr(train skill, validation skill)   -0.074   Spearman -0.034
      corr(train skill, null percentile)    -0.113   Spearman -0.214
      corr(09-17 train skill, val skill)    -0.355   Spearman -0.302
      OLS  val_skill = -0.144 * train_skill - 0.080   (slope SE 0.536, t -0.27, p 0.79)

      mean validation skill | train skill > 0: -0.105 (n 10)   | <= 0: -0.037 (n 5)
      mean null percentile  | train skill > 0:   38.6 (n 10)   | <= 0:   63.6 (n 5)

  The 2026-10-16/17 entry reported -0.345 / Spearman -0.571 on n = 7 and was careful not to read it
  as an inverted relationship; eight trials later it is -0.074 / -0.034, so **that caution was
  right and the magnitude was noise**. Two riders survive and are new. The **2009-2017 sub-period —
  the half of train nearest validation — is the table's worst predictor** (-0.355), which closes the
  last intuition that a recency-weighted train read should help; stop quoting sub-period agreement
  as a point in a candidate's favour. And **`min_train_skill = 0.0` is, on this record, selecting
  against the board**: ten trials clear it at mean validation skill -0.105 and mean percentile 38.6,
  five fail it at -0.037 and 63.6, and trial #15 is the first ever to fail it and post the board's
  best validation number. A selection effect runs through that — candidates are *designed* against
  the train screen, so the trials that fail it are nearly all controls — and it is a threshold in
  `engine/protocol.py`, so it is raised for the human owner and **nothing was changed**.

- **[Measured 2026-10-26/27 late, nightly] RESEARCH `#312` IS CLOSED ON THIS PANEL FOR ZERO TRIALS,
  AND IT IS A FREE REFUSAL RATHER THAN THE FREE SPAN IT WAS FILED AS.** The folder's cheapest item
  — `alpha = sqrt(q + q^2/4) - q/2`, `span ~ 2/sqrt(q)`, `q = -1/r1 - 2` off the lag-1
  autocorrelation of the observable level's first differences — ships with a mandatory precondition
  `r1 in (-1/2, 0)` and its own warning that `q` returns a plausible number outside it. Train,
  eligible names, log price as the observable:

      sampling    n     r1 median   share in (-1/2,0)   result
      daily     1012     -0.0257         0.711          q 36.9  alpha 0.974  span 0.33
      monthly    986     +0.0194         0.415          PRECONDITION FAILS
      quarterly  986     +0.0167         0.452          PRECONDITION FAILS
      annual     964     -0.1161         0.675          q  6.6  alpha 0.882  span 0.78

  **At the frequency the lab's signals live at, this panel's returns are positively autocorrelated
  at lag 1, so the random-walk-plus-noise model is the wrong model** and the closed form cannot
  replace any lookback the lab sweeps. Where the precondition does hold the answer is degenerate
  (span under one period — Muth's "a random walk cannot be usefully smoothed"). **General form, and
  it is the reusable part: an imported closed form whose precondition is stated should be screened
  on the precondition before it is screened on the answer**; this one took four lines of pandas and
  retired an item ranked first in the folder's free queue.

- **[Measured 2026-10-26/27 late, nightly] THE FIVE-YEAR BLOCK IS WHERE THE REVERSION IS, AND IT CAN
  BE SHOWN WITHOUT A BOOK — WHICH MATTERS BECAUSE EVERY PREVIOUS DEMONSTRATION WENT THROUGH A TOP-K
  CUT.** Rank correlation across names of the market-demeaned log return over months `[-2h,-h]`
  against `[-h,0]`, averaged over train month-ends, no selection rule and no scorable-set variation:

      h (months)      1       3       6      12      24      36      60
      mean rank corr  -0.0199 -0.0155 +0.0141 +0.0107 +0.0131 -0.0136 -0.0892
      t               -2.36   -1.84   +1.53   +0.90   +1.02   -1.05   -6.47

  The five-year scale carries **4-9x any other horizon** and 12/24/36 months are noise. This is an
  independent confirmation of the mechanism behind trials #5/#11/#12 that cannot be a scorable-set
  artifact (the 2026-10-26/27 F7 confound) because there is no book. **Rider, not optional**: at
  h = 60 adjacent monthly decision dates share 59 of 60 months, so the 155 dates are nowhere near
  independent and `t -6.47` is an upper bound — the point estimate is the content.

- **[Measured 2026-10-26/27 late, nightly] HESTON-SADKA'S CROSS-SECTIONAL SEASONALITY IS PRESENT ON
  THIS PANEL, CORRECTLY SIGNED, AND UNHARVESTABLE IN BOTH DIRECTIONS — SECOND INSTANCE OF THE
  WEEKDAY-MOOD PATTERN.** The lags sharing the holding month's calendar month inside the old half
  are `k = {71, 83, 95, 107, 119}` (annual lags 6-10 years). Pre-signed: buy the high end, the
  published direction. Train, K=100, peer x depth quota, monthly:

      leg                                net skill  selection    cost   turn   97-08   09-17
      old ANNIVERSARY   (+, HS sign)       -0.069     +0.027   -0.096   9.16  -0.044  -0.142
      old ANNIVERSARY   NEGATED (-)        -0.168     -0.070   -0.098   9.25  -0.068  -0.362
      recent ANNIVERSARY (+, HS sign)      -0.215     -0.088   -0.127  11.75  -0.086  -0.456

  The negation invariant passes (+0.027 against -0.070, not both positive), so the sign is real and
  is the published one. **And it is dead at both gates at once**: five observations make a ranking
  that churns 9.2x/yr and the cost schedule takes -0.096 of a +0.027 selection term. Harvested
  instead as an *exclusion* it led a twelve-phase train permutation and lost on validation (entry
  above). Second instance of 2026-10-16/17's weekday-mood shape — a characteristic-level seasonal
  that is genuinely there and that v3's execution model puts out of reach — and `seasonality-
  calendar`'s one remaining reachable form, the fully-invested cross-sectional seasonal, is now
  measured here. Anti-candidates travelling with this entry: the anniversary leg as a book at any
  lag set or horizon, and the recent half's anniversary leg most of all.

- **[Method, 2026-10-26/27 late] A pandas `ME` LABEL CAN FALL AFTER THE MONTH'S LAST TRADING DAY, SO
  `reindex(..., method="ffill")` ONTO DECISION DATES SILENTLY READS A ONE-MONTH-STALE SCORE ABOUT
  30% OF THE TIME.** Measured over 336 train decision dates: the label read is the decision month's
  own on 239 and one month stale on **97**. Harmless for a slow score read as a level — every
  recorded decade-reversal trial has it — but **fatal to any construction whose content is the
  calendar phase of a lag**, because 28% of the lags land one month off and the effect is attenuated
  toward its own placebo. Check it whenever a score's identity depends on *which* month a lag names
  rather than on how far back it is. The fix (read the decision month's own label) is a correctness
  repair rather than a knob, but it produces a different book, so under the 2026-10-26/27 rule it
  needs its screen re-run from scratch before it can be shipped.

- **[Measured 2026-10-27/28, nightly — trials #16 and #17, PAIRED ON VALIDATION AGAINST #12;
  NARROWS THE 2026-10-16/17 AND 2026-10-26/27 "TRAIN SCREENS DO NOT TRANSFER" ENTRIES] THE
  QUANTITY THAT DOES NOT TRANSFER IS A *SELECTION* TERM. A COST TERM AND A VARIANCE-REDUCTION
  TERM DO, BECAUSE NEITHER IS A STATEMENT ABOUT RETURNS.** Three rungs of one ladder, one node
  changing between each, same score (old half of the decade window), quota, K, availability rule
  and geography throughout:

      trial  book                     train skill  train turn   VAL skill   90% CI          VAL turn  2x cost  null %ile
      #12    hold-1 (one pick)           +0.026       2.63       +0.070   [-0.17, +0.35]      3.4     +0.040     97%
      #17    sync/H6                     +0.048       1.44       +0.106   [-0.12, +0.37]      1.8     +0.093    100%
      #16    overlap/H6                  +0.058       1.31       +0.124   [-0.11, +0.42]      1.6     +0.113    100%

  **The validation ordering is the train ordering** — the first time in the v3 record — and both
  channels paid ~1.7x MORE on validation than on train (+0.036 vs +0.022 for the smoothing,
  +0.018 vs +0.010 for the drift). The magnitude was predictable from the mechanism rather than
  hoped for: validation churn exceeds train churn on every rung, so the term the operator removes
  is *larger* on the split it was tested on. **Split of the gain, read off the stress columns:**
  `skill - skill_2x` implies cost terms of about -0.030 / -0.013 / -0.011, so cost accounts for
  roughly +0.019 of #16's +0.054 gain over #12 and the other ~+0.035 is gross. Both halves are
  construction arithmetic — fewer trading events cost less money; averaging six correlated
  top-100 draws has lower idiosyncratic variance than one — which is why the F6 null gains
  +0.0167 of the same thing from a meaningless score (below). **Operative change: a pre-trial
  screen should report its COST and GROSS terms separately (the validated instrument already
  does) and a hypothesis should rest only on the cost/variance half.**
  **[SUPERSEDED IN PART, 2026-10-28/29 — see the seven-object table at the foot of this file.] The
  COST half of this entry is confirmed and strengthened (+0.008 to +0.013 on all seven objects
  measured through both constructions; the rebate then transferred to validation at +0.011 against
  train's +0.0096, larger there because validation churn is higher). The VARIANCE half is NOT
  construction arithmetic: the operator's gross delta was NEGATIVE on six of seven objects,
  including the decade mean, which satisfies the precondition as well as any object can. Read the
  operative change as "rest a hypothesis only on the COST half".** Scope, and it is not
  optional: all seventeen v3 trials remain in tier 1, #16's interval straddles zero widely, its
  DSR is 0.1635 against the 0.95 a challenge needs, and `rank_trials` puts #16, #17, #12, #15,
  #14 and #5 in **one mechanism (M3)** — six slugs on one return stream, to be read as one bet.

- **[Measured 2026-10-27/28, nightly] THE LAB'S THIRD SELECTION RULE: OVERLAPPING SLEEVES. IT
  CUTS BOUNDARY CHURN WITHOUT DEFERRING A TRADE, WHICH IS WHY IT IS NOT THE RETENTION BAND THE
  2026-10-25/26 TRIAL REFUSED.** H sleeves, one reformed each month-end and carried H months as
  shares; the emitted row is the drifted book plus the reformed sleeve, so only that sleeve
  trades. Train, the old-half score, K=100, peer x depth quota:

      book                     gross    cost     net     turn    pos   97-08   09-17   2x cost
      hold-1 (= trial #12)    +0.045  -0.019  +0.026   2.36   140.4  +0.051  -0.020   +0.008
      overlap/H3              +0.057  -0.010  +0.047   1.66   152.3  +0.053  +0.035   +0.037
      sync/H6                 +0.055  -0.007  +0.048   1.44   164.4  +0.057  +0.030   +0.042
      overlap/H6              +0.063  -0.005  +0.058   1.30   164.4  +0.062  +0.053   +0.053
      overlap/H12             +0.049  -0.002  +0.047   1.05   182.0  +0.066  +0.016   +0.045

  SYNC re-forms all six legs monthly (same names, same breadth, drift undone), so SYNC minus
  hold-1 is the **weight-smoothing** channel and OVERLAP minus SYNC the **drift** channel. The
  distinction from a band is the point: **a band defers a trade on an unchanged target; smoothing
  changes what the target vector is** — a name enters at 1/600 and grows to 6/600 over six months
  instead of jumping to 1/100 — so churn falls 2.36x -> 1.44x with nothing deferred. **This
  retires the 2026-10-26/27 conclusion that "the only operator that cuts boundary churn is a
  retention band, which was closed" and with it "the search for a positive-selection score that
  is naturally cheap to hold has no target".** Two riders. **(i) The v1 bound does not apply and
  should not be quoted here**: 2026-09-27/28 bounded every band/deferral/frequency operator at
  +0.0249 by `drag / ann_vol` arithmetic on the *v1 seat* (3.01x, 0.1812 vol, flat 10+5 bps), and
  its own standing instruction is to re-price whenever the seat moves; under v3 the seat is empty,
  costs are 15-40 bps per side plus transaction taxes, and drift is charged. **(ii) H is not a
  knob to sweep** — it was fixed at 6 from F2's flat region (gross +0.045/+0.046/+0.043 at
  hold 1/3/6, falling to +0.028 at 12) *before* any overlapping book was run, and all four values
  are now priced.

- **[Measured 2026-10-27/28, nightly] THE OPERATOR HAS AN EXPLICIT, CHECKABLE PRECONDITION — THE
  SCORE'S CONTENT MUST BE OLDER THAN THE HOLDING PERIOD — AND IT FAILS THE RISK AXIS ON EXACTLY
  THAT.** Overlapping sleeves preserve selection only where a five-month-old pick reads
  essentially the same information. A 60-month mean already lagged 60 months qualifies (gross
  flat to six months). Three slow risk scores do not:

      score         hold1 gross -> overlap   hold1 net -> overlap net   turn          volratio
      lowvol126       +0.057 -> +0.010         +0.009 -> -0.006      3.20 -> 1.49      0.72
      lowvol504       +0.034 -> -0.010         +0.016 -> -0.013      1.60 -> 0.84      0.74
      lowbeta252      +0.008 -> -0.010         -0.032 -> -0.022      2.64 -> 1.23      0.69

  The operator **collapses** their gross term rather than preserving it, and all three sit at a
  volatility ratio near 0.70 — the de-risking construction trial #1 closed. Fast scores
  (`maxret21`, `rev21`, `residrev63`) are excluded a priori: five of six legs would be stale past
  the signal's own decay (2026-08-30). **So this is not "trade less and win"; it is a rule with a
  domain, and the domain is statable before a book is written.**

- **[Method, 2026-10-27/28] A NULL FOR THE *OPERATOR*, NOT ONLY FOR THE SCORE — AND READ ITS
  LEVEL AND ITS DELTA SEPARATELY, BECAUSE THEY ANSWER DIFFERENT QUESTIONS.** Six random AR(1)
  scores at the real score's own month-to-month Spearman rank persistence (phi = 0.9803), masked
  to its own scorable set, through the identical constructions: null hold-1 net **-0.0377** (sd
  0.0294), null overlap net **-0.0210** (sd 0.0151), null **DELTA +0.0167** (sd 0.0153). Against
  the book's own +0.058 and +0.032: **the LEVEL is z +5.2, the DELTA is z +1.0.** The two readings
  are both needed and neither substitutes for the other — the level says the score has content,
  the delta says the operator found none of it and is pure construction arithmetic. **Standing
  rule: whenever a result is attributed to a construction operator rather than to a score, null
  the operator by pushing random scores through it, and pre-register which of level and delta the
  hypothesis rests on.** Here it was pre-registered as the level plus an arithmetic delta, and
  that is why a z +1.0 delta is the null agreeing with the hypothesis rather than refuting it.

- **[Method, 2026-10-27/28] A COARSER REBALANCE GRID IS A PHASE LOTTERY, AND THE LOTTERY IS
  BIGGER THAN THE PRIZE. PRICE EVERY PHASE BEFORE READING ANY ONE OF THEM.** Reforming every
  `hold` months at calendar offset `phase`, all phases priced, the old-half score:

      hold   gross mean   sd       min      max      cost      turn
       1      +0.0450     --     +0.0450  +0.0450  -0.0190     2.36
       3      +0.0460   0.0171   +0.0320  +0.0650  -0.0073     1.48
       6      +0.0430   0.0273   +0.0180  +0.0900  -0.0012     1.04
      12      +0.0278   0.0179   -0.0000  +0.0580  +0.0028     0.73

  The phase spread at hold 6 (**sd 0.0273**) exceeds the entire cost saving (0.0178), and a plain
  semiannual Jun/Dec book reads gross +0.060 — the 3rd of six draws. A naive `ME/QE/2QE/YE` sweep
  therefore shows a **non-monotone gross column varying 5x**, which cannot be a property of a
  60-month score read at a coarser grid and is the tell. This is the 2026-10-26/27 phase-6
  pattern caught prospectively instead of after shipping. **Anti-candidate travelling with this
  entry: any single-phase coarse grid on this score, `2QE` most of all.** The construction that
  ships averages the phase away. Also: anchor a phase on the *calendar* month, not on position
  within the visible window, or the causality check will see the phase move with truncation.

- **[Measured 2026-10-28/29, nightly — trials #18 and #19, PAIRED ON VALIDATION; NARROWS THE
  2026-10-27/28 ENTRY, WHICH WAS HALF RIGHT] THE SLEEVE OPERATOR HAS TWO CHANNELS AND ONLY THE
  COST ONE IS ARITHMETIC. THE REBATE IS +0.008 TO +0.013 UNIVERSALLY, IT TRANSFERS AT A MAGNITUDE
  PREDICTABLE FROM CHURN, AND THE GROSS TERM IS OBJECT-SPECIFIC AND WAS NEGATIVE ON SIX OBJECTS OF
  SEVEN.** Seven objects, hold-1 against overlap/H6, K=100, peer x depth quota, one node apart in
  each row, train:

      object                        hold-1 net  overlap net   d net    d gross   d cost
      old half (#12/#16's score)      +0.0256     +0.0580    +0.0324   +0.0198  +0.0126
      decade mean (#5's score)        +0.0983     +0.0766    -0.0217   -0.0342  +0.0125
      decade return / decade risk     +0.0540     +0.0276    -0.0264   -0.0380  +0.0116
      fraction of positive months     +0.0252     +0.0159    -0.0093   -0.0211  +0.0118
      decade skewness, low            +0.0105     +0.0065    -0.0040   -0.0118  +0.0078
      volume trend down 24/36         +0.0175     +0.0241    +0.0066   -0.0031  +0.0097
      volume trend up 24/36           -0.0453     -0.0588    -0.0135   -0.0216  +0.0081

  **The decade mean is the decisive row**: a 120-month window whose content is maximally older than
  a six-month hold — the 2026-10-27/28 precondition satisfied as well as any object can satisfy it
  — and the operator costs it -0.034 of gross. So **the precondition predicts that gross skill does
  not COLLAPSE (true, nowhere in this block) and does not predict a gross GAIN**; #16's +0.0198 is
  an exception, not a rule, and carrying the operator forward as "a free lunch with a precondition"
  is carrying it wrong. Then the pair tested the surviving half on validation and it held, with its
  magnitude pre-registered from the mechanism:

      trial  book         train net  train turn   VAL skill   90% CI            VAL turn  2x cost  null %ile
      #18    hold-1         +0.050      1.81       +0.012   [-0.105, +0.142]      2.1     -0.004     55%
      #19    overlap/H6     +0.042      1.07       +0.019   [-0.096, +0.141]      1.3     +0.014     66%

  **The train ordering INVERTED on validation, in the predicted direction.** Read the stress column,
  not the headline: `skill - skill_2x` puts the cost term at 0.016 and 0.005, so the **validation
  cost rebate is +0.011 against train's +0.0096** — larger on validation exactly because validation
  churn is higher — while the **gross tax went -0.0185 on train to -0.004 on validation**, i.e. did
  not transfer. Doubling the cost schedule nearly doubles the gap (+0.007 to +0.018), the signature
  of a cost channel. **Operative consequence, and it closes an axis: the lever is nearly spent.**
  The operator takes the cost term from -0.012..-0.019 to -0.002..-0.005, so **at most ~+0.005 of
  further cost rebate exists anywhere on this panel**, against validation skill intervals of ±0.12.
  The lab's one demonstrated transferable channel is worth about +0.011 and has been collected.
  Everything left is a selection claim.

- **[Measured 2026-10-28/29, nightly — REFUTES THE BREADTH READING OF THE 2026-10-27/28 OPERATOR]
  THE OPERATOR'S GROSS CHANNEL IS BOUNDARY-NOISE REDUCTION, NOT DIVERSIFICATION, AND BREADTH PER SE
  IS ACTIVELY HARMFUL ON THIS PANEL.** The sleeve book holds 164 names against hold-1's 140, so
  "more names" and "lagged picks" arrived together and the last session read the gross half as
  idiosyncratic-variance reduction. Separated, same score and quota throughout, train:

      book                              net      gross     cost    turn    pos
      hold-1  K=100  (= trial #12)    +0.0256  +0.0433  -0.0177   2.36   140.4
      hold-1  K=120                   +0.0065  +0.0228  -0.0163   2.25   153.8
      hold-1  K=164  breadth-matched  +0.0174  +0.0305  -0.0131   1.99   183.0
      hold-1  K=200                   +0.0057  +0.0163  -0.0106   1.80   206.7
      overlap/H6 K=100 (= trial #16)  +0.0580  +0.0631  -0.0051   1.31   164.3
      overlap/H6 K=60  breadth ~140   +0.0832  +0.0897  -0.0065   1.44   131.5

  Buying more names **destroys** gross skill (+0.043 to +0.016 as K goes 100 to 200), while the
  operator at **lower** breadth than #12 reads gross +0.090 against +0.043. So the extra names are
  not the channel; the fact that they are *lagged top-K picks* is — six near-identical rankings
  disagree only near the rank-K boundary, and holding the union of six boundary draws is a
  different object from holding one draw diluted. **Anti-candidates travelling with this entry:
  `overlap/H6 K=60` most of all** (it is the best number in the block and K was swept to find it),
  and K as a knob at either holding period.

- **[Measured 2026-10-28/29, nightly] `liquidity-volume` IS CLOSED ON THE TREND AS WELL AS ON THE
  LEVEL, AND THE SCREEN THAT FAILED TO QUALIFY IT WAS A MATCHED-NULL z — THE TENTH INSTANCE AND THE
  FIRST THAT WAS NOT A RAW TRAIN NUMBER.** Every earlier reading that closed the family was of a
  liquidity *level* (Amihud, dollar volume, the region-relative restatement). The multi-year
  **share-turnover trend** — mean of the within-eligible normal scores of
  `log(mean share volume over the last r months / mean over the o months before that)` over the six
  (r, o) pairs with `r >= 24`, negated to buy falling turnover — is the instrument
  Datar-Naik-Radcliffe actually name, and it has every property the lab's standing screen asks for:
  **train net skill +0.050 at z +4.21** against six AR(1) scores matched to its own rank
  persistence (phi 0.9953) through the identical book, positive in both train sub-periods and at 2x
  costs, negation invariant passing by a distance (-0.075 against +0.050), rank rho at most 0.21 to
  every refuted or contaminated object and **negative** to M3 (-0.164 old half, -0.204 decade
  mean), a better *selector* than every refuted object run through its own construction (gross
  +0.056 against +0.011 / -0.010 / +0.038 / +0.007), volatility ratio 0.96 so not the de-risking
  axis, and **price-free by construction** so the 2026-10-22 back-adjustment contaminant cannot
  enter (rho +0.070 to the log price level, worth about -0.006 of IC and of the wrong sign).
  **Validation: the 55th and 66th percentile of its own region-matched null, against the 90th the
  gate wants.** So matching a null to the score's own persistence does not rescue a train screen
  either. Two riders that are not consolation and should be carried: `distinct_mechanisms` rises
  **5 to 6** and these are the first non-M3 trials with positive validation skill in the v3 record;
  and they carry the **narrowest 90% interval on the nineteen-trial board (width 0.24 against M3's
  0.44-0.56)**, because the book is cheap, broad and tracks the pool (IR vs pool +0.17) — the one
  dimension on which a near-null object beats the lab's best mechanism is the precision of its own
  estimate, which is the quantity `#323`'s minimax rate says is binding. Anti-candidate travelling
  with this entry: the liquidity level in any form, and the 12-month recent window of the trend.

- **[Measured 2026-10-28/29, nightly] COMBINING BOOKS DOES NOT ADD CHURN; COMBINING SCORES DOES.
  THIS NARROWS THE 2026-10-14/15 ENTRY TO THE CONSTRUCTION IT WAS MEASURED ON.** #16's book and
  #19's book held **side by side** rather than score-combined, train:

      book                      net      gross     cost    turn    pos
      leg A  #16 overlap/H6   +0.0580  +0.0631  -0.0051   1.31   164.3
      leg B  #19 overlap/H6   +0.0415  +0.0437  -0.0022   1.07   120.0
      blend 0.75 A / 0.25 B   +0.0573  +0.0612  -0.0039   1.21   224.3
      blend 0.50 / 0.50       +0.0543  +0.0574  -0.0031   1.14   224.3
      blend 0.25 / 0.75       +0.0491  +0.0516  -0.0025   1.09   224.3

  The legs' mean churn is 1.19x and the 50/50 blend charges **1.14x** — slightly *less*, because the
  two books' trades partly offset at the name level. The 2026-10-14/15 measurement of **+36%** over
  the mean leg was of *score* combination, where the combined score's top-K is a shifting compromise
  no single ranking holds still; it does not apply to holding two books, and Chen-Velikov's
  cost-side argument (which that entry recorded as refuted on this panel) is **correct for
  book-level combination**. **But no blend beats its better leg** (+0.0573 against +0.0580), with a
  consistent but tiny convexity bonus over linear interpolation (+0.0034 / +0.0045 / +0.0035), so
  `program.md`'s "naive dilution is already priced and already loses" holds here too. **The one axis
  left open, and it is the only reason a `portfolio-learning` trial on this pair would be
  defensible:** the legs' validation intervals are 0.53 and 0.24 wide, so a blend might buy more
  deflated-skill probability through a tighter interval than it loses in level. Deciding that needs
  the blend's own validation interval and **must not be approximated from the legs' stored returns**
  — the table above shows a real blended book's cost term is not the average of its legs'.

- **[Measured 2026-10-28/29, nightly — SUPERSEDES THE 2026-10-16/17 AND 2026-10-26/27 FIGURES AT
  n = 19] BOTH APPARENT INVERSIONS BETWEEN TRAIN AND VALIDATION WERE n-ARTIFACTS. THE RIGHT
  STATEMENT IS NO INFORMATION IN EITHER DIRECTION, AND THE TRAIN-GATE OBSERVATION WEAKENS FOR A
  SECOND CONSECUTIVE UPDATE.** All nineteen v3 trials out of `trials.jsonl`, nothing re-run:

      corr(train skill, validation skill)      Pearson +0.048   Spearman +0.135
      corr(train skill, null percentile)       Pearson -0.014   Spearman -0.049
      corr(09-17 train skill, val skill)       Pearson -0.134   Spearman -0.098
      OLS  val_skill = +0.107 * train_skill - 0.054   (slope SE 0.540, t +0.20, p 0.84)

      mean validation skill | train skill > 0: -0.057 (n 14)   mean null percentile 50.5
      mean validation skill | train skill <= 0: -0.037 (n  5)   mean null percentile 63.5

  `corr(train, validation)` ran **-0.345 (n=7) to -0.074 (n=17) to +0.048 (n=19)**, and the
  2009-2017 sub-period — called the table's worst predictor at -0.355 (n=15) — is **-0.134** at
  n=19. **Stop quoting either sign.** The `min_train_skill` reading of 2026-10-26/27 also weakens
  again: the validation-skill gap between trials that clear the gate and trials that fail it has
  gone **0.068 (n=15) to 0.020 (n=19)** and the percentile gap **25 to 13** points, which is
  evidence *against* acting on the n=15 observation and for reading it as the selection effect it
  was flagged as (candidates are designed against the screen, so its failures are nearly all
  controls). Threshold untouched; raised for the human owner only.

- **[Method, 2026-10-28/29] AN AVERAGE OF CROSS-SECTIONAL RANKS MUST BE FORMED INSIDE THE SET THE
  BOOK CAN BUY, BECAUSE AVERAGING IS NOT INVARIANT TO THE RE-SCALING A WIDER RANKING APPLIES.** A
  single score can be ranked on any superset and then masked — a monotone transform preserves the
  ordering within every subset — which is why the 2026-10-20/21 rule has never bitten a one-cell
  score here. **An average of several normal-scored cells is different**: each cell's ranking is
  re-scaled by the set it was formed on, so pooling across the eligible boundary changes the
  average's ordering. Measured cost of getting it wrong on tonight's score: overlap/H6 net
  **+0.0537 to +0.0415** and hold-1 +0.0526 to +0.0504, with the operator's train delta flipping
  sign (+0.0011 to -0.0089). Caught before shipping; the whole sheet was re-run from scratch per the
  2026-10-26/27 rule and nothing from the uncorrected version entered a hypothesis. **Check it
  whenever a score is a composite of separately-normalised pieces, and not when it is one piece.**

- **[Method, 2026-10-28/29] A KNOB THAT CANNOT BE REFUSED SHOULD BE AVERAGED OVER THE REGION A
  PRE-STATED PRECONDITION ADMITS, AND THE PRECONDITION MUST DO THE EXCLUDING BEFORE THE SCORES ARE
  READ.** The turnover trend's (recent, older) window pair was priced on all nine cells over
  {12, 24, 36, 60} before any was read: whole grid mean +0.0104 at **sd 0.0250** — lottery bigger
  than prize, the 2026-10-27/28 phase pattern again. The three `recent = 12` cells were excluded by
  the operator's own precondition (a 12-month window shares only 7 of 12 months with a five-month-old
  reading, so its content is not older than the hold), which is a statement made before the grid
  existed; inside the admissible region all six cells are positive at mean +0.0236, **sd 0.0066**,
  and the prize exceeds the lottery. Averaging all six then scored **above every individual cell** —
  consistent with cells that share content and differ by independent boundary noise, and recorded as
  **unpredicted**, since nothing in the hypothesis forecast it. **The shape to reuse: price the whole
  grid, let a pre-stated precondition carve it, average what is left, and flag any gain of the
  average over its parts as a bonus rather than as part of the claim.**

- **[Measured 2026-10-30/31, nightly — ZERO trials spent; CLOSES THE BLEND CLAUSE OF
  `portfolio-learning` FROM THE GATE'S SIDE] BELOW THE DEFLATION BENCHMARK — WHERE EVERY BOOK THIS
  LAB HAS EVER BUILT SITS — DSR RISES WITH THE ERROR BAR, SO NO VARIANCE-REDUCTION ARGUMENT CAN BUY
  DEFLATED PROBABILITY, AND A DECORRELATED BLEND IS STRICTLY WORSE THAN ITS BETTER LEG AT EVERY
  WEIGHT.** `metrics.deflated_skill` is `Φ((skill − E[max skill of N_eff null trials]) / se)`. At
  the 19-trial v3 board's dispersion (sd 0.1256) and `N_eff = 45` the benchmark is **+0.2807**,
  against a board whose best skill is **+0.1240** — so the numerator is negative for every recorded
  book, and dividing a negative numerator by a smaller `se` makes DSR *smaller*. The 2026-10-28/29
  handover's one pre-registered question ("a blend may buy more deflated-skill probability through a
  tighter interval than it loses in level") is therefore sign-inverted. Measured on #16's and #19's
  stored validation returns, blended as `w·A + (1−w)·B`:

      w (leg A share)   0.00     0.25     0.40     0.50     0.60     0.75     1.00
      skill           +0.0191  +0.0502  +0.0678  +0.0788  +0.0893  +0.1037  +0.1241
      se               0.0745   0.0629   0.0721   0.0836   0.0977   0.1217   0.1647
      DSR              0.0003   0.0001   0.0017   0.0078   0.0242   0.0692   0.1613

  **Monotone in `w`, maximised at the better leg alone, and the variance cut the premise relied on
  is real and larger than it guessed**: the legs' *active* returns correlate at **−0.1225** and the
  50/50 book's se is 49% narrower than leg A's, for 64% of its skill. The `w=0.25` row is the
  finding in one line — the board's smallest se (0.0629) carries the board's smallest DSR (0.0001).
  **The general closure, which needs no further measurement:** whenever the better leg has both the
  higher skill and the higher se — the configuration a decorrelated-leg blend always produces —
  every convex combination lowers both terms, both move DSR down, and `DSR(blend) < DSR(better leg)`
  strictly. The cost term cannot rescue it: a real blended book is ~+0.005 of skill cheaper than the
  linear combination (2026-10-28/29 F10: 1.14x churn against the legs' mean 1.19x), which moves the
  50/50 row to 0.0093, still 17x below leg A. Completes the 2026-10-24/25 closure of **score**-level
  blends and the 2026-10-28/29 finding that no **book**-level blend beats its better leg in level.
  **Anti-candidates travelling with this entry: the #16/#19 blend at any weight, and any construction
  whose case is a tighter error bar or lower active variance — the whole class is dead under this
  gate until a book's skill exceeds the benchmark.** Board-wide corroboration: of the 171 ordered
  pairs on the v3 board, **28 are inverted between skill and DSR**, every one the wider-`se` book
  winning (`lv_vol_trend_overlap6`, skill +0.019, DSR 0.0003 against
  `pt_decade_reversal_peer_neutral`, skill **−0.006**, DSR 0.0531, on a 2.3x wider error bar).

- **[Measured 2026-10-30/31, nightly] THE GATE'S BAR RESTATED IN THE UNITS A CANDIDATE IS DESIGNED
  IN: IT NEEDS A RANK IC EIGHT TO TEN TIMES THE LARGEST THIS LAB HAS EVER MEASURED, SO THE CHALLENGE
  TRACK IS CLOSED ON ARITHMETIC RATHER THAN ON LUCK.** Skill needed for `DSR ≥ 0.95` is
  `benchmark + 1.645·se` = **+0.552** at #16's se (0.1647), **+0.419** at a 50/50 blend's (0.0836)
  and **+0.404** at #19's (0.0745) — against a board best of **+0.124**, a shortfall of +0.428.
  Through the lab's own exchange rate (2026-10-20/21: `train skill = 3.37 × rank IC`, explicitly a
  **ceiling**, realised fraction **6%–38%** across seven objects):

      required rank IC at the 3.37 ceiling                     0.120 – 0.164
      required rank IC at the best realised conversion (38%)   0.32  – 0.43
      required rank IC at the worst realised conversion (6%)   2.0   – 2.7   [impossible, IC ≤ 1]

  **The largest rank IC this lab has measured on any object is +0.0412** (the cointegrating slope,
  which then traded at validation skill −0.154). So the gate asks for 3x the best-ever at the most
  generous arithmetic allows, 8–10x at the best conversion rate ever actually observed here, and at
  the lower half of the observed conversion range it is unreachable at **any** rank correlation.
  **Operative consequence: a strategy session should not spend a trial arguing a challenge.** No
  construction operator closes a gap of this size — the one demonstrated transferable channel, the
  cost rebate, was priced at +0.011 and declared spent on 2026-10-28/29, and the entry above kills
  the variance channel. The **scout** track is untouched by this and is where a trial still belongs:
  scouts never face the deflated bar. Independent agreement from the literature, recorded not leant
  on: research `#340` derives `|t| ≥ 2.93` for 90% power against `program.md`'s record that no
  promotion here has ever cleared `|t| = 2`, and `#323`'s minimax rate puts the detectable gap at
  this window at `|t|` 1.41–2.80; five research sessions have now ended on the fixed width of the
  validation window as the binding constraint, and this is the lab's own number for it.

- **[Measured 2026-10-30/31, nightly — SUPERSEDES `program.md`'s "EXPLORING IS CHEAP" TABLE, WHICH
  THAT FILE ALREADY FLAGS AS SUPERSEDED] "EVERY TRIAL PERMANENTLY RAISES THE DEFLATED BAR" IS A v1
  *COUNT* STATEMENT; UNDER v3 THE BINDING TERM IS *DISPERSION*, AND A TRIAL LANDING NEAR THE BOARD
  MEAN LOWERS THE BAR.** v3's deflator scales its benchmark by `var(recorded skills)`, so what one
  more trial costs depends on where it lands relative to the board's mean (≈ −0.07), not on the fact
  that it happened. `N_eff` advanced by one, the new skill entering the dispersion term, #16's DSR
  as the readout:

      next trial's skill   +0.000  +0.050  +0.124  +0.200  −0.100  −0.200  −0.340  −0.500
      new benchmark        +0.2755 +0.2790 +0.2881 +0.3019 +0.2753 +0.2842 +0.3101 +0.3548
      Δ benchmark          −0.0052 −0.0018 +0.0074 +0.0212 −0.0054 +0.0035 +0.0294 +0.0741
      #16's DSR after       0.1695  0.1651  0.1534  0.1361  0.1685  0.1552  0.1216  0.0767

  A trial landing 0.4 from the board mean in **either** direction costs 0.03–0.07 of benchmark, i.e.
  0.04–0.09 of DSR for everything already recorded; a near-mean trial is free or better. **Two
  riders that matter more than the table. (i) This is NOT a design target** — aiming a candidate at
  a skill value to move the bar is gaming the gate, and no candidate has been or may be designed
  against it. **(ii) It is NOT an argument against exploring**: the near-mean rows are free, so the
  scout track is *cheaper* under v3 than the v1 table implied, which is the first measured support
  `program.md`'s breadth mandate has had under this protocol. **One tension raised for the human
  owner and not acted on**: the dispersion term is estimated from *designed* candidates, and this
  lab deliberately ships paired controls built to fail (#13, #15, arguably #9) — a control landing
  at −0.34 raises the bar for every future candidate by more than any ordinary trial does, so "ship
  the paired control" and "every trial raises the bar" are in a conflict nobody had priced. Research
  `#336` is the second, independent instance of the same tension from the error-accounting side
  (PRDS fails for a batch that pairs a candidate with its own control).

- **[Method, 2026-10-30/31] A RECORDED `dsr` IS NOT COMPARABLE ACROSS TRIALS, BECAUSE EACH WAS
  COMPUTED AGAINST THE BOARD AS IT STOOD THAT NIGHT — AND THE ENGINE PRINTS ONE FOR ONLY 4 OF 19 v3
  TRIALS.** Recomputed for all nineteen from stored returns against today's board (benchmark +0.2807
  throughout), the recorded values move in **both** directions: #12's 0.1053 → **0.0915**, #14's
  0.0543 → **0.0423**, #17's 0.1075 → **0.1175** (it rose, because the board's dispersion fell),
  #16's 0.1635 → 0.1612. **The highest deflated-skill probability anywhere in the v3 record is
  0.1612 against a gate at 0.95**, and the recomputed column — one number per trial rather than a
  tier label, which is what research `#322` asked for — is the comparable one. `scripts/rank_trials.py`
  prints the recorded column; that is raised for the human owner and is not a strategy session's
  call. Companion method rule: recompute a stored gate statistic against the current board before
  comparing two trials by it, exactly as the 2026-10-25/26 rule requires validating an instrument
  against a recorded figure before reading anything new off it.

- **[Measured 2026-10-30/31, nightly] RESEARCH `#328` CLOSED ON THE LAB'S OWN COUNTS: THE FREE
  POST-HOC FDP BOUND IS VACUOUS AT THIS REPO'S TRIAL-TO-PROMOTION RATIO.** Katsevich–Ramdas's
  simultaneous bound `c(α)·(a + Σ_{j≤k} α_j)/|R_k|`, `c(0.05, a=1) = 2.163`, on the real contents of
  `trials.jsonl`: **129 records** (REJECT 48, SCOUT 29, FAMILY_LEAD 23, GATE_FAIL 21, **PROMOTE 8**).
  At a flat per-trial level of 5% / 2.5% / 1.8% / 1.0% the bound is **2.014 / 1.142 / 0.898 / 0.619**,
  so non-vacuity needs `Σα_j ≤ 2.70` — an average per-trial level of **≤ 2.09%** over 129 trials.
  Slightly looser than the note's 2.35 / 1.8%, because the note worked from `program.md`'s "seven
  promotions" (champion *successions*) where the file holds **eight** `PROMOTE` verdicts; the note's
  own rider — sum over every trial, never over every promotion — is the one that decides it and was
  followed. **Reported rather than quietly dropped, which is what that note asked for.**
  Anti-candidate: `#328` as an audit instrument here, at any level this lab could claim to have
  tested at.

- **[Measured 2026-10-31/11-01, nightly — ZERO trials spent; CLOSES `seasonality-calendar`'s LAST
  REACHABLE FORM ON MEASUREMENT AND REFUTES THE RESEARCH FOLDER'S OWN ARGUMENT FOR CLOSING IT]
  CROSS-SECTIONAL MOMENTUM'S ENTIRE CONTENT ON THIS PANEL SITS IN THE QUARTER-ENDING MONTHS. IT IS
  THE LARGEST CLEAN SIGNAL THIS LAB HAS EVER MEASURED, AND IT IS UNHARVESTABLE IN ALL THREE FORMS
  THAT EXIST.** 12-1 momentum (`log(P[-21]/P[-252])`, a price ratio so the 2026-10-22 contaminant
  cancels), region-matched rank IC against the forward one-month return, by the **holding** month,
  251 train month-ends:

      cell                              IC        t      n     |  every-third-month rotations
      QUARTER-ENDING {Mar,Jun,Sep,Dec} +0.1023  +4.86   84     |  {3,6,9,12} PRE-SIGNED  +0.1023
      other months, ex-January         -0.0177  -1.03  147     |  {1,4,7,10} placebo     -0.0316
      QEM - OTHER                      +0.1200  +4.42    --     |  {2,5,8,11} placebo     -0.0030
      all months [pooled]              +0.0228  +1.69  251     |

  **+0.1023 is 2.5x the largest rank IC this lab had recorded** (+0.0412, the cointegrating slope).
  The identification is the most complete in this record and every piece of it was pre-stated: the
  pre-signed cell is the **only positive of the three rotations**, which partition the non-January
  calendar; it ranks **3 of 495** four-month subsets (MC p 0.0060) and the four subsets above it all
  contain {6,9,12}, so they are the same effect; it tracks the **month actually held** rather than
  the formation date (+0.0972, t +6.60, pooling fresh and one-month-stale picks by held month) and a
  one-month-stale pick keeps +0.0922 of the +0.1023; the QEM and other cells have **identical** US
  share (0.759) and scored breadth (491 names), so neither the 2026-10-19/20 coverage explanation nor
  the 2026-10-26/27 common-universe confound can apply; both train sub-periods are positive (+0.1330
  in 1997-2008, +0.0613 in 2009-2017); the negation invariant passes; and it is **not** the
  back-adjustment lookahead — score and target are both ratios of two prices of the same name so
  `D_i(t)` cancels algebraically, the five-year-bucket gradient is **non-monotone** in
  years-of-store-remaining (+0.194 / +0.087 / +0.115 / +0.056 / +0.092), and a per-name
  multiplicative constant cannot sign two complementary calendar cells oppositely.

  **Then the engine, with gross measured directly at `cost_multiplier = 0` rather than inferred from
  the 2x column** (which doubles the liquidity tier only and leaves the UK/HK/FR/IT/ES taxes alone).
  K=100, calendar-peer x depth-tercile quota, pool held through warm-up, nothing emitted between
  formation dates so drift is free:

      construction                               GROSS      NET     COST   turn    pos   09-17
      monthly hold-1                           +0.0410  -0.0200  -0.0610  5.84   99.5  -0.210
      quarterly, form Feb/May/Aug/Nov PRESIGNED +0.0360  +0.0090  -0.0270  3.22   99.5  -0.131
      quarterly, form Dec/Mar/Jun/Sep placebo  -0.0200  -0.0470  -0.0270  3.21   99.6  -0.244
      quarterly, form Jan/Apr/Jul/Oct placebo  -0.0060  -0.0330  -0.0270  3.22   99.5  -0.222
      concentrated in the QEM, pool otherwise  +0.1100  -0.0120  -0.1220 11.04  357.2  -0.138

  **Gross +0.1100 is the largest clean gross train skill in this lab's record** (previous best
  +0.090 for `overlap/H6 K=60`, itself K-swept; the shipped lead #16 is +0.063), and the cost bill
  is -0.1220. The quarterly phases' cost term is **pinned identical (-0.0270)** by construction, so
  the phase comparison is a pure gross comparison with turnover, book size, score, quota, K and
  availability rule all fixed, and the pre-signed phase comes 1 of 3 — the designed-permutation
  shape of 2026-10-26/27. **And the construction null refuses it anyway.** Sixteen AR(1) scores at
  momentum's own month-to-month rank persistence (phi 0.8852), masked to its own scorable set,
  through both phase constructions: pre-signed LEVEL null -0.0354 (sd 0.0282) so **z +1.57**, DELTA
  null +0.0115 (sd 0.0252) so **z +1.21**, gross delta against both placebos **z +1.49**. An IC
  contrast at t +4.42 converts to a Sharpe contrast at z +1.21, so there is no quantity the
  hypothesis could have been pre-registered on that its own free screen does not kill.

  **The last shape, closed as a bound:** concentrating a book always-held rather than swapping with
  the pool is the only remaining construction, it is the pool-plus-tilt family gated on the
  2026-10-18 engine ruling, and it is on the wrong side of a gradient — off-state top-300 reads gross
  +0.0720 / cost -0.1070 / net -0.0350 and top-200 +0.0480 / -0.0910 / **-0.0430**, i.e. narrowing
  the off-state **saves 0.015 of cost and gives up 0.038 of gross**. **Fifth instance of the
  tail-depth confound** (2026-10-07, 2026-10-09/10, 2026-10-15/16, 2026-10-28/29, this), and it means
  **the closure does not wait on the 2026-10-18 ruling.** Break-even for the concentrated form: the
  v3 cost bill would have to be 90.2% of itself for net 0.000, 69.7% for +0.025, 49.2% for +0.050.

  **Predicted before the engine ran, which is the transferable half.** The 2026-10-20/21 exchange
  rate (`train skill = 3.37 x rank IC`, a ceiling, realised 6%-38%) at IC +0.1023 gives a ceiling of
  +0.345; the signal exists in 4 months of 12 and a quarterly book holds one quarter-ending month in
  three, so the duty-cycle-adjusted ceiling is ~+0.11 and the realised range **+0.007 to +0.042**.
  The engine returned **+0.0090**. Second time the exchange rate has priced a candidate correctly in
  advance; still a refusal instrument only.

  **Third instance of the "real, correctly signed and out of reach" shape** after Birru's weekday
  mood (2026-10-16/17) and Heston-Sadka's anniversary (2026-10-26/27), and **by far the largest gross
  prize of the three — the first mechanism in this lab's record whose entire shortfall is the cost
  schedule rather than the signal.** `seasonality-calendar`'s one remaining reachable form (a
  fully-invested cross-sectional seasonal) is now closed on measurement, not on execution arithmetic
  alone. It also re-reads a standing result with a mechanism: "plain 12-1 momentum fails
  `min_train_skill`" (2026-10-25/26) is true **because eight months of twelve are a drag on it**, and
  the four that carry it cannot be isolated at this cost schedule. **Anti-candidates travelling with
  this entry**: the quarter-ending-month conditioner on momentum at any of the three constructions
  priced here; any single-phase quarterly grid on 12-1 momentum, **the pre-signed phase included**;
  and the off-state breadth of the swap as a knob.

- **[Method, 2026-10-31/11-01 — SHARPENS THE 2026-10-27/28 OPERATOR-NULL RULE] A SIX-DRAW NULL IS NOT
  A NULL, AND THE THIN VERSION POINTED THE WRONG WAY ON A NIGHT WHEN IT WOULD HAVE SHIPPED A FILE.**
  The standing rule says to null a construction operator by pushing random scores through it and to
  pre-register which of level and delta the hypothesis rests on; it does not say how many draws. On
  the quarter-phase operator, the same statistic read:

      seeds   LEVEL null mean / sd        level z     DELTA null mean / sd      delta z
         6      -0.0375 / 0.0165          +2.81         +0.0110 / 0.0302         +1.03
        16      -0.0354 / 0.0319          +1.57         +0.0115 / 0.0252         +1.21

  The **sd nearly doubled** between 6 and 16 draws while the mean barely moved, so the six-draw read
  turned a `z +1.57` into a `z +2.81` — the difference between abstaining and shipping. The sampling
  reason is ordinary (`sd` of an sd on 6 draws is ~30% of itself) and the operational consequence is
  not: every operator null previously recorded here used **six** draws (2026-10-25/26's band null,
  2026-10-27/28's sleeve null, 2026-10-28/29's) and their z's should be read as upper bounds on
  magnitude until re-run. **Standing rule: at least 16 draws for an operator null, and quote the
  null's own sd so the next session can see how thin it is.** Also worth separating: a thin null is
  dangerous in the *qualifying* direction only — it cannot make a refusal wrong, which is the same
  asymmetry as the 2026-10-16/17 "a train screen may refute but may not qualify".

- **[Method, 2026-10-31/11-01] THE COMPLETE PLACEBO SET FOR A CALENDAR CLAIM IS THE PARTITION, NOT A
  CHOSEN COMPARISON — AND IT IS CHEAPER THAN THE SELECTION NULL IT REPLACES.** A claim about every
  third month has exactly **three** every-third-month cells, and they partition the calendar, so
  pricing all three is a complete placebo set with the formation-date nuisance (which calendar months
  a rebalance falls in) varying and nothing else. The 495-subset selection null was run too and
  agrees (rank 3 of 495, MC p 0.0060) but is the wrong instrument for a cell that was not searched,
  and it is noisier about it: the four subsets scoring above the pre-signed one all contain {6,9,12}
  and are therefore the same effect rather than rival cells, which only the partition view makes
  obvious. **Shape to reuse: for any claim of period `p` inside a cycle of length `n`, price all
  `n/p` rotations; use a subset null only when the cell really was chosen by its number.**

- **[Measured 2026-11-01/02, nightly — ZERO trials spent; CORRECTS THE 2026-10-31/11-01 FRAMING AND
  CLOSES THE MARKET-SELECTIVE AXIS WITHOUT A TRIAL] THE v3 COST BILL IS 94–100% LIQUIDITY TIER AND
  0–6% STATUTORY TAX, SO THERE IS NO TAX-AWARE CONSTRUCTION TO BUILD — AND THE LEAD ALREADY KEEPS 92%
  OF ITS GROSS, SO "ONLY THE COST SCHEDULE IS MISSING" IS A STATEMENT ABOUT AN 11x-TURNOVER BOOK AND
  IS FALSE OF THE 1.31x ONE.** v3's headline cost feature is its statutory taxes (UK stamp duty 50 bps
  on purchases, more than 3x the best liquidity tier; HK both sides; FR/IT/ES on purchases), which
  makes a market-selective book look like the obvious answer to a cost-bound lab. Measured directly
  with `CostModel(taxes=False)` against `taxes=True` at the same tier, train, gross at
  `cost_multiplier = 0`:

      book                      turn    gross      net     cost   TAX part  TIER part   tax %
      old_half hold-6 (#16)     1.31  +0.0630  +0.0580  -0.0050  +0.0000   -0.0050     -0.0%
      old_half hold-1 (#12)     2.36  +0.0450  +0.0260  -0.0190  -0.0010   -0.0180      5.3%
      rev21 hold-1             16.86  -0.0230  -0.1890  -0.1660  -0.0100   -0.1560      6.0%

  **Two closures, neither needing another measurement. (i) The tax-aware axis is dead**: its ceiling
  is the tax column, 0.000 of skill at the shippable turnover and 0.010 at 17x, and it is *invisible
  to the only gate that could grade it* — `benchmarks.random_null_v3` draws each entered name's
  replacement **in region**, so a book declining to buy UK or French names has a null that declines
  too and the saving is shared move-for-move (the 2026-10-13/14 derivation applied to cost rather than
  to return). **(ii) The lead is not cost-bound.** -0.0050 of -0.0630 is 8%; the quarter-ending-month
  concentrate that motivated the "cost is binding" framing paid -0.1220 on +0.1100 at 11.04x. The two
  differ by an order of magnitude in **turnover**, not in the schedule. **Reusable calibration, which
  is the transferable half: this panel charges 0.007–0.018 of Sharpe skill per unit of engine-counted
  annual turnover** [**SUPERSEDED 2026-11-02/03**: the band is exact, not a range —
  `skill cost = -0.0134*T + 0.0123`, measured on nine books over a 57-fold turnover range. The
  0.007-0.018 spread is the `0.0123/T` term (the pool's own cost bill, which skill subtracts), not
  instrument heterogeneity, and the low end was never reachable by choosing cheaper instruments.
  Break-even is T ~ 0.92x and the cost axis is bounded at +0.0123 of skill. Use the relation.] (implied per side 14.5 bps at #12, 17.7 at rev21, 6.9 at #16 where held drift is
  not re-traded), so a book above ~3x/yr cannot keep more than 0.025 of cost and above ~12x cannot
  keep 0.10 — and the floor is the 15 bps tier, which no selection avoids. [**2026-11-02/03**: "no
  selection avoids it" is now measured rather than argued — the cheapest lines on the panel (tier-1,
  US-listed, tax-free ETFs) pay the same 0.0134 per unit as a stock book.] Use it to refuse a
  high-churn construction before building it. **Anti-candidates travelling with this entry: any
  construction whose case is avoiding a transaction tax, at any turnover; and any session plan whose
  premise is that the cost schedule is what stands between this lab's lead and the gate.**

- **[Measured 2026-11-01/02, nightly] RESEARCH `#356` CLOSED ON THIS PANEL: THE THIN-BREADTH LEFT TAIL
  IS EXACTLY 1/√n AND NOTHING ELSE, THE LITERATURE'S 25-NAME FLOOR REACHES 1.4% OF THE BOOK, AND
  "WHAT IS OUT OF REACH HERE MAY BE BREADTH RATHER THAN COST" IS REFUTED — IT IS NEITHER.** `#356`
  reports a multi-market study enforcing ≥25 eligible names per country-month before sorting and
  names the consequence of ignoring it as a *mechanism*: few names → binding filters and failed
  style/sector neutrality → poor diversification → a materially fatter left tail. Census first, 167
  scored train month-ends: the calendar-peer instrument resolves **3.8 groups on average** (7.3 by
  2013–2017) because it collapses the European markets into a few clusters, median group **66**
  scorable names, and groups below 25 hold **1.9% of scorable names and 1.4% of the picks**. So the
  operator's precondition fails on the census and **the operator was not priced** — the 2026-10-28/29
  rule, applied in the direction that costs the session its headline. The *mechanism* then priced as a
  gradient (active monthly return of a group's picks over that group's own pool, matched
  construction, bps):

      bucket                        n     mean      sd  5th pct  semidev  | /sqrt(n_leg): sd   5th pct
      size < 25  [#356's floor]    94     +1.4   284.7   -458.3    276.8  |      441.4      -660.2
      25 <= size < 50             164    +25.3   289.0   -430.0    312.5  |      611.5      -880.5
      50 <= size < 150             97    -20.9   320.9   -367.7    428.4  |      896.8      -974.8
      size >= 150                 272    +11.9   132.7   -186.9    120.9  |      879.8     -1213.2
      LARGEST GROUP (the US leg)  167    +13.0   107.4   -132.2     97.1  |      905.5     -1200.7

  **Right on the raw statistic by a distance (2.8–4.4x the US leg's semideviation) and GONE once
  divided by the leg's own name count — per name the thin legs are the LEAST extreme cells on the
  panel.** The whole excess is the arithmetic of holding 2.4 names instead of 71, which a 100-name
  book has already averaged away. The active *mean* by group-size decile refuses the premise outright:
  +47.8 / +7.6 / +6.1 / +12.0 / -27.2 / -9.8 / -1.0 / +37.7 / -5.0 / +21.2 bps over sizes 16→426,
  **non-monotone with the thinnest decile largest**, nothing significant except decile 7 at t +2.88
  (1 of 10, not pre-signed, **recorded as noise and not acted on** so a later session does not
  rediscover it). **Read with the entry above, this spends the lab's last two non-signal
  explanations**: survivorship closed at v2, execution realism at v3, the cost schedule and breadth
  here. **Anti-candidate: the `#356` group-size floor at any value on this panel.**

- **[Method, 2026-11-01/02 — SECOND INSTANCE OF THE 2026-10-25/26 SHAPE] RANK-CORRELATE A NEW
  BEHAVIOURAL OBJECT AGAINST THE LAB'S EXISTING SCORES BEFORE BUILDING A CONDITIONER ON IT, NOT
  AFTER: INFORMATION DISCRETENESS OVER A WINDOW IS 42% THE MEAN RETURN OVER THE SAME WINDOW.**
  Da-Gurun-Warachka's `ID = sgn(PRET) × (%neg − %pos)` over months −120..−61 was built as a
  conditioner on the old-half decade reversal, with the sign **opposite** to its momentum use (a
  reversal is an overreaction claim, so the correction should be larger where the move was discrete)
  and with the window **inherited** from the score rather than chosen, so the conditioner is exactly
  as slow as what it conditions and would have bought gross without buying turnover — the one shape
  2026-10-25/26 asks for. Region-matched, halves taken inside each calendar-peer group, 166 train
  month-ends:

      cell                                  IC       t      se    breadth
      old-half reversal, standalone     +0.0179   +2.19  0.0081      513
      information discreteness alone    +0.0206   +3.44  0.0060      513
      DISCRETE half [pre-signed]        +0.0138   +1.64  0.0084      217
      GRADUAL half  [placebo]           +0.0138   +1.37  0.0100      265
      DISCRETE - GRADUAL (paired)       +0.0001   +0.01  0.0086       --

  All three pre-registered clauses fail, and the contrast fails as precisely as a contrast can: the
  halves read the same **+0.0138 to four decimals**. The cause is clause (c): **`rho(ID, old-half
  reversal) = +0.42`** — a name whose mean monthly return was low has more negative months, so the
  sign-count is largely the score in costume, exactly as the lottery-demand object was low volatility
  in costume. **ID's higher standalone t (+3.44 against +2.19) is not a better object**; at rho +0.42
  it is mostly the same object measured with less noise, and **neither reaches the +0.030 bar**. The
  engine pricing of the partition was written and **not run** (no quantity for it to price at t
  +0.01). **Anti-candidate: information discreteness as a conditioner on, or a substitute for, a
  same-window mean-return score.**

- **[Measured 2026-11-01/02, nightly — CLOSES IDEA 1 OF THE 2026-10-31/11-01 HANDOVER AND WIDENS THE
  EXCHANGE RATE'S REALISED BAND ON THE HIGH SIDE] THE QUARTER-ENDING-MONTH MOMENTUM EFFECT SURVIVES A
  TWO-MONTH-STALE PICK AT 86%, AND THE QUARTERLY BOOK STILL HAD NO CONSTRUCTION GAP TO RECOVER —
  BECAUSE IT WAS ALREADY CONVERTING AT 48–65% OF ITS CEILING AGAINST A 6%–38% OBSERVED BAND.** The
  handover's own pre-stated dichotomy was: survives ⇒ the quarterly book's +0.036 gross is a
  recoverable construction loss; decays ⇒ the form was optimal and the vein is complete. 12-1
  momentum, region-matched, by **holding** month, staleness in months:

      s    QEM holding months      other, ex-Jan           QEM - OTHER       retention of fresh
      0   +0.0910 (t +4.42, n 88)  -0.0210 (t -1.28)    +0.1120 (t +4.26)        100.0%
      1   +0.0811 (t +4.17, n 88)  -0.0163 (t -1.03)    +0.0974 (t +3.89)         89.1%
      2   +0.0780 (t +4.13, n 87)  -0.0171 (t -1.10)    +0.0951 (t +3.89)         85.7%
      3   +0.0621 (t +3.36, n 87)  -0.0102 (t -0.65)    +0.0723 (t +2.99)         68.3%

  **It survives — and the first branch's conclusion still does not follow.** A quarterly book holds
  one QEM and two non-QEM months, so its duty-weighted IC is +0.0163 (tonight's ICs) or +0.0223 (the
  recorded ones); through `train skill = 3.37 × rank IC` (a **ceiling**, realised 6%–38% across seven
  objects) the ceilings are +0.0550 and +0.0752 against an engine gross of **+0.0360 = 65% / 48% of
  ceiling**. **Higher than any realisation the exchange rate was calibrated on**, so the form was
  converting unusually well and the gross is simply not there: the vein closes on the handover's
  *second* branch by a route it did not anticipate. Two riders. **(i) The exchange rate's realised
  band widens to ~6%–65%**, which makes it a weaker refusal instrument than the 6%–38% version and
  should be quoted at the new width. **(ii) Instrument honesty**: tonight's momentum is formed on the
  **monthly grid** where the recorded +0.1023/+0.0922 used 21/252 trading days, and both rows come in
  11–12% lower by the *same* offset — a specification difference, reported rather than absorbed, and
  harmless here because the question is a retention ratio inside one specification.

- **[Measured 2026-11-02/03, nightly — ZERO trials spent; REPLACES THE 2026-11-01/02 PER-TURNOVER
  BAND AND PUTS A MEASURED CEILING ON THE ENTIRE COST AXIS] COST IS 0.0134 ± 0.0007 OF SHARPE PER
  UNIT OF ENGINE-COUNTED ANNUAL TURNOVER, FLAT ACROSS A 57-FOLD TURNOVER RANGE AND IDENTICAL ON THE
  CHEAPEST AND THE DEAREST INSTRUMENTS ON THE PANEL — SO `skill cost = −0.0134·T + 0.0123`,
  BREAK-EVEN IS T ≈ 0.92x, AND NO CONSTRUCTION CAN EVER BE WORTH MORE THAN +0.0123 OF SKILL ON THE
  COST AXIS.** Nine books, each priced net and gross (`cost_multiplier = 0`, `taxes=False`) **with the
  benchmark re-priced under the candidate's own execution model** — the step whose omission is the
  method finding below:

      book                           turn   net sh   gross sh     cost   per unit
      ETF  sector sleeve monthly     0.32   +0.3783   +0.3830   -0.0047   0.0147
      ETF  country sleeve monthly    0.43   +0.3145   +0.3204   -0.0059   0.0137
      POOL (the gate benchmark)      0.89   +0.5238   +0.5361   -0.0123   0.0138
      STK  #16 oldhalf overlap6      1.31   +0.5818   +0.5994   -0.0176   0.0134
      STK  #12 oldhalf hold-1        2.36   +0.5495   +0.5806   -0.0311   0.0132
      ETF  country relstr monthly   10.00   +0.1342   +0.2577   -0.1235   0.0123
      ETF  sector relstr monthly    12.16   +0.0970   +0.2593   -0.1623   0.0133
      ETF  country relstr semi-mth  15.19   +0.1280   +0.3136   -0.1856   0.0122
      ETF  sector relstr semi-mth   18.18   +0.0803   +0.3275   -0.2472   0.0136

  **The ETF rows are the cheapest lines on the panel** — tier-1 liquidity, US-listed, no UK stamp
  duty and no FTT — **and they pay the same coefficient as a stock book, so there is no
  cheap-instrument rebate.** The relation reproduces every recorded point: #16 predicted −0.0047
  against recorded −0.0050, #12 −0.0184 against −0.0190, and the hold-12 variant of #16 **+0.0025
  against the recorded +0.0028** — the positive cost term the lab recorded on 2026-10-27/28 and never
  explained. `rev21` at 16.86x is the one looser fit (implies 0.0106). **This replaces the
  2026-11-01/02 "0.007–0.018 of Sharpe skill per unit" band as stated: that spread is the `0.0123/T`
  term, not instrument heterogeneity, and its low end was never reachable by choosing instruments —
  #16's "6.9 bps implied per side" is this arithmetic, not a property of its book.** **Two
  consequences, neither needing another measurement. (i) Break-even turnover is T = 0.0123/0.0134 ≈
  0.92x**: below it a candidate is cost-*advantaged*, because the gate's benchmark itself churns 0.89x
  and pays 0.0123, which is why every sub-0.5x sleeve measured tonight carries a **positive** cost
  term. **(ii) The whole cost axis is bounded at +0.0123 of skill**, reached only at zero turnover,
  because the pool's own cost bill is all a candidate can decline to pay — **2.9% of the gate's +0.43
  shortfall** (2026-10-30/31), and now a bound on every book writable under v3 rather than an
  observation about one book. **Anti-candidates travelling with this entry: any construction whose
  case is cost, at any turnover, any instrument class, or any tax jurisdiction — the ceiling is
  +0.0123 and it is arithmetic.**

- **[Measured 2026-11-02/03, nightly] THE ETF SLEEVE IS CLOSED AS A TRADED UNIT, AND IT CLOSES ON THE
  GATE'S BENCHMARK RATHER THAN ON COST, BREADTH OR SIGNAL — THE FIRST CANDIDATE CLASS ON THIS PANEL
  REFUSED BY WHAT THE BENCHMARK *IS*.** The 2026-11-02 research session opened the country index as
  the traded unit (Chan–Hameed–Tong, 2–4-week cross-sectional relative strength among country
  indices), the one panel this lab had never scored a v3 book on and the one where the cost floor is
  lowest. **Pre-registered rule, written before the run: if an equal-weight sleeve of the
  cross-section a signal would select inside has train skill below −0.10, the asset-class bet
  dominates any plausible selection effect and the construction is refused before it is built.**
  Equal-weight monthly, eligible-masked, through the engine's own backtest on train:

      sleeve                     train sh   skill    turn    pos      mdd
      all 42 ETFs                 +0.3713  -0.1525  0.49    31.6   -0.455
      10 country ETFs             +0.3145  -0.2093  0.43     7.7   -0.634
      9 US sector ETFs            +0.3783  -0.1455  0.32     8.2   -0.533
      11 broad equity ETFs        +0.3252  -0.1986  0.32     7.9   -0.577
      8 bond ETFs                 +0.5931  +0.0693  0.18     5.3   -0.099
      GLD/SLV/DBC/VNQ             +0.2393  -0.2845  0.30     2.4   -0.462
      equal-weight pool (ref)     +0.5238      --   0.89      --       --

  **Every equity sleeve is a −0.15 to −0.28 skill bet before any signal, i.e. 1.5–2.8x the refusal
  threshold, at the cheapest turnover ever priced here.** Identified by exclusion: **not breadth**
  (2026-11-01/02 F3 refuted thin-leg penalties per name; 2026-10-13 puts random region-proportional
  books at K = 25–400 within ±0.03 of the pool, so a 9-name cross-section is not what costs 0.21),
  **not cost** (0.3–0.5x turnover), **not the taxes** (US-listed), and **not the wrapper** — the bond
  sleeve is +0.069 in the same wrapper. **It is the composition of index products against a gate that
  grades skill versus an equal-weight book of ~1,000 index constituents: a cap-weighted tracker is
  the opposite portfolio.** Census riders the note's "~15 country/region ETFs" premise needs: the
  panel resolves **9 distinct countries** (FXI and MCHI are both China), 5 of them exist at the 1997
  train start and INDA only from 2012. **The signal inside it is refused twice over.** Score = mean
  of the cross-sectionally demeaned, dispersion-standardised trailing log return over {10,15,21}d
  (averaged, not chosen), long-only positive half, with the **complete sign partition** as placebo:

      cross-section   SELECTION (gross, vs gross sleeve)            net paired delta vs own sleeve
      COUNTRY (10)    top -0.0626  bottom +0.0450  spread -0.1076   top -0.1804  bottom -0.0705
      US SECTOR (9)   top -0.1237  bottom +0.0381  spread -0.1618   top -0.2813  bottom -0.1078
      BROAD EQ (11)   (net only)                                    top -0.1433  bottom -0.1407

  **Negative in every cell of three independent cross-sections, on both signs, at both frequencies,
  and the pre-signed direction is WORSE than its own placebo in all three** — so Chan–Hameed–Tong's
  2–4-week country-index continuation does not replicate here and what is present has the opposite
  sign. Turnover is 8–19x, which tonight's coefficient refuses on its own. **The placebo's +0.045 /
  +0.038 is not taken**: flipping a sign because the number came out that way is fitting the screen,
  it is a fifth of the sleeve deficit it must overcome, and the companion note that *does* pre-sign
  index-level reversal uses a **3-year** horizon and refuses itself on this validation window's width.
  **Anti-candidates travelling with this entry: any equity-ETF book at any cross-section, selection
  rule or frequency; the bond sleeve as a duration bet (the second instance of 2026-10-09/10's
  "disguised beta bet" — recorded with NO validation number read for it, and none is to be sought);
  and the 2–4-week index-level relative-strength score on either sign.**

- **[Method, 2026-11-02/03 — EXTENDS THE 2026-10-25/26 INSTRUMENT RULE INTO THE STRESS DIMENSION] A
  HARNESS THAT PRICES A STRESS MUST RE-PRICE THE *BENCHMARK* UNDER THE SAME STRESS, AND MUST BE
  VALIDATED ON THE STRESSED FIGURE AS WELL AS THE BASE ONE. VALIDATING ON NET ALONE PASSED A HARNESS
  WHOSE EVERY GROSS NUMBER WAS WRONG BY THE POOL'S OWN COST BILL.** Tonight's harness reproduced
  `pt_oldhalf_overlap6`'s recorded **net** sheet exactly on first run — skill +0.0580 against +0.058,
  turnover 1.31, positions 164.3, sub-periods +0.061/+0.053 — and read its **gross** as +0.0756
  against the recorded +0.063, a cost term of −0.0176 against −0.005. Cause: it cached one pool series
  under `setup.execution` and reused it for every stress, so a *gross* candidate was scored against a
  *net* pool. **The error is one-signed and flatters exactly the books v3 was built to penalise** — a
  high-turnover candidate's gross looks better by the benchmark's 0.0123 whatever its own churn.
  Fixed, the harness reproduces four recorded figures plus one recorded engine internal (the gross
  pool at +0.5361). This is the 2026-10-25/26 finding ("every hand-rolled harness this lab has
  screened with mis-prices the benchmark as well as the candidate, and the error does not cancel")
  reproduced one layer deeper: the *same* harness can be right on the engine dimension and wrong on
  the stress dimension, so the validation has to cover every column that will be quoted.

- **[Measured 2026-11-02/03, nightly] RESEARCH `#319`'s FREE DISCRIMINATOR FOR THE LAB'S ONE LIVE
  MECHANISM DOES NOT DISCRIMINATE, BECAUSE THE TWO HOLDING RULES OF ONE SCORE DISAGREE ON IT.**
  `#319` (Diebold–Inoue) names the alternative the 60-month reversal bets against — a few level
  shifts in relative valuation generate a long-horizon reversal at the scale of the window and
  nothing shorter — and names sub-period stability as the free test: fractional integration predicts
  the effect in both train halves, a few-breaks story does not predict it anywhere in particular.
  From the recorded rows, no new computation: **#16 reads +0.061 / +0.053 (positive in both halves,
  favouring the persistent reading) and #12, the identical score under a one-month holding rule,
  reads +0.051 / −0.020 (not).** So the statistic is measuring the construction as much as the
  mechanism and cannot settle the question. Recorded so a later session does not run it expecting an
  answer; `#319`'s sharper version (dating the breaks directly) has no construction attached and is
  not a trial's to spend.

- **[Measured 2026-11-04/05, nightly — ZERO trials spent; THE HEADLINE, AND IT REFRAMES EVERY CEILING
  THE LAST FIVE SESSIONS MEASURED] THE v3 BOARD'S SKILL IS THE BENCHMARK'S PATH, NOT THE BOOKS'. THE
  LEAD'S OWN SHARPE IS UNCHANGED ACROSS ITS VALIDATION SPLIT (+0.463 → +0.469) WHILE THE POOL'S FELL
  0.648, ITS SKILL IS NEGATIVE IN 51% OF ROLLING TWO-YEAR WINDOWS, AND 185% OF IT IS SEVEN MONTHS.**
  Research `#389`'s cumulative-active-return diagnostic (the repo translation of Goyal–Welch's
  cumulative-SSE curve, strictly finer than v3's two train sub-periods) run on the stored
  **validation** returns of eight v3 books. Goyal–Welch condition 3 — drift must not be concentrated
  in one stretch — **fails on all eight, at 185%–7721%** of the total earned in the best 7 of 72
  months. In the gate's own units:

      book                     2018-2019  2020-2021  2022-2023  2018-2021       FULL
      #16 oldhalf_overlap6        -0.094     -0.056     +0.589     -0.065     +0.124
      #17 oldhalf_sync6           -0.156     -0.032     +0.534     -0.068     +0.106
      #12 oldhalf_depth_neut      -0.268     -0.031     +0.488     -0.101     +0.070
      #14 oldhalf_ex_anniv        -0.332     -0.047     +0.381     -0.129     +0.021
      #19 lv_vol_trend_ovl6       +0.106     -0.089     +0.117     -0.021     +0.019
      #13 recent_half_ctrl        -0.414     -0.164     +0.303     -0.225     -0.068

  **Eight of eight negative on 2018–2021 and positive on 2022–2023, including two mechanisms whose
  monthly active returns correlate −0.36** — so it is not one score's loading on one regime. The
  cause is the denominator: pool Sharpe **+0.335 / +0.666 / −0.120** over the three sub-windows, and
  decomposed, `d(book Sharpe)` is **+0.006** for #16 against `d(pool Sharpe)` **−0.648**. The lead is
  *worse than the pool* in two of the three two-year sub-windows of its own split (+0.241 vs +0.335;
  +0.610 vs +0.666; +0.469 vs −0.120); January 2022 alone is 43% of its whole validation active
  return and the other 65 months are **−10.5%**. Not a boundary artifact — rolling cuts are larger
  (2y pool Sharpe −1.065..+1.947, range **3.012**; calendar-year pool Sharpe −1.118, +2.001, +0.420,
  +1.574, −0.787, +0.905) and **#16's skill is negative in 51% of rolling two-year windows.** The
  benchmark's own sub-window swing (3.0 of Sharpe) is **6.5x the entire measured skill range of the
  19-trial board** (0.464) and 7x the gate's +0.43 shortfall. **Not an engine bug — the engine
  computes exactly what `program.md` specifies — and nothing is proposed:** this is a property of a
  six-year skill estimate whose sign is set by regime mix, and the recorded error bar (#16: se
  0.1647) cannot express it, because the block bootstrap resamples blocks from *inside* a window
  containing one of each regime and cannot ask "what if the window had ended in 2021". **Operative
  consequences. (i) This is why no train statistic has ever predicted validation skill here
  (`corr` −0.074 over fifteen trials): there is no stable quantity to predict.** (ii) Every ceiling
  2026-10-30 → 11-03 measured — the +0.43 gate gap, the +0.0123 cost bound, the breadth-independent
  limits, the ETF benchmark deficit — was computed against this statistic, so each is a statement
  about one regime mix rather than about the panel. (iii) The validation-window question is
  `program.md`'s "Future upgrades" and the human owner's; it is named here with arithmetic attached
  and nothing else. **Anti-candidate: any hypothesis whose case rests on a recorded v3 validation
  skill being a property of its mechanism — including #16's +0.124.**

- **[Measured 2026-11-04/05, nightly] RESEARCH `#375`/`#376` PRICED: A LONG-ONLY BOOK HARVESTS ONE BIT
  PER NAME, SO THE LAB'S RANK-IC SCREEN OVERSTATES REACHABLE SIGNAL BY 1.7x–5.6x — AND ORDERING
  INSIDE THE HELD SLICE IS WORTH EXACTLY NOTHING ON ALL EIGHT OBJECTS.** A top-K book expresses only
  `in or out`, so a score's full rank IC decomposes into `bit` = IC of `1[rank > 1-f]`, `top` = IC of
  `max(rank, 1-f)` (bit + ordering inside the slice), `bot` = IC of `min(rank, 1-f)`, and `full`.
  Train, region-matched, group floor 50 (validated — see the method entry below), `f = 0.10` = the
  lab's own K/N:

      score               full      bit      top      bot  t(full)  t(bit)  bit/full
      mom12_1          +0.0216  +0.0111  +0.0111  +0.0216    +1.65   +1.36      0.52
      oldhalf_rev      +0.0189  +0.0088  +0.0088  +0.0190    +2.30   +1.66      0.46
      rev21            +0.0218  +0.0039  +0.0030  +0.0223    +2.18   +0.55      0.18
      illiq            +0.0129  +0.0046  +0.0044  +0.0129    +1.77   +1.00      0.35
      turn_trend       +0.0065  +0.0091  +0.0089  +0.0066    +1.05   +1.99      1.41
      lowvol_gk        -0.0110  -0.0210  -0.0214  -0.0107    -0.83   -2.89      1.91
      info_discr       +0.0207  +0.0121  +0.0121  +0.0207    +3.37   +2.51      0.58

  **(a) `bit` = `top` to four decimals on every object** (max gap 0.0008). Ordering inside the held
  slice carries nothing — the IC-side proof of 2026-10-15/16 (risk weighting inside a selected slice)
  and 2026-10-17/18 (the risk axis), and **more general than either: it holds for any weighting
  derived from the selecting score, not just a risk one.** **(b) `bot` = `full` and `bit/full` is
  0.18–0.58**, so `#376`'s mechanism is real and large here. **This corrects the lab's most-used
  instrument in the direction that costs it:** the 2026-10-30/31 bar of "rank IC 0.120–0.164 at the
  3.37 ceiling" becomes a **full** IC of **0.24–0.33** at `bit/full ≈ 0.5`, against a largest-ever
  measured +0.0412. **Anti-candidates: any construction whose case is weighting inside the selected
  slice, at any estimator; and quoting a full-cross-section rank IC as a reachable quantity.**

- **[Measured 2026-11-04/05, nightly — REFUTES THE RATIO CLAIM OF THE 2026-09-06 ENTRY AND KEEPS ITS
  VERDICT] ON THE POINT-IN-TIME PANEL THE BOTTOM CARRIES AS MUCH AS THE TOP FOR FIVE OF EIGHT
  OBJECTS, SO "NOT ONE SCORE HAS A BOTTOM CARRYING MORE THAN ITS TOP" IS v1-ONLY — BUT THE EXCLUSION
  BOOK STAYS REFUSED, ON THE LEVERAGE TERM ALONE.** 2026-09-06 declined `SUMMARY.md` `#84`'s
  exclusion book on two grounds; re-priced in return units on the v2 panel (bps/month active against
  each name's own calendar-peer group; both `f` taken from the record, 0.10 = the lab's K/N and
  0.20 = that entry's quintile):

      score            top10   bot10  |b|/|t|  levered  |  top20   bot20  |b|/|t|  levered
      mom12_1          +35.8    +1.0     0.03     0.00  |  +17.6    -7.2     0.41     0.10
      oldhalf_rev      +23.7   -20.2     0.85     0.09  |  +19.5   -20.0     1.02     0.26
      rev21             +5.5   -25.6     4.65     0.52  |  +11.5   -20.8     1.82     0.45
      illiq            +26.0   -22.4     0.86     0.10  |  +17.4   -18.9     1.09     0.27
      lowvol_gk        -40.6   +43.2     1.06     0.12  |  -26.8   +25.9     0.97     0.24
      info_discr       +29.0   -26.8     0.92     0.10  |  +20.6   -23.2     1.12     0.28

  The v1 bound of 0.717 is exceeded by five objects and **1.0 is exceeded by four at `f = 0.20`**;
  `rev21` at 4.65 is nearly pure bottom, agreeing with its `bit/full = 0.18` from the other
  instrument. **The decision is made entirely by `levered` = `(f/(1-f))·|b|/|t|`, the exclusion
  book's active return as a fraction of the top-K book's: 0.00–0.52, and 0.09 for the lab's live
  object.** The widest book gives up 48–100% of the active return by construction. **The information
  is in the bottom and the weight you may place on the bottom is capped at `f/(1-f)` — the same
  constraint in two units, which closes "recover the bottom's information" from both ends.**
  **Anti-candidate (re-confirmed on the right panel): the exclusion / pool-minus-worst book at any
  `f`.**

- **[Measured 2026-11-04/05, nightly] `#381`'s BREADTH-INDEPENDENT IR CEILING IS IDENTICALLY
  `t/sqrt(years)`, IT BINDS ON SIX SCORES AND IS VIOLATED 3-FOR-3 BY ONE — AND THE VIOLATION IS THE
  USEFUL HALF, BECAUSE IT SEPARATES SELECTION FROM CONSTRUCTION IN A TRAIN NUMBER.** `#381`'s
  large-`N` limit `IR = IC_bar/sigma_IC` contains no `N`; over `m` monthly observations it is exactly
  `t/sqrt(years)`, so **this lab's IC t-statistics are its annualised IR ceilings divided by the root
  of the window length.** Checked against the recorded **train** `ir_vs_pool` of every v3 book whose
  score was read out of its candidate file:

      score            ceil_bit   recorded train ir_vs_pool                   verdict
      oldhalf_rev        +0.447   #12 +0.046, #16 +0.218, #17 +0.189          HOLDS (lead at 49%)
      illiq              +0.213   #3  +0.189                                  HOLDS (89%)
      turn_trend         +0.451   #18 +0.147, #19 +0.107                      HOLDS
      lowvol_gk          -0.617   #1  -0.336                                  HOLDS, right sign
      recenthalf_rev     -0.204   #13 +0.003                                  HOLDS
      decade_rev_120     -0.012   #5 +0.038, #6 +0.317, #11 +0.419            VIOLATED 3 of 3

  `decade_rev_120`'s one-bit IC is **−0.0003 at t −0.05** — no selection content — yet books on it
  hold the two highest train IRs in the v3 record. **So `t/sqrt(years)` bounds the SELECTION channel
  only, and a train IR above it locates the number in construction** (retention band, inverse-vol
  weighting, the warm-up pool default). The decomposition then agrees with validation where the raw
  train number does not: the violators scored validation skill −0.006 / −0.039 / −0.055, the
  respecters +0.070 / +0.106 / +0.124. **Stated weakly on purpose: the violating side is ONE score
  under three constructions, not three independent observations, so the discrimination may be
  entirely the known old-half/recent-half asymmetry. NOT claimed as a screen. PRE-REGISTERED for a
  later session: the next candidate whose train `ir_vs_pool` exceeds its own score's
  `t_bit/sqrt(years)` should be expected to carry negative validation skill.** Companion closure:
  the eight objects' monthly bit-IC series correlate at mean |rho| 0.23 and `#385`'s
  `sqrt(IC' Sigma^-1 IC)` gives a combined ceiling of **1.181 against a best single 0.675, a 1.75x
  multiplier — which is UNREACHABLE, because the gate grades the LEVEL of skill and a blend's level
  is a convex combination of its legs'** (2026-10-30/31 measured it: monotone in `w`, maximised at
  the better leg alone, on a pair whose active returns already correlate −0.1225). **Recorded so a
  later session does not read the 1.75x as an opening. `#385` is closed as a route for zero trials.**

- **[Method, 2026-11-04/05 — THIRD INSTANCE OF THE 2026-10-25/26 RULE, AND THE FIRST WHERE VALIDATION
  CHANGED A HEADLINE RATHER THAN A DECIMAL] THE FREE PARAMETER IN A REGION-MATCHED IC HARNESS IS THE
  GROUP-SIZE FLOOR, NOT THE AVERAGING CONVENTION, AND AT THE WRONG FLOOR THE LAB'S OWN LIVE OBJECT
  READS 40% LOW.** Validating against the recorded old-half IC (+0.0179, t +2.19, se 0.0081,
  breadth 513, **n 166**): "IC inside each peer group, size-weighted" and "demean ranks inside the
  group, then one IC" agree to four decimals at every floor, so the convention is not the knob. The
  floor is — floor 2/10/25 all give **+0.0113 at t +1.16 over n 226**, and floor **50** gives
  **+0.0189, t +2.30, se 0.0082, n 166**, matching the recorded `n` exactly and `se` to 0.0001.
  Floor 50 is also what every shipped candidate uses (`if len(groups) >= 50`). Adopted; second
  near-exact check, information discreteness **+0.0207/t +3.37** against a recorded +0.0206/t +3.44;
  residual gap (IC +0.0189 vs +0.0179, breadth 477 vs 513) reported rather than absorbed per the
  2026-11-01/02 honesty convention. **The first run used floor 25 and would have computed every
  `bit/full` ratio in that night's headline on a denominator 40% too small.** Shape to reuse: when a
  harness aggregates over groups, validate on the recorded **`n` and `se`** and not only on the
  level — `n` identifies the inclusion rule, which is the parameter that actually moves the answer.

- **[Measured 2026-11-05/06, nightly — trials #20-#23, TWO PAIRS] A SCORE CAN BE ORTHOGONAL TO
  EVERY REFUTED SCORE IN RANK SPACE AND STILL PRODUCE A RETURN STREAM INSIDE A MECHANISM THE LAB
  ALREADY OWNS — AND THE TWO SPACES CAN DISAGREE IN SIGN. CHECK NOVELTY WHERE THE GATE SCORES, NOT
  WHERE THE SCORE LIVES.** Two mechanically new scores were chosen on the lab's standing novelty
  screen (mean rank rho against every refuted or contaminated object, 252 train month-ends) and both
  were the cleanest it has ever read. `rank_trials` then clustered all four books into two existing
  mechanisms on **active-return** correlation, and `distinct_mechanisms` did not move off 6:

      score                  rank rho to the object       active-return rho to THAT book     cluster
      clv756   (#20/#21)     +0.113 old half              +0.55 / +0.50  to #16              M3
                             -0.039 decade mean           +0.56 / +0.55  to #12              M3
      ndrift756 (#22/#23)    -0.116 lowvol126             +0.50 / +0.59  to #1 lowvol_gk     M1
                             (n/a)                        +0.32 / +0.47  to #4 arb_risk      M1
                             (n/a)                        +0.30 / +0.42  to #9 peer_delay    M1

  **The overnight row settles it: rank rho -0.12, active-return rho +0.59 — opposite signs, five
  times the magnitude.** M1 is the de-risking cluster trial #1 closed; M3 is the decade-reversal
  lineage. So the two most rank-orthogonal objects in the lab's record bought seats in its two
  biggest existing bets. **Operative change, and it is free because the standing screen already
  prices the book: correlate the candidate's TRAIN active-return stream against the stored train
  streams of every recorded trial, and refuse a candidate above ~0.5 to a cluster already closed.**
  It would have refused both of tonight's pairs before either file was written, where the rank table
  passed both. [**CORRECTED 2026-11-06/07 -- the preceding sentence is FALSE of the
  instrument it describes.** The screen was built and validated the next night: it runs on TRAIN,
  while the clustering quoted above is on VALIDATION. Built on train it scores
  `clv756`/`old_half_rev` at **+0.069** and PASSES it, against the +0.525 validation rho that
  motivated this entry. Over the 21 score-pairs that have both, train rho predicts validation rho
  at R2 0.146 (p 0.119), and a 0.5 train screen passes **four of the five** pairs validation put
  above |0.5|. What survives is a one-sided REFUSAL rule, 2-for-2 as of trials #24/#25. See the
  2026-11-06/07 entries below.] The two pairs are mutually orthogonal (-0.00 and -0.25 across pairs), so the
  instrument separates what it should. **Anti-candidate travelling with this entry: any hypothesis
  whose novelty case is a cross-sectional rank correlation.**

- **[Measured 2026-11-05/06, nightly — trials #20-#23] A BOOK'S SHAPE TRANSFERS TRAIN-TO-VALIDATION;
  ITS SELECTION DOES NOT. FOUR OF FIVE PAIRED SELECTION DELTAS HAVE NOW FAILED TO TRANSFER AND ONE
  INVERTED, AGAINST A COST REBATE THAT HAS TRANSFERRED EVERY TIME.**

      pair                   node                       train delta    validation delta
      #20 / #21              momentum-tercile quota        +0.024          +0.004
      #22 / #23              range normalisation           +0.006          -0.008  (INVERTED)
      #16 / #12              sleeve gross half             +0.020          did not transfer
      #18 / #19              sleeve gross tax              -0.019          -0.004
      every pair measured    sleeve COST rebate         +0.008..+0.013     +0.011

  The 2026-10-28/29 instruction **"rest a hypothesis only on the COST half"** now has four
  confirmations and no counter-example. What transferred tonight instead is the **volatility ratio
  to the pool**: 0.954 on train for the overnight book gave a validation drawdown of **-32.8%**
  against the -45% gate, while the CLV pair at 1.073 was refused **twice** at -46.1% and -47.5%.
  **The drawdown gate is a shape gate and shape is predictable from train — report the vol ratio and
  expect the drawdown gate to follow it.** Note the corollary that closes a corner nobody had named:
  the risk axis is worth nothing in Sharpe (2026-10-09/10, 2026-10-17/18) but a book MORE volatile
  than the pool is punished by the drawdown gate, so the gate set admits only the narrow band around
  volatility parity — which is a construction constraint, not a signal one.

- **[Measured 2026-11-05/06, nightly] THE WITHIN-DAY RATIO IS THE FIRST SCORE CLASS STRUCTURALLY
  IMMUNE TO THE BACK-ADJUSTMENT CONTAMINANT, AND IMMUNITY BOUGHT A 59th-PERCENTILE NEAR-TIE.** The
  2026-10-18 and 2026-10-22 engine issues record that stored price and volume LEVELS embed future
  corporate actions invisibly to both `causality_check` and the hindsight guard. A ratio of quotes
  from the same day (`(close-low)/(high-low)`) or one day apart on the same adjusted series
  (`(open-prev close)/(high-low)`) cannot carry a multiplicative adjustment factor: measured rank
  rho to the log price level is **+0.202** and **-0.003** respectively, against the +0.070 that was
  worth about -0.006 of IC on the share-turnover trend. Both scores then delivered validation skill
  of +0.012 and +0.003 at the 68th and 59th percentile of their own nulls. **Orthogonality to the
  contaminant, like orthogonality to refuted scores (2026-10-19/20), is a necessary condition for a
  result and not a source of one** — now demonstrated on the cleanest objects available. Keep the
  class as the cheapest available control if the data-type question is ever revisited; do not keep
  it as a source of candidates.

- **[Measured 2026-11-05/06, nightly] THE TURN-OF-MONTH DIFFERENTIAL IS REFUTED AS A BOOK AND ITS
  NEGATION IS BETTER, WHICH CLOSES `seasonality-calendar`'s LAST UNTESTED CROSS-SECTIONAL FORM.**
  The 2026-10-14/15 free screen priced it at +21.5 bps/63d region-matched (t +1.77), the strongest
  of four free-OHLCV scores that night and never shipped. As a 5-year trailing per-name differential
  (mean daily return on turn-of-month days minus other days) in a K=100 peer x depth quota book:
  train skill **-0.125** against its own negation's **-0.045**, at 2.87x churn. **The negation
  invariant fails in the direction that matters** — the published, pre-signed direction is the worse
  one — so the sign is not real. Eleventh instance of 2026-10-24/25's "a positive slice excess with
  negative Sharpe skill is the rule on this panel", and the third characteristic-level seasonal
  (after weekday mood and Heston-Sadka) that is visible in a slice screen and unreachable as a book.
  Anti-candidates travelling with this entry: the turn-of-month differential on either sign, and the
  coefficient of variation of daily share volume (rank rho +0.287 to the share-turnover trend,
  +0.278 to the dollar-volume level, +0.212 to Amihud — the liquidity level in costume, declined
  without a book).

- **[Method, 2026-11-05/06] A SCREEN THE LAB HAS MEASURED AS UNINFORMATIVE CANNOT BE THE THING THAT
  VETOES A TRIAL, AND THE BAR IT WAS PROTECTING IS NOT CLOSE TO BINDING.** Five of the six nightly
  sessions before this one recorded zero trials, each declining on a train screen. The arithmetic:
  `corr(train skill, validation skill)` is **+0.048** over nineteen trials (having run -0.345 at
  n=7 and -0.074 at n=17); the deflator clusters 129 records of all versions to roughly **36
  effective**; the best DSR on the board is **0.1635** against the 0.95 a challenge needs; four more
  decorrelated trials move a future candidate's DSR by about **0.004**. **So the cost of a trial is
  about three orders of magnitude smaller than the gap it would have to close, and a train number
  is not evidence about the quantity being protected.** What a pre-trial screen is entitled to do
  here is refuse relabellings, check the gates are mechanically reachable, and check the negation
  invariant. Tonight's headline revises only *which space* the relabelling check runs in — it does
  not restore the train level as a veto. Rider, and it is the honest half: all four of tonight's
  trials were near-ties that `#393`'s minimum-detectable-skill arithmetic says the design could not
  have distinguished from a real small effect, so shipping them bought clustering information rather
  than selection information. **Ship for the information the verdict adds that the free screen
  cannot, and say in the file which that is.**

- **[Method, 2026-11-05/06] TURNOVER PRE-REGISTRATION IS NOW RELIABLE: SIX CONSECUTIVE SUCCESSES,
  FOUR OF THEM TONIGHT.** 1.9x inside a pre-registered 1.7-2.3x; 1.6x inside 1.6-2.0x; 1.8x inside
  1.5-2.0x; 1.8x inside 1.6-2.1x. The 2026-10-13/14 method — predict a RANGE with the wider split's
  churn in it, taking the recorded train-to-validation churn ratio of the same construction
  (21-49%, and 27% on tonight's first trial) — has replaced the era in which this lab's turnover
  pre-registration was a lower bound. Use the construction's own recorded ratio, not a generic one.

- **[Measured 2026-11-06/07, nightly — CORRECTS THE 2026-11-05/06 ENTRY ABOVE] THE TRAIN
  ACTIVE-RETURN SCREEN WAS BUILT AND IT DOES NOT WORK. THE SENTENCE "IT WOULD HAVE REFUSED BOTH OF
  TONIGHT'S PAIRS" WAS READ OFF VALIDATION CORRELATIONS AND IS FALSE OF THE INSTRUMENT IT
  DESCRIBES.** The 2026-11-05/06 entry's operative change was: price the candidate's book on train,
  correlate its train active-return stream against the stored streams of every recorded trial, and
  refuse above ~0.5 to a closed cluster. Built — all books in one matched construction
  (calendar-peer x momentum-tercile quota, K=100, six sleeves) through `protocol.evaluate_split` on
  train — and validated against the recorded **validation** streams over the 21 score-pairs that
  have both:

      instrument                        -> validation rho     R2       p        slope
      pairwise RANK rho                                     0.056    0.670     +0.362
      pairwise TRAIN active-return rho                      0.146    0.119     +0.631

  Neither is significant, and **a 0.5 train screen passes four of the five pairs validation put
  above |0.5|** — including the entry's own headline case, `clv756`/`old_half_rev`, at train
  **+0.069** against validation **+0.525**. `amihud126_neg`/`lowvol_gk_neg` goes train +0.157 to
  validation **-0.548**, a sign inversion. Mean train rho +0.211 against mean validation rho
  +0.069: the structure does not just rearrange between splits, it compresses. **What survives is
  one-sided and rests on one observation**: the single pair the train screen refused
  (`decade_rev`/`old_half_rev`, +0.536) did come in at +0.591 on validation. So the instrument is
  blind when it passes and 1-for-1 when it refuses, n=1 — the same shape as the rank IC screen
  (2026-10-20/21), the appraisal ratio (2026-10-14/15) and the matched-null z. **Use it to refuse
  and never to qualify, and do not quote it as having caught the 2026-11-05/06 pairs.**

- **[Measured 2026-11-06/07, nightly] RANK RHO AND ACTIVE-RETURN RHO ARE RELATED BY A REAL LINEAR
  LAW, AND THE LAW IS WHY THE RANK SCREEN CANNOT WORK: THE RANK RHO THAT WOULD PREDICT A 0.5
  OVERLAP IS +0.59, WHICH NO SCORE PROPOSED HERE HAS EVER CARRIED.** 121 different-score book pairs
  (11 reconstructed scores, 17 of the 23 v3 books, validation active returns):

      act_rho = +0.113 + 0.654 * rank_rho    pearson +0.574, R2 0.330, spearman +0.487 (p<0.001)
      bootstrap 90% CI   slope [+0.560,+0.744]   intercept [+0.065,+0.161]   residual sd 0.284

  Three things fall out. (i) **The intercept is +0.113**, so two rank-orthogonal books share a tenth
  of their active return and no more — there is no inherited-factor floor, which PCA on all 23
  streams confirms (PC1 **35.3%**, PC2 20.7%, loadings running +0.311 to **-0.172**, i.e. a contrast
  not a common factor). The 2026-11-05/06 worry that the whole score-hunting programme is
  mis-specified is **refuted as stated**. (ii) **The slope is real**, so rank rho is not noise
  either. (iii) **The decision is all residual.** At rank_rho = 0 the prediction is +0.113 with a
  90% interval of [-0.355, +0.580] and P(act_rho > 0.5) = **8.7%**; observed, 32 of 121 pairs exceed
  +0.5 and **12 of those sat below rank rho +0.2**. A screen whose prediction interval is four times
  its usable signal range cannot be a gate. **Quote the law, use neither screen to qualify, and
  stop proposing scores on a rank table.**

- **[Measured 2026-11-06/07, nightly] CONSTRUCTION DOES NOT CREATE A BET: SAME-SCORE PAIRS CORRELATE
  AT +0.909 IN ACTIVE RETURNS, AND RESEARCH `#406`'s VOLATILITY PRE-SORT IS A NO-OP.** Across the 15
  book-pairs that share a score and differ only in construction (sleeve phase, quota axis,
  retention), validation active-return rho is **mean +0.909, range [+0.852, +0.980]**. Tested again
  as a deliberate operator: crossing the peer quota with a **volatility tercile** instead of a
  momentum tercile — Amihud-Hameed-Kang-Zhang's "design the confound out rather than regress it
  out", the 2026-11-06 research note's best construction idea — leaves `dcorr_low` at rho **+0.953**
  to its sibling, skill unchanged at +0.102, volatility ratio unchanged at 0.86, and the overlap
  with the closed de-risking cluster **RISES** from +0.592 to +0.631; `coskew_low` moves from -0.013
  to -0.010. **A score that selects low-volatility names does so inside every volatility tercile, so
  a quota cannot neutralise it.** Taken with the five paired selection deltas of which four did not
  transfer and one inverted (2026-11-05/06), the rule is now general and should govern session
  planning: **spend trials on scores, not on construction nodes.** Anti-candidates travelling with
  this entry: the volatility-tercile pre-sort as a construction operator, and any paired candidate
  whose two legs share a score.

- **[Measured 2026-11-06/07, nightly — trials #24/#25] THE CLEANEST DEMONSTRATION THIS LAB WILL GET
  THAT A TRAIN SHEET IS WORTH NOTHING: ONE OBJECT SET FOUR SIMULTANEOUS LAB RECORDS ON TRAIN AND
  CAME SECOND-WORST ON VALIDATION.** `rv_dcorr_low_overlap6` is research `#116`'s named open object
  — the Ang-Chen-Xing downside loading with the volatility term divided out,
  `rho_minus = corr(r_i, r_m | r_m < mu)` over 756 days lagged 21, which the note records as never
  measured while the raw downside-BETA sort is refuted by Hou-Xue-Zhang in all eight
  specifications.

      instrument                        this object     previous v3 record
      train skill                         +0.102          +0.067  (decade_rev)
      matched-null LEVEL z                +6.07           +5.2    (#16)
      negation-invariant margin            0.222           0.125  (#22)
      train sub-periods              +0.083 / +0.167      one other object positive in both
      ------------------------------------------------------------------------------
      VALIDATION skill            -0.300 [-0.651, -0.017]   0th percentile of its own null

  `corr(train skill, validation skill)` = +0.048 over nineteen trials has been a statistic in this
  file since 2026-11-05; this is that statistic as a single object. **Had the train-level screen
  that vetoed five of the six sessions before 2026-11-05 still been standing, this would have been
  its star.** Companion result: `#116` is answered and the de-risking axis is closed from the
  CORRELATION side. It was closed twice before through quantities carrying a scale — trial #1's GK
  volatility (slice beta 0.623) and trial #10's cointegrating slope — and `rho_minus` divides the
  scale out of the SCORE without dividing it out of the BOOK, because it selects low-volatility
  names inside every volatility tercile (F5: `#406`'s volatility pre-sort leaves the book at rho
  +0.953 and raises the de-risking overlap to +0.631). **Anti-candidates: downside correlation at
  any window, and the downside loading in any form, beta or correlation.**

- **[Measured 2026-11-06/07, nightly — trial #25] RESEARCH `#118`'s RECONCILIATION FOR THE
  COSKEWNESS LITERATURE IS REFUTED: THE LONG ESTIMATION WINDOW DOES NOT RESCUE THE PREMIUM, IT
  MAKES IT WORSE, AND THE THIRD CO-MOMENT CLOSES.** The note's account of why Hou-Xue-Zhang read
  coskewness as right-signed but insignificant while others recover it is that HXZ estimate the
  third moment from one month of daily returns, while Harvey-Siddique are explicit that odd
  moments are not persistent and that cubed noise is larger than squared noise. Built to the note's
  own unit-free formula `beta_SKD = E[e_i e_m^2] / sqrt(E[e_i^2] E[e_m^2])` at **756 days** — the
  short end of Harvey-Siddique's own 36-72 month grid — the pre-signed most-negative-coskewness
  bucket reads train skill **-0.013** (failing the train gate outright, both sub-periods
  disagreeing at -0.069 / +0.032) and validation **-0.193 [-0.354, -0.054]** at the **0th**
  percentile of its own null. **The window is not the explanation; on this panel the effect is
  absent and the sceptical replication is the one that transfers.** Harvey-Siddique's own
  specification curve already moves the estimate by a factor of two across weighting, window and
  missing-value limit, so no further window is worth a trial. Note the book's own realised daily
  skewness was **+0.03** against its negation's -0.08, so the Harvey-Siddique warning that a Sharpe
  on a negatively-skewed book is partly compensation did not bite here — the object simply has no
  content. **Anti-candidates: coskewness at any estimation window, and the third co-moment in any
  form.**

- **[Method, 2026-11-06/07] THE TWO SIDES OF THE SAME SCREEN, DEMONSTRATED IN ONE NIGHT BY TWO
  TRIALS, AND IT IS THE ONE-SIDED SHAPE EVERY SCREEN HERE TURNS OUT TO HAVE.** `#24` was REFUSED by
  the train active-return screen at **+0.592** to the closed de-risking cluster and validation
  agreed at -0.300; `#25` was PASSED at **+0.306** — the cleanest novelty profile priced that night
  on every column, including max rank rho 0.115 and -0.065 to the log price level — and validation
  refused it at -0.193, 0th percentile. **Refusal side 2-for-2; pass side demonstrated blind.**
  That is the same shape as the rank IC screen (2026-10-20/21), the train appraisal ratio
  (2026-10-14/15), the relabelling rho (2026-10-19/20) and the matched-null z (2026-11-05/06):
  **every pre-trial instrument this lab has built refuses usefully and qualifies not at all.** The
  standing consequence for session planning: a passing screen is not a reason to prefer one
  candidate over another, and with train level, train delta, matched-null z and both correlation
  spaces all spent, **the only non-circular ordering left is the literature's category prior** —
  `research/SUMMARY.md` 2026-11-06 prices it at `p0 ~ 0.25-0.55` for a momentum-shaped mechanism
  against `0.02-0.06` for a frictions-shaped one, and almost every v3 trial so far has been
  frictions-shaped.

- **[Measured 2026-11-07/08, nightly — trials #27/#28, A MATCHED PAIR ACROSS THE CATEGORY PRIOR;
  ANSWERS THE 2026-11-06/07 HANDOVER'S IDEA 3 AND REFUSES IT] THE LITERATURE'S PER-CATEGORY
  REPLICATION RATE — THE ONLY NON-CIRCULAR ORDERING INSTRUMENT THE LAB HAD LEFT — IS INVERTED ON
  VALIDATION BY 0.171 OF SKILL, AND THE IC ORDERING IS INVERTED WITH IT.** The handover's position
  was that `corr(train skill, validation skill)` is +0.048 over nineteen trials and every pre-trial
  instrument here qualifies not at all, so the remaining ordering is `research/SUMMARY.md`'s `p0`
  split: Hou-Xue-Zhang replicate **momentum at 63.2%** against **trading frictions at ~4%**, i.e.
  `p0 ~ 0.25-0.55` against `0.02-0.06`. Tested as a pair matched on every node but the category —
  six features each, 504 days of required own history each, the same closed-form ridge at the same
  12000-row release floor, the same monthly grid, the same fill-lagged cross-sectional rank target,
  the same zero floor, and `moment_book`'s K=100 calendar-peer x momentum-tercile quota in six
  overlapping sleeves, byte-identical to #24/#25:

      arm                                     literature  tradeable IC      t  | val skill        90% CI    null pct
      #27 log(MA_L/P), L = 5..504 days            63.2%       +0.0212  +2.25  |   -0.116  [-0.266,-0.007]      2%
      #28 rho_k = corr(r_t, r_{t-k}), k = 1..6      ~4%       -0.0030  -0.44  |   +0.055  [-0.103,+0.199]     86%

  **The 4% arm beat the 63% arm by 0.171 of skill, and the IC ordering ran the other way too**, so
  the recommended policy would have chosen the worse arm on *both* available grounds. One pair, so
  stated weakly on purpose: what survives is that the prior ordered the two arms' **IC** correctly
  and the IC did not order the **skill**, which is the twelfth instance of 2026-10-24/25's "a
  positive IC with a negative Sharpe skill is the rule on this panel" and the first where the IC was
  already fill-corrected. **Operative consequence: do not plan a session on category prior; if a
  hypothesis quotes one, say that it has been tested once and inverted.** Anti-candidates travelling
  with this entry: the `log(MA_L/P)` term structure at any scale set or estimator, and plain
  multi-horizon own-trend in any learned combination.

- **[Measured 2026-11-07/08, nightly — CORRECTS THE LAB'S MOST-USED INSTRUMENT, AND THE CORRECTION
  IS MONOTONE IN HORIZON] THE REGION-MATCHED IC HARNESS SCORES A SIGNAL AGAINST A RETURN v3's
  EXECUTION MODEL GIVES AWAY. EVERY FAST-SCORE IC IN THIS RECORD IS OVERSTATED BY UP TO 1.8x; EVERY
  SLOW ONE IS UNTOUCHED.** The harness validated 2026-11-04/05 scores a signal at `d` against
  `P[d+21]/P[d]`. v3 fills a row emitted at `d` at each name's **next real close**, so a book earns
  `P[d+22]/P[d+1]`. Region-matched, floor 50, 262 train month-ends, breadth ~433 (identical under
  masked and unmasked ranks — Spearman inside the scored set does not see the rank denominator):

      feature          decision IC      t  |  TRADEABLE IC      t  | retained
      log(MA_5/P)          +0.0484  +6.35  |       +0.0273  +3.64  |    56%
      log(MA_21/P)         +0.0349  +3.82  |       +0.0290  +3.27  |    83%
      log(MA_63/P)         +0.0245  +2.33  |       +0.0244  +2.30  |   100%
      log(MA_126/P)        +0.0173  +1.53  |       +0.0183  +1.59  |   106%

  **Monotone and gone beyond 63 days**, which is a one-close discount and not a specification
  choice. This is why the record has not noticed: it is made almost entirely of 756-day and
  ten-year scores. Two standing rules. (i) **A learner is trained on the fill-lagged target**, which
  is the protocol's convention and not a knob. (ii) **The exchange rate `train skill = 3.37 x rank
  IC` was calibrated on slow scores and must be applied to the TRADEABLE IC.** Rider from the same
  night: the momentum span's gross train skill of **-0.0440** against its ceiling of
  3.37 x 0.0212 = +0.0714 is **-62% of ceiling**, so **the rate's realised band is no longer
  6%-65% — it includes large negative realisations** and is a weaker refusal instrument than the
  2026-11-01/02 width suggested.

- **[Method, 2026-11-07/08 — THE FIRST PRE-TRIAL INSTRUMENT IN THIS LAB WITH A MECHANISM RATHER THAN
  A REGRESSION BEHIND IT] COMPOSE THE FILL LAG WITH `#376`'s ONE-BIT TRUNCATION AND YOU GET THE ONLY
  IC A LONG-ONLY TOP-K v3 BOOK CAN REACH. ON A FAST SCORE IT IS A QUARTER OF THE HEADLINE.** `#376`:
  a top-K book expresses only `in or out`, so its reachable IC is the IC of `1[rank > 1-f]`. At
  `f = 0.10` (the lab's own K/N) on the tradeable target:

      object           full      t  |      BIT      t  |      bot      t  | bit/full
      log(MA_5/P)   +0.0273  +3.64  |  +0.0124  +2.19  |  +0.0275  +3.66  |   +0.45
      log(MA_21/P)  +0.0290  +3.27  |  +0.0071  +1.08  |  +0.0293  +3.32  |   +0.25
      log(MA_63/P)  +0.0244  +2.30  |  +0.0041  +0.52  |  +0.0247  +2.33  |   +0.17
      SPAN trend    +0.0212  +2.25  |  +0.0076  +1.18  |  +0.0213  +2.26  |   +0.36
      SPAN micro    -0.0030  -0.44  |  -0.0055  -1.14  |  -0.0030  -0.45  |   +1.87

  `bot` equals `full` to four decimals on **every** row — `#376`'s result reproduced on a new object
  family — so the information is in the bottom and a long-only book cannot have it. The composed
  chain for #27 is **+0.0311 (t +3.24) -> x0.68 fill lag -> +0.0212 (t +2.25) -> x0.36 one bit ->
  +0.0076 (t +1.18)**, a **4.1x** end-to-end overstatement whose remainder is not distinguishable
  from zero, and the trial then scored -0.116. **Standing rule: quote the one-bit TRADEABLE IC,
  never the full decision IC.** Like every instrument here it is one-sided — it read -0.0055 on the
  arm that scored +0.055 — but its discount is derived rather than fitted.

- **[Measured 2026-11-07/08, nightly] THE NOVELTY SCREEN'S PASS SIDE FAILED IN BOTH DIRECTIONS ON
  ONE NIGHT, WHICH IS THE END OF ITS PASS COLUMN.** Max train active-return |rho| to any recorded
  book was **0.216** (#27) and **0.224** (#28) — the two cleanest profiles ever priced here, both far
  inside the ~0.5 refusal line. `rank_trials` then placed #27 in **M3, the decade-reversal lineage
  and the largest bet on the board**, and #28 in a **new** mechanism (M8). So the pass column missed
  a book buying into the lab's biggest existing bet *and* withheld credit from the night's one
  genuinely new bet. Fourth and fifth demonstrations after 2026-11-06/07's two. **The refusal side
  stands at 2-for-2 and is still the only thing to use; the pass column does not belong in a
  hypothesis.**

- **[Measured 2026-11-07/08, nightly — trial #28] THE BEST NON-`price-trend` RESULT IN THE v3 RECORD
  CAME FROM THE ARM EVERY TRAIN-SIDE AND IC-SIDE INSTRUMENT POINTED DOWN AT, AND IT IS 0.007 OF
  SHARPE FROM CLEARING THE NULL GATE.** `sl_micro_span_masked` — the walk-forward span of own-return
  autocorrelations `rho_k`, `k = 1..6`, over 504 printed days lagged 21 — read train skill
  **-0.057** with sub-periods disagreeing (+0.009 / -0.201), gross **-0.045**, its negation better by
  0.034, span tradeable IC **-0.0030**, one-bit IC **-0.0055**, and not one of its six lags clearing
  |t| = 1.4. Validation: skill **+0.055** [-0.103, +0.199], **4th of 27**, the board's **narrowest
  positive-skill interval**, the **second-highest `P(best)` at 17%** (against #16's 29%), a
  **mechanism of its own**, and validation Sharpe **0.392 against the random-selection null's 0.399
  bar** — the closest any v3 trial has come. Read with #24 the night before (four simultaneous train
  records, validation second-worst), the two nights together say **the train sheet and the
  validation sheet on this panel are not weakly related, they are unrelated — and the free IC
  instruments are no better.** Companion closure: `rho_1` IS Roll's implied effective spread and
  reads **+0.0003 at t +0.05**, so the frictions axis is now closed on the level (2026-10-24/25),
  the trend (2026-10-28/29) and the serial-correlation form — while the *span* of six lags is the
  result above, so whatever is there is not in any single lag.

- **[Method, 2026-11-07/08 — SECOND INSTANCE OF THE COLUMN-AXIS LEAK, AND THE LESSON WAS ALREADY IN
  THE REPO] A ROW-WISE NORMALISER'S DENOMINATOR IS A COLUMN COUNT, AND UNDER PROTOCOL v2/v3 THE
  COLUMN AXIS IS WHERE THE LOOK-AHEAD LIVES. MASK BEFORE RANKING, NOT AFTER.** `features.xs_rank` is
  causal in the time axis and not in the column axis; `protocol.visible_frame` drops columns that
  have not yet been eligible, so a frame truncated by 63 days holds fewer names and every rank in
  every earlier row shifts. Trial `sl_trend_span_wf` was refused at max holdings difference
  **9.90e-03** for exactly this, after `sl_ridge_six_features` was refused for exactly this on
  2026-10-07 and `sl_ridge_six_masked.py`'s header was written to record the fix. **One trial record
  spent on a lesson the repo already owned**; the operative change is procedural — before writing a
  walk-forward or any row-normalised candidate, read the header of the last candidate in its family
  that the causality check refused. Second item from the same night, same shape: **`dataclasses.replace`
  shares `setup.pool_cache`**, so a harness that builds a stressed setup that way scores a stressed
  candidate against an UNSTRESSED pool — the one-signed 2026-11-02/03 error, reachable in one line
  and caught here only because the gross pool was validated against the recorded +0.5361.

- **[Measured 2026-11-08/09, nightly — ZERO trials spent; THE HEADLINE, AND IT IS A DERIVED THRESHOLD
  WHERE THIS LAB PREVIOUSLY HAD ONLY DIRECTIONS] THE REGION-MATCHED NULL GATE IS A PURE SELECTION
  TEST, ITS BAR IS `1.28 x (null sd)`, AND THE WHOLE FAST-SCORE BRANCH IS SHORT OF IT BY A FACTOR OF
  SIX.** The gate (`min_null_percentile = 0.90`) is hard and runs *before* the scout verdict, so it is
  the binding constraint on the entire v3 board; it has refused **11 of the last 13** trials. Put a
  synthetic oracle of controlled quality, `q·z(forward tradeable rank) + sqrt(1-q^2)·z(noise)`, through
  `third_moment.moment_book` (K=100, peer x momentum-tercile quota, six sleeves) and score it against
  its own null on train, 40 draws:

      oracle              1bit IC      t  | book SR  skill | null p50     sd       z   pct | pos
      h= 21 q=0.00        +0.0049  +1.39  | +0.4944 -0.029 |  +0.4994 0.0128   -0.39  38% | 324
      h= 21 q=0.05        +0.0488 +14.48  | +0.5253 +0.002 |  +0.5018 0.0106   +2.22  98% | 324
      h= 21 q=0.20        +0.1896 +60.12  | +0.6594 +0.136 |  +0.5031 0.0132  +11.85 100% | 324
      h=252 q=0.05        +0.0167  +4.67  | +0.5659 +0.042 |  +0.5059 0.0139   +4.33 100% | 323
      h=252 q=0.20        +0.0567 +14.19  | +0.7846 +0.261 |  +0.5113 0.0136  +20.06 100% | 315
      REAL dcorr_low #24       --     --  | +0.6263 +0.102 |  +0.5227 0.0255   +4.07 100% | 144

  **(i) The null is calibrated** — a no-information score lands at its median (z −0.39, 38th
  percentile), the first direct check of that gate in this repo — so the gate asks exactly
  `book Sharpe − null median >= 1.28 x null sd`, with the sd a property of BREADTH and not of the
  score (**0.0255 at 144 positions, 0.0128 at 324**, on train's 5450 days).
  **(ii) The exchange rate from the lab's standing pre-trial number to that edge is NOT a constant**:
  **+0.80** of Sharpe edge per unit of one-bit tradeable IC when the score's information decays inside
  a month, **+3.6 to +4.8** when it lasts a year, and **+4.05** measured on a real unit-free object.
  So the one-bit IC_21 adopted on 2026-11-07/08 is a LOWER BOUND, and the multiplier is set by the
  horizon over which the information is realised, which must therefore be measured as a TERM
  STRUCTURE (with the score's month-to-month rank persistence beside it) and not at one horizon.
  **(iii) Composed with the bar read off all 27 recorded validation nulls** (`null_p90 − null_p50`:
  mean **+0.0693**, median +0.0710, range [+0.038, +0.089], the narrow end belonging to the board's
  broadest book): required one-bit IC at the score's own information horizon is **~0.086 for a fast
  score and ~0.017 for a slow one**. The largest clean one-bit IC_21 ever measured here is
  `log(MA_5/P)`'s **+0.0140**, whose information does not survive the month (IC_252 **+0.0024**), so
  its edge ceiling is **+0.011** against a bar of **+0.069**. **Every fast cross-sectional score
  reachable from this panel's daily closes is arithmetically closed against the null gate, which is a
  derived explanation for the most-repeated fact in the v3 record.** Second instrument in this lab
  with a mechanism rather than a regression behind it — and like the first, **refusal-only**: its pass
  side was built and buried the same night (entry below). Anti-candidates travelling with this entry:
  any fast cross-sectional score as a route to the null gate, and the one-bit IC_21 quoted at a single
  horizon as if it were the reachable quantity.

- **[Measured 2026-11-08/09, nightly — WORSENS THE 2026-10-18 / 2026-10-22 ENGINE ISSUES IN TWO
  DIRECTIONS AT ONCE] THE BACK-ADJUSTMENT CONTAMINANT IS HORIZON-AMPLIFIED FIVEFOLD, AND IT RIDES ON
  RANK CORRELATION RATHER THAN ON UNITS — SO IT IS A CONFOUND IN UNIT-FREE SCORES TOO, AND AT ONE YEAR
  IT DECIDES THEIR SIGN.** `adj_i(t) = raw_i(t)·D_i(t)` with `D_i(t)` the product of every
  distribution factor AFTER `t`. Measured as a score in its own right (one-bit, region-matched, top
  decile, lagged 21d, 252 train month-ends):

      object                          h=21      t  |  h=63      t  | h=126      t  | h=252      t  | h=504      t
      log PRICE level [contaminant] -0.0300  -7.88 | -0.0507 -12.3 | -0.0732 -16.7 | -0.1087 -22.0 | -0.1501 -27.5
      Amihud 126d (raw)             +0.0220  +5.02 | +0.0436  +9.4 | +0.0669 +14.0 | +0.1024 +20.5 | +0.1457 +29.5
      Amihud 126d | log price       -0.0062  -1.37 | -0.0118  -2.5 | -0.0149  -3.1 | -0.0163  -3.0 | -0.0188  -3.2
      volume CV 252d                +0.0103  +2.87 | +0.0194  +5.0 | +0.0291  +7.2 | +0.0418 +10.8 | +0.0553 +14.1

  Monotone, a factor of five across the horizons, and raw Amihud is the contaminant's mirror image at
  every one of them (the record's +0.0194 -> -0.0086 reproduced and extended to the whole term
  structure). **The sharper half: partialling the log price level out WITHIN REGION inverts the sign
  of the lab's clean, unit-free slow objects** — `dcorr_low` IC_252 **+0.0263 -> -0.0224** (t -4.10)
  and the five-year reversal **+0.0187 -> -0.0258** (t -3.41), on rank correlations to the level of
  only -0.246 and -0.303. Unit-free construction does NOT solve this; only the explicit control does.
  **Two standing rules. (a) Any screen at a forward horizon beyond 63 days must partial out the log
  price level, within region, before it is read** — and the arithmetic of the entry above is precisely
  a recommendation to screen at longer horizons, so this is now on the critical path. **(b) Quote every
  long-horizon `t` as an upper bound and lead with the point estimate**: adjacent month-ends share 11
  of 12 months of a 252-day forward window, so the effective n is nearer **21** than 252 (the
  2026-10-26/27 rider, now applying to a whole class of screen).

- **[Measured 2026-11-08/09, nightly] THERE IS NO CONSTRUCTION ROUTE TO THE NULL GATE, AND THE
  STANDING ANTI-CANDIDATES "K AS A KNOB" / "H AS A PARAMETER" / "BREADTH BUYS NOTHING" NOW HAVE A
  MECHANISM AND EXTEND FROM SKILL TO THE GATE.** Two routes were proposed from the entry above's
  arithmetic and both were refuted free. **Breadth** (the bar is 1.28·sd and sd falls with breadth;
  the board's broadest book does carry its narrowest recorded bar, +0.038 against a mean of +0.069;
  the tail-mean arithmetic `z ~ phi(z_f)/sqrt(f)` predicts z flat and peaking ~14% above f = 0.10
  near f ~ 0.3) — measured on a refuted score at K = 100 / 250 / 400, z runs **+4.07 / +2.57 /
  −1.29**: the edge collapses 3.6x and changes sign while the sd falls only 2.3x then 1.75x, so the
  prediction is **wrong in sign**. **Concentration** — varying only the sleeve count, concentrating
  raises the edge and the bar *together* (`dcorr_low` edge +0.1036 -> +0.1359, bar 0.0326 -> 0.0403,
  net z +4.07 -> +4.32), and most of that edge gain is not selection at all: **the replicas inherit
  the candidate's SCHEDULE, so a higher-turnover book's null pays more cost and its median falls**
  (+0.5227 -> +0.4865). On a score with no selection the operator does nothing (#28's span z −1.96 /
  −0.34 / −1.25 at H = 6 / 2 / 1, non-monotone). **The gate amplifies whatever selection is there,
  including its absence.** Anti-candidates: breadth, `K` and the sleeve count as routes to the null
  gate, all three now refused with a mechanism rather than by precedent.

- **[Measured 2026-11-08/09, nightly — SIXTH DEMONSTRATION IN FOUR NIGHTS, AND THE FIRST WHERE THE
  INSTRUMENT WAS BUILT AND BURIED ON ONE NIGHT] THE COMPOSED BAR'S PASS SIDE FAILED ON ITS FIRST
  APPLICATION BY 0.144 IN ITS OWN UNITS.** Of twenty objects screened at the derived bar, exactly one
  passed: the **scale-free left-tail exponent** (Hill's estimator on the worst 5% of a name's own
  756-day returns, which divides the tail's scale out), residualised IC_252 **+0.0195** — the only
  object in the screen whose residualised reading exceeded its raw one — and clean on every novelty
  column: rank rho **+0.087** to 756-day volatility, −0.100 to `dcorr_low`, −0.008 to coskewness,
  −0.044 to the old-half decade score, **−0.028** to the contaminant, +0.201 to own skewness. So it is
  **not** the de-risking axis in costume, which is the one check 2026-11-06/07 demanded. The engine's
  own train backtest then read **skill −0.0810** (sub-periods −0.014 / −0.251), volatility ratio
  **1.175**, maxDD **−60.5%**, null **z −3.04 at the 2nd percentile**, and **the negation better by
  0.130**. Predicted edge **+0.078**; realised **−0.066**. Not shipped: the negation-invariance screen
  (the one screen whose refusal side is 2-for-2) refuses it, and a book with no stated direction has
  nothing for a validation reading to be about. **Every pre-trial instrument this lab has ever built
  refuses usefully and qualifies not at all — now six demonstrations in four nights, and the newest
  instrument did not survive its own night.** Anti-candidates: the scale-free left-tail exponent at
  any window or quantile and the own-return tail index in any form; the up/down semi-deviation ratio;
  time-underwater at any horizon; annual-rank stability.

- **[Measured 2026-11-08/09, nightly — CORRECTS THE STANDING READING OF THE BOARD'S ONLY LIVE RESULT]
  #28'S TRAIN EDGE AGAINST ITS OWN NULL IS −0.0358, THE 2nd PERCENTILE, AGAINST THE 86th ON
  VALIDATION.** The 2026-11-07/08 handover named `sl_micro_span_masked` the one live object on the
  board and "0.007 of Sharpe from clearing the null gate". Priced against its own region-matched null
  on **train**, the same book sits at the **2nd** percentile with a negative edge, at every sleeve
  count tried. So the near-miss is a validation-only fact with no train support whatever — the twelfth
  instance of this panel's train and validation sheets being unrelated, and the first on the object a
  handover proposed to build on. **Carry this figure with every future reading of #28**: it does not
  refute the validation number, but it removes the only corroboration anyone could have assumed it had.

- **[Measured 2026-11-09/10, nightly — ZERO trials spent; THE HEADLINE, AND IT CORRECTS LAST NIGHT'S
  DERIVED BAR INTO THE UNITS EVERY CANDIDATE IS WRITTEN IN] THE NULL GATE'S THRESHOLD IN **SKILL**
  UNITS IS +0.030 ON AVERAGE, NOT +0.069; IT IS CANDIDATE-SPECIFIC OVER [−0.094, +0.145]; AND IT IS
  PREDICTED BEFORE THE TRIAL BY `ln(turnover)` AT R² 0.554, CALLING 26 OF 27 HELD-OUT GATE
  OUTCOMES.** The 2026-11-08/09 entry derived the bar as `1.28 × null sd` = `null_p90 − null_p50` ≈
  **+0.069**. That is the bar measured from the **null median**. Every pre-trial screen here, and every
  number `run_experiment.py` prints, is **skill** = Sharpe − **pool**. The two spaces are 0.039 apart,
  because the 200 replicas inherit the candidate's holdings schedule and pay its costs, so a
  no-information book built the candidate's way **loses to the pool**. Off all 27 recorded v3 trials:

      null_p90 − null_p50  (the bar as recorded):  mean +0.0693  median +0.0710  [+0.038, +0.089]
      null_p50 − pool      (the gap, unmeasured):  mean -0.0390  median -0.0400  [-0.168, +0.087]
      REQUIRED SKILL = null_p90 − pool:            mean +0.0302  median +0.0310  [-0.094, +0.145]

  The gate is **exactly** `skill ≥ null_p90 − pool` and that identity calls all 27 recorded outcomes
  (27/27). **(i) 57% of the +0.069 bar is the construction's own drag**, paid equally by candidate and
  replicas, cancelling in the z-score and not in the skill the lab reports. **(ii) The bar's dispersion
  exceeds its mean** (sd 0.0449 vs +0.0302): `#28` was refused at skill **+0.055** against a bar of
  **+0.062** while `#14` passed at skill **+0.021** against a bar of **−0.013**, so two books with
  identical skill can land on opposite sides. **(iii) It is predictable from the one quantity this lab
  pre-registers reliably**:

      required skill = +0.0862 − 0.0542·ln(ann_turnover)    R² 0.554, t(slope) −5.57, resid sd 0.0306
      turnover  1.0x   1.3x   1.6x   2.0x   2.5x   3.5x   5.0x  10.0x
      bar     +0.086 +0.072 +0.061 +0.049 +0.037 +0.018 -0.001 -0.039
      leave-one-out MAE 0.0243 (vs 0.0310 for the mean); LOO gate call **26/27**, miss = `#28`

  `avg_positions` adds nothing (t −1.10), so it is a **schedule** effect and not a breadth effect — the
  2026-11-08/09 z-space conclusion reached by a second route, now with an exchange rate. **First
  pre-trial instrument in this lab that predicts the GATE rather than the skill**, and the gate refused
  11 of the last 13 trials. Standing use: quote the predicted bar in every hypothesis from the
  pre-registered turnover, beside the candidate's predicted skill. **Refusal-only**, like every
  instrument here — see the entry below for why its pass side is cancelled.

- **[Measured 2026-11-09/10, nightly — THE NEW INSTRUMENT'S OWN ROUTE, PRICED AND REFUTED THE SAME
  NIGHT, AND ITS PAIRED PROOF RECORDED AS UNAVAILABLE] TURNOVER BUYS A CHEAPER GATE AND PAYS FOR IT
  SLIGHTLY MORE THAN IN FULL: THE TWO SLOPES ARE −0.054 AND −0.074 AND THE MARGIN SLOPE IS −0.020 AT
  t −0.53.** Both legs on the same 27 trials:

      d(required skill)/d(ln turnover) = -0.0542  (t -5.57, R² 0.554)
      d(skill)         /d(ln turnover) = -0.0744  (t -2.01, R² 0.139)
      d(MARGIN)        /d(ln turnover) = -0.0202  (t -0.53, R² 0.011)

  Extrapolated from the build point to 10x: the bar falls 0.099, skill falls 0.136, net **−0.037** of
  margin. **Turnover joins breadth, `K` and the sleeve count as a refuted route to the null gate** —
  the fourth, and the first with a measured exchange rate rather than a z-space argument. **The honest
  limit, recorded because it was run before the conclusion was written**: the *paired* version is
  **uninformative on this board**. Six same-lineage pairs exist but vary turnover by only 1.02x–1.70x,
  so per-pair margin slopes explode — **−1.102, −0.294, −0.091, −0.002, +0.022, +4.822; mean +0.559,
  sd 2.130, t +0.64**. The one pair with a real schedule contrast and an unchanged score (`#18` 2.13x
  vs `#19` 1.27x) moved margin by **0.001** (−0.062 → −0.061); `#20`/`#21` and `#22`/`#23` moved it
  0.004 and 0.002; the three pairs whose *score* also changed moved it 0.029–0.119. So the refutation
  rests on a cross-sectional null plus **one** clean paired observation. **The cheap measurement that
  would settle it**: build one score at ~1.6x and at ~8x (the sleeve count is the free knob) and
  compare margins. Free, no trial, and it either confirms or breaks an anti-candidate.

- **[Measured 2026-11-09/10, nightly — RESEARCH `#425` RUN IN FULL AND CLOSED AS AN EXPLANATION, WITH
  ITS MECHANISM CONFIRMED] THE BETA/TRACKING CHANNEL OF SKILL IS REAL, UNIFORMLY NEGATIVE, AND 2.5% OF
  THE BOARD'S SKILL VARIANCE — SO IT IS A TOLL EVERY BOOK PAYS AND NOT A VARIABLE THAT SEPARATES
  BOOKS.** `#425` records a winner portfolio's market beta running 0.964 → 1.271 → 1.166 across the
  formation/holding window and names the lab-facing consequence (skill is a difference of Sharpes and
  does not net beta out), asking for it beside skill rather than as a refusal. Run on all 27 recorded
  v3 trials' stored validation returns through the exact identity
  `skill = a/s_r·√252 + mu_p·(b/s_r − 1/s_p)·√252 = ALPHA + BETA/TRACKING` (residual 6.9e-17):

      beta to the pool        mean +0.984  sd 0.158  [+0.653, +1.419]
      R² to the pool          mean  0.896           [ 0.807,  0.964]
      BETA/TRACKING channel   mean -0.0182 sd 0.0081 [-0.0343, -0.0060]   <- never positive, all 27
      ALPHA channel           mean -0.0373 sd 0.1223 [-0.3292, +0.1427]
      corr(skill, alpha)  pearson +0.998 (R² 0.996) | corr(skill, beta ch) +0.157 (R² 0.025)

  Realised betas really do span 0.65–1.42, so `#425`'s mechanism is confirmed and the board is not
  beta-neutral — but the channel **never changes sign** and is 0.008 of sd, so it is far too small and
  far too uniform to flip a verdict. **`#425` is closed as an explanation of the board's ordering and
  of the train/validation sign instability.** What it leaves is a floor the record did not carry:
  because `b·s_p ≠ s_r` for any book with idiosyncratic variance, **a book with exactly zero alpha
  scores skill ≈ −0.018, not 0.000** — the skill metric charges tracking error, and the charge now has
  a number. Composed with the entry above, the complete requirement at the lab's **1.6x** build point
  is skill **+0.061** → alpha channel **+0.079** → **information ratio vs the pool ≈ 0.24** over 1562
  days. `#16` reads **+0.435**, five books have cleared the gate (`#12`, `#14`, `#15`, `#16`, `#17`,
  all `price-trend`, all one mechanism), and the best non-`price-trend` reading is `#28`'s **+0.262**.
  **The gate is a bar one mechanism on this board clears, not a factor-of-six wall.**

- **[Measured 2026-11-09/10, nightly — REFRAMES THE 2026-11-08/09 LEVEL-CONTROL RULE WITHOUT WEAKENING
  IT] A SLOW, LEVEL-ORTHOGONAL SCORE IS CONSTRUCTIBLE; THE INVERSION LAST NIGHT FOUND BELONGS TO TWO
  OBJECTS' PRICE-LEVEL CORRELATION AND NOT TO SLOW OBJECTS IN GENERAL. TONIGHT'S TWO WERE CLOSED BY
  ORDINARY ABSENCE OF SIGNAL.** Two new objects built from **returns only** (so no stored level can
  enter) and screened one-bit, region-matched, top decile, lagged 21d, over 251 train month-ends from
  1997-01-31, raw and with the mandatory within-region log-`P` control:

      object                                 h=21     h=63    h=126    h=252
      segmentation R²_region − R²_global    -0.0006  +0.0001  -0.0010  +0.0030
        ^ | within-region log P             -0.0028  -0.0045  -0.0073  -0.0074
      segmentation NEGATED                  -0.0122  -0.0182  -0.0262  -0.0313
        ^ | within-region log P             -0.0063  -0.0096  -0.0129  -0.0105
      beta_trend (252d beta − prior 252d)   +0.0023  +0.0014  -0.0017  -0.0064
        ^ | within-region log P             +0.0007  -0.0025  -0.0062  -0.0110
      beta_trend NEGATED                    -0.0066  -0.0016  -0.0096  -0.0224
        ^ | within-region log P             -0.0060  -0.0005  -0.0061  -0.0196
      novelty: segmentation rho to log P -0.044, vol756 -0.177, mom12-1 -0.017
               beta_trend   rho to log P -0.015, vol756 -0.004, mom12-1 -0.039

  `segmentation` = the extra share of a name's 756-day return variance explained by its own region's
  equal-weight return over the global pool's (Bekaert-Harvey segmentation). `beta_trend` = the
  year-on-year change in its 252-day beta to the pool, the object `#425` most directly suggests,
  pre-signed low (Hong-Sraer speculative beta). **Both null, and both fail informatively: every reading
  on both signs is non-positive**, i.e. neither tail beats its region's middle — a U-shape, not a
  direction — so the **negation-invariance screen refuses both** and its refusal side is **3-for-3**.
  **The by-product outranks the objects.** Both were genuinely level-orthogonal (rho **−0.044** and
  **−0.015** against the **−0.246** / **−0.303** that inverted `dcorr_low` and the five-year reversal),
  and consequently **their ICs barely move under the control** (segmentation negated h=252
  −0.0313 → −0.0105; `beta_trend` −0.0224 → −0.0196). So the 2026-11-08/09 control rule is **necessary
  and is not what closes the slow branch**: the three conditions that entry set are satisfiable, two of
  them were satisfied twice tonight, and the binding condition is ordinary signal. **Procedural
  consequence: screen both signs before writing anything** — a single-sign screen would have read
  segmentation's negated −0.0313 (t −3.3) as a signal and missed that the raw side is also non-positive.
  Anti-candidates: `segmentation` (R²_region − R²_global) at any window or sign, and `beta_trend` at any
  window or sign.

- **[Method, 2026-11-09/10] A BAR AND A SCREEN MUST BE QUOTED IN THE SAME SPACE, AND THIS LAB HAS TWO
  THAT LOOK ALIKE.** `edge = book Sharpe − null_p50` and `skill = book Sharpe − pool` differ by
  `pool − null_p50`, which is **+0.039 on average and spans [−0.087, +0.168]** across the 27 recorded
  trials — not a constant, and set by the candidate's own schedule. The 2026-11-08/09 composition
  ("required one-bit IC = 0.069 / rate") is internally consistent in **edge** space and its fast-branch
  closure is unaffected (the shortfall is 0.058 either way); what it cannot do is be read against a
  predicted **skill**, which is what a candidate file states. Standing rule: when quoting a bar, name
  the subtrahend — pool or null median — and convert explicitly before comparing it to anything.

- **[Measured 2026-11-10/11, nightly — ZERO trials spent; THE HEADLINE, AND IT IS A CLOSURE RATHER THAN
  A THRESHOLD] `margin = book Sharpe − null_p90` IS INVARIANT TO THE BENCHMARK (ALGEBRA) AND FLAT IN
  TURNOVER OVER A 10x SPAN (PAIRED MEASUREMENT), SO WITH BREADTH, `K`, THE SLEEVE COUNT AND
  CONCENTRATION ALREADY CLOSED, THE CONSTRUCTION AXIS IS CLOSED FROM EVERY DIRECTION AND `margin`
  RESPONDS TO SELECTION AND NOTHING ELSE.** Two independent routes to one conclusion. **(i) The
  benchmark, by algebra.** The hard gate is `validation Sharpe > null_p90`; the pool appears nowhere in
  it. Replacing the pool `P` by any benchmark `B` shifts both the reported skill and the 2026-11-09/10
  bar by exactly `−(SR_B − SR_P)`, so `margin = skill − bar = SR_book − null_p90` is unchanged. What a
  benchmark swap *does* move: the soft train gate `min_train_skill >= 0` (by **+0.018** in every
  candidate's favour on this panel) and the deflated-skill probability, which deflates skill. **(ii)
  Turnover, by the paired design the record lacked.** Score and construction held identical, only the
  overlapping-sleeve count varied, 200-draw region-matched nulls on train:

      score  hold   turn    skill      bar   MARGIN  null pctile
      rev5     12   1.10  +0.0402  +0.0211  +0.0191     99%
      rev5      6   1.34  +0.0432  +0.0159  +0.0273    100%
      rev5      3   1.67  +0.0357  +0.0056  +0.0301    100%
      rev5      1   2.33  +0.0174  -0.0033  +0.0207     98%
      rev21    12   1.63  -0.0619  +0.0028  -0.0647      0%
      rev21     6   3.01  -0.0680  -0.0196  -0.0484      0%
      rev21     3   5.77  -0.0915  -0.0557  -0.0358     16%
      rev21     1  16.69  -0.2066  -0.1531  -0.0535     21%

      PAIRED:  rev5  (2.1x span)  d(bar) -0.0334  d(skill) -0.0322  d(MARGIN) +0.0011
               rev21 (10.2x span) d(bar) -0.0679  d(skill) -0.0634  d(MARGIN) +0.0045

  **Turnover buys a cheaper gate and pays for it almost exactly in full, per-score.** This also
  **corrects the record in sign**: 2026-11-09/10's cross-sectional `d(margin)/d(ln turnover)` = −0.0202
  was noise (its own t −0.53, R² 0.011); the paired slopes are **+0.0011** and **+0.0045**, so the
  statement is "**flat to within ±0.005 per log unit over 10x**". Do not quote the pooled slope
  (−0.0265) — pooling two scores of different quality across turnover confounds score with schedule,
  which is the artifact the paired design exists to remove. Two by-products. **The F2 bar instrument is
  reproduced from a different design**: pooled `d(bar)/d(ln turnover)` **−0.0626** at R² 0.961 on train
  against **−0.0542** on 27 validation trials. **The drag term is now a measured curve, not an
  inference**: `null_p50 − pool` = −0.0055 / −0.0302 / −0.0752 / −0.1859 at 1.10x / 2.33x / 5.77x /
  16.69x, slope −0.0639 at R² 0.930 — so at near-zero turnover the null median sits essentially *on*
  the pool, and **F2's regression intercept is wrong at the low-turnover end** (+0.086 predicted at
  1.0x against +0.021 measured at 1.10x; it was fitted on a board whose lowest-turnover trial is 1.27x).
  Standing use: a low-turnover candidate's bar comes off this curve, not off that regression.
  Anti-candidates: turnover as a route to the null gate (third refutation, first paired); any
  construction whose case is the benchmark's specification.

- **[Measured 2026-11-10/11, nightly — RESEARCH `#432` RUN IN FULL, BOTH CHANNELS SIGNED, AND ITS NET
  PREDICTION INVERTED ON THIS PANEL] THE EQUAL-WEIGHT POOL REALLY IS A REBALANCED REFERENCE PORTFOLIO
  WITH BOTH OF BARBER-LYON'S BIASES IN IT, BUT THE NEW-LISTING CHANNEL DOMINATES THE REBALANCING ONE,
  SO EVERY RECORDED SKILL IS *OVER*STATED BY +0.032 RATHER THAN UNDERSTATED.** Three variants of the
  pool through the engine's own `equal_weight_targets` / `simulate`: `REB` (official, month-end rows
  over that date's eligible set), `FROZEN` (same schedule, roster frozen at the window start), `BH`
  (one row struck before the window, then pure drift). `REB−FROZEN` is the new-listing channel,
  `FROZEN−BH` the rebalancing channel:

      window        days    n0      REB   FROZEN       BH  newlist    rebal    total
      train         5450   127   +0.524   +0.570   +0.542   -0.046   +0.027   -0.018
      train 97-08   3109   127   +0.300   +0.276   +0.211   +0.024   +0.065   +0.090
      train 09-17   2341   352   +0.936   +0.974   +0.920   -0.038   +0.054   +0.016
      validation    1562   904   +0.337   +0.369   +0.369   -0.032   +0.000   -0.032
      val 18-19      521   904   +0.335   +0.344   +0.300   -0.009   +0.044   +0.035
      val 20-21      521   935   +0.666   +0.681   +0.674   -0.015   +0.007   -0.008
      val 22-23      520   986   -0.120   -0.112   -0.125   -0.009   +0.014   +0.005

  Both channels confirmed in sign (new-listing negative in 6 of 7 windows, rebalancing positive in 7 of
  7) and **neither resolvable** — every |t| <= 1.25 (REB−BH −0.032 at t −0.56; REB−FROZEN −0.032 at
  t −1.25, rho 0.998; FROZEN−BH +0.000 at t +0.00). Three readings. **(i) The rebalancing channel is a
  train fact and not a validation one**: +0.065 / +0.054 on the train sub-periods, **+0.000** over
  2018-2023 — consistent with the standing theorem that rebalancing trades pay only where relative
  prices mean-revert, and this window is where they did not. **(ii) The new-listing channel is the
  larger and steadier half on validation**: the 133 names the pool admits mid-window underperform the
  roster it started with, which is the index-admission selection turning up *in the benchmark*.
  **(iii) The tradeable version is closed free, with a number**: a membership-tenure book (pool minus
  every name admitted since the window start) *is* `FROZEN`, its whole prize is **+0.032**, its own
  turnover is **0.686x** and so its bar is **+0.107** — **0.30 of the bar**. Same verdict as
  2026-10-17/18's index-entry declination, reached from the benchmark side with an estimate **6x
  larger** (that entry priced the fresh-entrant slice at ~0.005; this is the cumulative six-year effect
  of a roster growing 904 -> 1037) and still not close. **Method rule that cost the first run**: a
  benchmark variant whose first decision row lands inside its own scoring window measures its own fill
  ramp — struck at the window start the BH book is only **23% invested on day one**, because v3 fills
  each name at its own next real close, and that artifact alone manufactured a rebalancing channel of
  +0.063/+0.024/+0.074 against the true +0.044/+0.007/+0.014. Assert gross exposure is 1.0 on the
  window's first day. Anti-candidates: the membership-tenure / pool-minus-recent-entrants book at any
  threshold.

- **[Method, 2026-11-10/11 — AND IT WOULD HAVE COST A TRIAL TONIGHT] WHEN AN OBJECT OWES A CONFOUND ON
  TWO AXES, THE CONTROLS GO IN TOGETHER: THEIR JOINT ATTENUATION IS NOT THE PRODUCT OF THEIR
  MARGINALS.** The lab mandates two controls on separate schedules — the within-region log-`P` control
  for any screen beyond h = 63 (2026-11-08/09) and the de-risking-in-costume check for any object
  correlated with volatility (2026-11-06/07). Tonight's conditional object (below) at h = 252:

      raw                                      +0.0193
      within-region log P only                 +0.0147   (-24%)
      volatility-residualised only             +0.0128   (-34%)
      BOTH                                     +0.0032   (-83%,  t +0.37)

  The product of the marginals predicts **+0.0098**; the measured joint is a third of that. **Either
  control alone would have licensed a trial.** First instance recorded here of an object surviving each
  mandatory control singly and dying under both. Related trap in the same block: the naive confound
  story was also wrong in *direction* — a plain volatility pre-sort does not produce the lift, it
  produces the opposite sign at short horizons — so only the *residualised* conditioner settles the
  question, and reading the raw and the vol-sorted sheets side by side is actively misleading.

- **[Measured 2026-11-10/11, nightly] THE SLOW BRANCH'S INVENTORY IS NOW THREE-FOR-THREE EMPTY ON
  SECOND-MOMENT OBJECTS, AND `#427`/`#428`'s REVERSION-SPEED CONDITIONER IS THE THIRD.** The
  Lo-MacKinlay annual variance ratio, `VR = Var(252-day log return) / (252 · Var(1-day log return))`
  over a trailing 2520 days lagged 21 — built from log **differences** only, so the back-adjustment
  constant cancels identically (rank rho to the log price level **−0.082**, against the −0.246 / −0.303
  that inverted `dcorr_low` and the five-year reversal; rho +0.305 to vol756, −0.012 to mom12-1, −0.131
  to the old-half score; panel median VR **0.695**, i.e. the typical name mean-reverts at the annual
  scale). One-bit region-matched IC, top decile within region, 251 train month-ends, **both signs**:

      object                                 h=21     h=63    h=126    h=252
      vr  (high VR = trending)             +0.0085  +0.0106  +0.0105  +0.0059
        ^ | within-region log P            +0.0053  +0.0053  +0.0025  -0.0054
      vr  NEGATED (low VR = reverting)     +0.0006  -0.0030  -0.0024  -0.0020
        ^ | within-region log P            +0.0026  +0.0003  +0.0023  +0.0041

  Max |reading| **+0.0106** at t +1.64, dead under the mandatory control, against a required slow-score
  one-bit IC of ~0.017: short by 1.6x raw and 3-7x controlled. **Null on both signs.** Its conditional
  use — `#427`/`#428`'s rule that selection on an extreme past return is selection on a *transitory*
  component, so the old-half reversal should work better where the name's own reversion is fast —
  reads +0.0452 (low-VR half) against +0.0259 (high-VR half) and +0.0369 unconditional, correctly
  signed at all four horizons, and is **the object killed by the joint controls in the entry above**.
  **Pattern across three nights: `segmentation`, `beta_trend` and `vr` were all genuinely
  level-orthogonal and all null on both signs, and all three are second-moment or variance-share
  objects.** The construction test last night set is satisfiable and cheap; the shape that keeps
  failing is the *object class*. Standing consequence: a next slow proposal needs a mechanism that
  predicts a cross-sectional **first** moment. Anti-candidates: the Lo-MacKinlay variance ratio at any
  scale, window or sign, standalone; the variance ratio as a conditioner on any selection score; and
  (independently corroborated here with a term structure rather than a precedent) the volatility
  pre-sort as a construction operator — its own conditional difference is **sign-unstable across
  horizons**, −0.0071 at h=21 against +0.0073 at h=252, |t| <= 1.46 throughout.

- **[Measured 2026-11-11/12, nightly — a correction to this file's PRIMARY INSTRUMENT, not to any
  gate] THE ONE-BIT REGION-MATCHED bps SCREEN IS UPWARD BIASED IN A SCORE'S CORRELATION TO
  VOLATILITY, THE BIAS IS MONOTONE AND MEASURED ON INFORMATION-FREE SCORES, AND IT IS THE MECHANISM
  BEHIND THIS FILE'S OWN "A CLEAN SCREEN IS NOT EVIDENCE".** The screen — mean forward return of the
  top decile *within region* minus that region's eligible mean, in bps — is an **arithmetic** mean of
  **simple** returns read against a **Sharpe** gate, which is approximately a log objective. For a
  fixed median an arithmetic mean of simple returns rises with the slice's variance, so any score
  that sorts on volatility in *either* tail reads positive with no signal at all. At h = 252, on
  scores `w·rank(vol126) + (1−w)·rank(noise)` whose noise is i.i.d. and **carries no information
  about returns**:

      w on volrank   rho to vol126    simple bps        log bps         gap
         0.00           +0.039        +55.8(+0.31)    +12.0(+0.07)     +43.9
         0.25           +0.294       +222.8(+1.05)    -48.8(-0.28)    +271.7
         0.50           +0.643       +290.2(+0.86)   -296.1(-1.02)    +586.3
         0.75           +0.915       +531.2(+1.04)   -349.0(-0.73)    +880.2
         1.00           +1.000       +512.5(+0.92)   -525.5(-1.03)   +1038.0

  The gap is ~`1000 × rho_vol` bps at h252 and ~`230 × rho_vol` bps at h63, and it is **~zero for a
  vol-orthogonal score** (+44 bps, t +0.07) — which is the clean form of the claim: the artifact is
  the Jensen term, it is proportional to the score's volatility loading, and it vanishes when that
  loading does. **Repair, one line: read the screen on `log1p` forward returns, and report
  `simple − log` beside it as the variance toll the Sharpe gate will charge.** Three riders.
  (i) **No gate, trial or recorded number is wrong because of this** — the gates were always
  Sharpe-based; it is every *screen* reading in this file whose magnitude is affected.
  (ii) **Entries closed on a null stay closed**: the bias inflates, it does not hide, so a bps null
  is a log null or better. It is the entries whose case was a *positive* bps reading later refused by
  a trial whose record should now carry the correction. (iii) **The negation-invariance screen's
  verdicts stand but its stated reason was wrong**: an object positive on both signs in simple bps is
  vol-correlated, not U-shaped — tonight's two jump objects read +499.8/+98.7 and +285.2/+178.0 at
  h252 in simple bps and are flat nulls on both signs in log space. Re-read in log space before
  calling anything U-shaped.

- **[Measured 2026-11-11/12, nightly] M3 — THE OLD-HALF REVERSAL, THE ONLY OBJECT ON THE v3 BOARD
  THAT CLEARS THE NULL GATE — SURVIVES THAT CORRECTION, AND BOTH ITS CONTROLS INVERT UNDER IT. THE
  LAB'S ONE MECHANISM IS A GENUINE CROSS-SECTIONAL FIRST-MOMENT EFFECT.**

      object                 sign  rho_vol    h63 simple / LOG          h252 simple / LOG
      m3_oldhalf (lead)        +1   -0.178   +72.6(+2.36) +66.4(+2.29)  +299.9(+2.14) +259.3(+2.14)
      m3_oldhalf (lead)        -1   -0.178   -29.0(-0.58) -56.4(-1.03)  -308.8(-1.45) -319.3(-1.16)
      recent_half (control)    +1   -0.129   +90.5(+0.93) -29.7(-0.36)  +666.9(+1.14) -108.3(-0.23)
      amihud126 (refuted)      +1   +0.085   +62.9(+1.26) +36.2(+0.78)  +527.2(+1.64) +297.1(+1.38)
      -vol126 (refuted)        -1   -0.992   +92.7(+1.02)-135.0(-1.36)  +512.5(+0.92) -525.5(-1.03)

  M3 attenuates **9% at h63 and 14% at h252 with no movement in `t`**, its `rho` to volatility is
  **−0.178** so the artifact runs *against* it, its negation side stays correctly signed in log
  space, and it reads the same on both date grids (quarterly: +64.8/+61.3 and +508.7/+444.9). Its own
  matched control **inverts** — so `#13`'s recorded refusal was right and its apparent +667 bps at
  h252 was the artifact in full — and `-vol126` inverts completely. `amihud126` loses 44% of its h252
  reading and stays a null, so `liquidity-volume`'s closure is unaffected in verdict while part of
  its magnitude was artifact. **Scope, stated because it is easy to over-read:** this changes no
  recorded number. M3's validation skill is still **+0.124, 90% CI [−0.11, +0.42], DSR 0.1635**, and
  `#393`'s power constraint is untouched. What it removes is the live possibility that the lab's only
  positive object was a variance artifact, and it does so with an instrument that does not share the
  bias every earlier screen of M3 shared.

- **[Method, 2026-11-11/12] THE PHASE LOTTERY LIVES IN THE SCREEN AS WELL AS IN THE REBALANCE GRID,
  AND ITS WORKED EXAMPLE COST NOTHING.** 2026-10-27/28 established that a coarse rebalance grid is a
  phase lottery. The same is true of the *screen's* date grid at long horizons, where ~20
  non-overlapping observations are all there are: `pead_sign_skip21` read **+510.4 bps (t +2.08)** at
  h252 on the monthly grid and **+43.1 (t +0.12)** on the quarterly one — the same statistic, the same
  object, a factor of twelve apart on a phase choice. **Standing rule added: read every long-horizon
  screen cell on both date grids before believing it.** It is one line, and tonight it separated a
  real object (M3, which agrees across grids) from an artifact (the PEAD proxy, which does not).
  Anti-candidates travelling with this entry: **the jump/diffusion partition of the trailing return at
  any threshold, window or sign, standalone or as a volume-split contrast** (3σ/63d and 2σ/126d, both
  signs, four horizons, all null — and genuinely level- and vol-orthogonal, rho ≤ 0.06, so the null is
  not a confound); **the signed PEAD proxy — the sign or standardised magnitude of the largest
  volume-confirmed move in the trailing quarter, with or without a 21-day skip**; and **any object
  whose case is a positive one-bit reading in simple bps alone**.

- **[Measured 2026-11-12/13, nightly — free, train only] A SCORE'S OWN-HISTORY DEPTH IS A HARD
  CONSTRAINT ON THIS PANEL, AND IT IS THE BINDING ONE FOR THE LAB'S ONE LIVE OBJECT.** M3's parent
  score (the old-half reversal) needs ~108 months of a *name's own* monthly history. On this panel
  that yields **0 scorable eligible names before 1999, 33-36 — all US — through 2003, 242 in 2005,
  and 818 by 2017**, with **one** region clearing 20 scorable names until 2009 and six from 2013.
  `#16` requires `len(sc) >= 50` to pick and holds the equal-weight pool otherwise, so **its book
  does not exist for the first seven to eight years of the train split**, and the protocol's reported
  `1997-2008` sub-period is a window in which the book held the pool for about two thirds of its
  length. **Standing rule: screen every new score for own-history depth before anything else.** A
  score needing `m` months of own history has a usable cross-section on this panel only from roughly
  `1990 + m/12 + 5`; at `m = 108` that is 2005. This applies to all six M3-lineage trials (`#12`-`#17`),
  so the protocol's train sub-period columns mean something different for them than for a 126-day
  score. One block, and it was worth running before each of those six.

- **[Measured 2026-11-12/13, nightly — free, train only] `#389`'s CUMULATIVE ACTIVE-RETURN CURVE RUN
  FOR THE FIRST TIME, AND M3's TRAIN CASE IS FOUR YEARS ON A 23-NAME SINGLE-REGION BOOK.** Gross,
  monthly, within-region top-10%, against the equal-weight eligible pool on the same days:

      start   n    total      t     2nd half (t)    ex-best-12m      max underwater   up-months
      1997   166  +4643bps  +2.66   +1115(+0.95)    +3046 ( 66%)          72m            60%
      2005   155  +3048bps  +1.87   +1149(+0.99)    +1916 ( 63%)          72m            59%
      2009   107   +558bps  +0.44    +484(+0.51)     -383 (-69%)          72m            54%

  **82% of the twenty-one-year drift is 2004-2008** (+3803 of +4643), on a book of **23-29 names, all
  US**. From 2009 — the only era with a real cross-section — the whole gross selection channel is
  **+558 bps over nine years, `t` +0.44**, and it goes **negative** once its best twelve months are
  removed. Graded on Goyal-Welch's four conditions as `#389` translates them: significance and upward
  drift pass; **condition 3 (drift not concentrated in one short stretch) fails outright**; condition 4
  fails on power. By `#390`'s taxonomy that is the **low-power** signature (poor late, not negative)
  rather than mis-specification, so the object is **weakened, not closed** — n = 107 at `t` +0.44
  cannot tell a null from a +190 bps/yr effect. **Standing rule: run `#389` on every object before a
  candidate file is written, and read the ex-best-12-months statistic** — it is one line and it
  separated M3 (66% of the drift survives) from its own matched control `recent_half` (**9%**) and from
  two objects that go *more* negative. **Consequence for the record:** `#16`'s reported 2009-2017 train
  skill of +0.053 is **not its selection channel**, which is +93 bps/yr at `t` +0.64 all-region over
  that window — consistent with `#16`'s own F6 null, where the overlapping-sleeve operator hands a
  *meaningless* score +0.0167 of net skill. Nothing here moves a recorded number, the board, the gate
  or the deflator; M3's validation skill is still +0.124, 90% CI [−0.11, +0.42], DSR 0.1635. What it
  removes is the basis for building on M3.
  **Anti-candidate travelling with this entry: the US-only (or non-US-only) restriction of M3, or of
  any score, justified by a region split.** M3 is a US effect — US +189 bps/yr (`t` +1.25) against the
  five non-US regions' **−72 (`t` −0.35)** over 2009-2017 — but the claim exists only in paired form,
  where it is **+224 bps/yr, `t` +1.05, 90% CI [−127, +574]**. The interval contains zero comfortably;
  this is "a hypothesis whose case is a train sheet".

- **[Method, 2026-11-12/13 — CORRECTS the 2026-11-11/12 entry above in half its domain] THE JENSEN
  TOLL IS CONFIRMED ON REAL SCORES AT THE PREDICTED SLOPE, AND IT HIDES AS WELL AS INFLATES.** The
  toll (`simple − log` bps) measured on nine real scores at frac 0.10, each with its own within-region
  `rho_vol`, is monotone and **crosses zero where `rho_vol` does** — an independent corroboration of
  the information-free calibration:

      rho_vol   -1.00  -0.69  -0.43  -0.24  -0.17  +0.02  +0.08  +0.17  +0.24  +0.43  +0.69  +1.00
      toll h252  -401   -328   -184    -58    +79    -53    +61   +261   +413   +749   +780   +991

  **So "every entry closed on a null stays closed — the bias inflates, it does not hide" is true only
  for `rho_vol > 0`.** For a score whose selected slice is *low* volatility the toll is negative and
  the simple-bps screen reads **below** the truth. Three standing anti-candidates were closed on
  readings the bias ran against (h63 → h252, simple → log): `lowvol126` −79.0/−286.7 → **+19.0/+114.1**;
  `lowbeta252` −88.5/−293.0 → **−9.5/+34.5**; `prox52w` −46.2/−146.7 → **+4.6/+37.1**. All three move
  from clearly negative to **flat**; **every verdict stands** (none reaches a positive with a usable
  `t`) and only the recorded reason changes. The correction is worth more than the verdicts: it
  **unifies the log-space screen with the lab's own "Sharpe is flat in beta on this panel" mechanism**
  (2026-10-09/10, measured directly), which predicts exactly zero log-space excess and a toll equal to
  the whole simple-bps reading for a pure risk score. The simple-bps screen had been contradicting the
  direct measurement; the log-space one agrees with it.

- **[Method, 2026-11-12/13] RUN THE JOINT MANDATORY CONTROLS *BEFORE* ANY REGION OR BREADTH SWEEP, NOT
  AFTER — THE ORDERING IS WORTH A `t` OF +2.80.** A region sweep of the nine-score battery over
  2009-2017, run **without** the within-region log-`P` control at a horizon far beyond 63 days,
  nominated `amihud126` at **+1036 bps/yr (`t` +2.80) on US and +510 (`t` +2.77) on non-US** — the only
  score positive and significant in *both* halves of the panel, four times M3's US reading. Amihud is
  `|r| / (close × volume)`, i.e. proportional to `1/price`, and therefore a direct function of the
  back-adjusted level the engine issues of 2026-10-18 / 2026-10-22 are filed about. Under **both**
  controls applied jointly (rank-space OLS residual on log `P` and `vol126`, within region, before any
  selection) it is **−99, `t` −0.66**: **110% of the reading gone and the sign inverted.** Third
  independent reproduction of the contaminant, now at book level rather than IC level, and
  `liquidity-volume`'s closure is reconfirmed from a direction the record did not have. Two riders from
  the same table: **`rank_stability` is the only score the control strengthens into significance**
  (US +212 → **+483, `t` +2.10**) and its non-US twin dies (+235 → +45, `t` +0.27), so by the paired
  logic above it is not evidence and `annual-rank stability` **stays closed** — with the new note that
  the control *raises* it; and **`lowvol126` has now been read as a negative by two independent biases
  that both run against it** (the Jensen toll and the level contaminant), reading +376 bps/yr (`t` +1.14)
  on US and +22 (`t` +0.10) on non-US once corrected for both — a null, which is the third instrument to
  converge on "flat in beta". **Anti-candidate: raw Amihud or any `1/price`-proportional construction
  at any window.**

- **[Measured 2026-11-12/13] THE BREADTH AXIS IS CONFIRMED CLOSED IN THE CORRECTED INSTRUMENT, FROM
  BOTH DIRECTIONS.** The 2026-11-11/12 handover asked for M3's breadth question at frac =
  0.05/0.10/0.25/0.50 in log space, to reopen the axis if the reading were "flat to 0.25". **It is not
  flat** (log bps, monthly grid; quarterly in parentheses):

      frac    names        h63 LOG              h252 LOG
      0.05      19    +124.1 (+96.0)        +287.4 (+250.5)
      0.10      37     +72.4 (+63.8)        +326.3 (+269.8)
      0.25      93     +55.1 (+61.7)        +217.1 (+222.2)
      0.50     186     +20.5 (+13.2)        +127.3 (+111.0)

  The per-name reading **decays** — 0.10 → 0.25 costs 18-33% across the four cells, 0.25 → 0.50 a
  further 62-79% — and a book earns the per-name excess on its whole book, so that is a declining
  active return. **The 2026-11-08/09 closure is confirmed rather than reopened**, now from an
  instrument that does not share the bias the original used, and the two compose into a refusal from
  both directions: widening lowers the bar but collapses the edge (z +4.07/+2.57/−1.29 at
  K = 100/250/400), narrowing raises the edge but raises the bar with it (null sd 0.0255 at 144
  positions against 0.0128 at 324). `#16` already sits at frac ≈ 0.17. **No construction route remains
  in either direction**, which together with 2026-11-10/11's benchmark and turnover closures leaves
  `margin` responding to selection alone.

- **[Measured 2026-11-13/14, nightly — ZERO trials spent; THE HEADLINE, AND IT IS THE MISSING NULL
  FOR THIS FILE'S MOST-USED INSTRUMENT] THE ONE-BIT REGION-MATCHED LOG-SPACE SCREEN IS UNBIASED IN
  LOCATION AT EVERY PERSISTENCE LEVEL, BUT ITS DISPERSION RISES ~4.5x IN THE SCORE'S OWN
  MONTH-TO-MONTH RANK PERSISTENCE — SO EVERY SLOW OBJECT EVER PRICED HERE WAS READ AGAINST AN
  IMPLICIT ZERO INSTEAD OF A BAR OF ~32 log bps AT h63 AND ~102 AT h252.** The 2026-11-11/12
  calibration used `w·rank(vol126) + (1−w)·noise` with the noise **reseeded every date**, i.e. it
  calibrated this screen at *zero* persistence and found a location bias proportional to `rho_vol`.
  That result is untouched and correct. What it never asked is the null's **dispersion**, and every
  slow object this lab screens sits at the far end of the persistence axis: measured `phi_1m`
  (within-region month-to-month rank autocorrelation) is **+0.977** for M3's parent score, **+0.966**
  `vol126`, **+0.962/+0.965** the signed-volume imbalance, **+0.884** 12−1 momentum. A
  zero-information AR(1)-in-rank-space score, 24 draws per level, h252 LOG bps, grid ME, raw:

      phi_1m     0.000    0.700    0.900    0.970    0.995
      mean        -0.2     -4.6     -4.2     +1.2    +13.2      <- location stays at zero
      sd          22.9     59.8     71.0    107.7     97.9      <- dispersion rises 4.5x

  Fixed at `phi = 0.96`, 40 draws, full train window, both date grids (LOG bps):

      grid ME   h21    h63   h126   h252        grid QE   h21    h63   h126   h252
      raw  sd   11.0   32.0   57.2  102.1       raw  sd   17.5   32.0   60.6  120.3
      raw p90  +15.5  +32.9  +65.4 +117.3       raw p90  +25.1  +36.3  +58.9 +116.6
      ctl  sd   11.5   32.1   60.5  110.9       ctl  sd   15.7   32.3   60.3  119.4
      ctl p90  +10.9  +42.6  +87.0 +185.9       ctl p90  +20.2  +37.5  +70.4 +154.6

  **Two standing rules. (i) Read a long-horizon cell as a `z` against a persistence-matched null,
  never as the date-level `t`.** The 2026-11-08/09 rule ("quote every long-horizon `t` as an upper
  bound … effective n nearer 21 than 252") is a heuristic with one number in it; the inflation is
  **not** a constant, because it depends on the score's own autocorrelation structure and not only on
  the horizon — M3's h252 ME reading carries `t +7.4` and **z +3.93** (1.9x), the signed-volume
  imbalance `t +6.6` and **z +1.79** (3.7x). **(ii) Measure the bar on the reading's OWN window.**
  Same horizon and persistence, h252 raw sd by window: **164** (144 month-ends, 1997-2008, 0-279
  scorable names), **217** (60, 2004-2008), **100** (48, 2009-2012, 282-520 names), **80** (48,
  2011-2014), **77** (60, 2013-2017, 530-804), **62** (108, 2009-2017), **102** (252, full train).
  It is not `1/sqrt(n_dates)` — dispersion falls with the cross-section's width too, and on this
  panel width and date count move together. **Any sub-period comparison in this file that compared
  raw bps across windows compared numbers drawn from different nulls.** Scope, stated because it is
  easy to over-read: **no gate, trial, verdict, DSR or recorded number changes** — the gates were
  never built on this screen. What changes is the *reason* attached to a screen-based closure, and
  in the direction of making the closures firmer. Anti-candidates travelling with this entry: any
  long-horizon screen reading quoted as a date-level `t`; any sub-period claim read against a bar
  measured on a different window.

- **[Measured 2026-11-13/14, nightly — CORRECTS THIS SESSION'S OWN FIRST TABLE, AND REPRODUCES THE
  2026-11-12/13 COVERAGE AUDIT BY AN INDEPENDENT INSTRUMENT] M3 CLEARS THE PERSISTENCE-MATCHED BAR
  ON THE FULL TRAIN WINDOW AND IS A NULL ON THE ONLY ERA WITH A REAL CROSS-SECTION: z +0.18
  CONTROLLED OVER 2009-2017, AND SIGN-UNSTABLE ACROSS ADJACENT SUB-WINDOWS.** The full-window sheet
  qualified exactly one of six objects, which read as two independent instruments converging on the
  board's one live result. With the bar re-measured on each sub-window (h252, grid ME, LOG bps):

      window      dates  M3-scorable   bar sd raw/ctl    M3 raw         M3 ctl
      1997-2008    144      0-279         164 / 155     +723.0 z+4.18  +595.9 z+3.35
      2004-2008     60     35-279         217 / 238     +731.4 z+3.37  +703.5 z+2.97
      2009-2012     48    282-520         100 / 113     -234.6 z-2.09  -390.1 z-3.34
      2011-2014     48    469-728          80 /  70     +192.3 z+3.10   +44.6 z+1.67
      2013-2017     60    530-804          77 /  79     +218.6 z+2.91  +162.7 z+2.27
      2009-2017    108    282-804          62 /  69      +84.0 z+1.58   +10.8 z+0.18

  The full-train **z +3.93** is carried by 1997-2008 — the window the coverage audit showed holds 0
  scorable names before 1999 and 33-36, all US, through 2003 — plus a 2013-2017 stretch, with an
  **opposite-signed** hole between them. **So the new instrument does not corroborate M3**; it
  sharpens the previous session's finding from "82% of the drift is four years" to "sign-unstable
  across adjacent sub-windows of the era that has the names". **Multiplicity caveat, and it is
  load-bearing**: the sweep is 3 objects x 6 windows x 2 horizons x 2 control states = **72 cells**,
  so a |z| near 4 somewhere in it is expected under the global null, and the individual readings are
  **not** claimed — not M3's 2009-2012 negative, not the flow imbalance's +4.03 nor 12−1 momentum's
  +3.48 at 2011-2014 h252 ctl (both nulls in every adjacent window). The one asserted reading is the
  **pre-registered** one: 2009-2017, the window the preceding handover named in advance. **Standing
  rule: name the window before measuring it** — a 48-to-60-month window on this panel will produce a
  `z` of 3 on request. Nothing here moves M3's recorded validation skill (+0.124, 90% CI [−0.11,
  +0.42], DSR 0.1635), the board, the gate or the deflator.

- **[Measured 2026-11-13/14, nightly] THE MANDATORY JOINT CONTROL IS CALIBRATED FOR THE FIRST TIME
  AND IT PASSES CLEANLY: IT REMOVES WHAT IT SHOULD AND MANUFACTURES NOTHING.** Mandated on
  2026-11-08/09 (within-region log-`P` for any screen beyond h = 63) and jointly with `vol126` on
  2026-11-10/11, applied nine times since, never checked — and the record contains a precedent for
  the control *creating* a reading (2026-11-12/13's `rank_stability`, US +212 → +483). Checked
  because the night's new object flipped sign under the control by far more than its `rho` to the
  controls (+0.09, −0.11) could explain. Information-free and reference scores, h252 LOG bps, grid
  ME, through the within-region rank-space OLS residual:

      score                                   rho_logP     raw     controlled
      noise_iid (reseeded each date)            +0.00      +3.4       -0.4
      noise with the new object's logP load     +0.10    -163.9      -18.8
      noise with the new object's vol load      +0.01     +51.5       +4.0
      log P itself                              +1.00   -1020.9       +0.1
      vol126 itself                                --    -482.7     -145.0

  **Log `P` itself goes from −1021 to +0.1.** So controlled positives elsewhere are not control
  artifacts — which is what made the previous entry's era decomposition the right next question
  rather than an instrument hunt. Two re-reads fall out free, each reconfirming a standing closure
  from a direction the record did not have: **`vol126` is a null under the joint control** (z −1.0 to
  −1.6 against raw −4.7 to −5.7), the third independent instrument to converge on "Sharpe is flat in
  beta on this panel"; and **`amihud126` is a null under it** (z −0.7 to −1.0 against raw +1.0 to
  +2.1), reproducing the back-adjustment contaminant a **fourth** time and reconfirming
  `liquidity-volume`'s closure. **Plain 12−1 momentum** is the one cell that looked capable of
  reopening a closed object — controlled z +2.05 to +2.45 on the full window, both grids — and it
  collapses to **z −0.06 (h63) / +0.25 (h252) over 2009-2017**, its positive coming entirely from
  1997-2008 (z +2.61/+2.62). It stays closed, with the note that the joint control *raises* it on the
  thin window exactly as it raised `rank_stability`.

- **[Measured 2026-11-13/14, nightly] THE SIGNED-VOLUME IMBALANCE IS A NULL, AND IT IS THE FIRST
  OBJECT IN SEVERAL SESSIONS TO CLEAR THE OWN-HISTORY-DEPTH PRE-SCREEN OUTRIGHT AND STILL FAIL ON
  SIGNAL.** `imb = sum(sign(r)·w) / sum(w)` over W trading days lagged 21, `w` = share volume or
  dollar volume, W ∈ {252, 756}. Chosen because it meets all three conditions the record puts on a
  next slow proposal: it predicts a cross-sectional **first** moment (the standing requirement after
  `segmentation`, `beta_trend` and the variance ratio went three-for-three empty on second-moment
  objects), it is a **volume ratio** so the back-adjustment level cancels by construction, and it is
  **slow**, so its branch of the derived bar is ~0.017 one-bit IC and not the arithmetically-closed
  ~0.086. Mechanism: Chordia-Subrahmanyam / Campbell-Grossman-Wang order-imbalance persistence.
  **Depth: 153 scorable eligible stocks in 1997 rising to 806 in 2015 — no coverage hole at all**,
  against M3's 0-before-1999. Novelty, within-region name-weighted Spearman: log `P` +0.07/+0.10,
  `vol126` −0.11, `amihud126` +0.02, `m3_oldhalf` +0.08/+0.13, **12−1 momentum +0.65 at W=252 and
  +0.39 at W=756** — so the 252-day version is substantially momentum in costume and was never the
  live one. Readings (LOG bps, `z` against the `phi`-matched bar):

      cell                      h21     h63    h126    h252
      ME raw                   +9.2   +14.2    +9.3   -95.8   (z +0.96/+0.49/+0.16/-0.99)
      ME controlled           +14.7   +54.6  +108.6  +212.5   (z +1.29/+1.66/+1.75/+1.79)
      QE raw                  -41.6    +1.0   -35.4  -168.2   (z -2.41/+0.17/-0.48/-1.31)
      QE controlled           -18.2   +57.9   +94.4  +203.4   (z -1.02/+1.88/+1.56/+1.73)
      2009-2017 raw / ctl        --   -49.3/+1.2      -86.3/+60.4  (z -2.35/+0.05, -1.16/+0.90)

  **Raw is non-positive at every horizon beyond h63 on both grids**; the controlled h252 reading of
  +212.5 is `t +6.6` by the screen's own date-level statistic and **z +1.79** against the matched
  bar. Its only convincing cells are in **2004-2008** (h63 raw z +2.87) — the same thin-cross-section
  window that flatters M3, which was the fourth demonstration in one night that that window will
  nominate almost anything. **Anti-candidates: the signed-volume imbalance at any window, either
  weight, standalone; and any nomination coming out of the 2004-2008 window alone.**

- **[Method, 2026-11-13/14 — AN ERROR OF MINE, FOUND AND QUANTIFIED INSIDE THE SESSION] A FREE
  "TRAIN-ONLY" SCREEN LEAKS VALIDATION UNLESS THE FORWARD WINDOW IS TRUNCATED TOO, NOT JUST THE
  DECISION DATES.** Restricting decision dates to `<= 2017-12-31` is not enough: at h = 252 the last
  ~12 monthly dates read forward returns out of 2018. The fix is to **drop** any date whose forward
  window passes the train boundary rather than truncate it (truncating silently shortens the horizon
  and biases the cell toward the shorter one). Recorded with its magnitude because a suppressed one
  is worse than a disclosed one: it moved M3's h252 ME raw reading +380.3 → +406.5 (z +3.89 → +3.93)
  and the bar's h252 raw sd 96.5 → 102.1, and no conclusion turned on it. The general form, and it is
  why this was caught at all: **the first thing an uncalibrated instrument needs calibrating against
  is its own harness** — the block's subject was that this screen had never had a null, which is
  exactly the frame in which one checks the plumbing.

- **[Measured 2026-11-16, nightly — ZERO trials spent; THE HEADLINE, AND IT IS THE FIRST STATISTIC
  IN THIS LAB THAT PRICES THE WHOLE SEARCH RATHER THAN ONE CANDIDATE] THE v3 BOARD'S NULL-GATE
  PASSES ARE AT EXACTLY THE CHANCE RATE AT EVERY CLUSTERING THRESHOLD: 27 TRIALS ARE 7-12
  INDEPENDENT BETS, 5 PASSES ARE 1, AND M3 SITS WHERE A 10% TEST'S SINGLE EXPECTED FALSE POSITIVE
  SITS.** Every trial already stores `null_pctile` — its validation Sharpe's rank among 200
  region/type-matched replicas of its own book — which under the global null of no selection skill
  anywhere is a p-value. The set had never been read:

      unclustered, 27 v3 trials
        mean percentile        0.507   (U(0,1): 0.500, se 0.056)   z +0.13, p 0.90
        variance               0.1383  (U(0,1): 0.0833)            over-dispersion 1.66x
        KS vs U(0,1)           D 0.261, p 0.041
        Fisher on MC p-values  chi2 74.5 / 54 df, p 0.034
        pass the 10% gate      5 observed vs 2.7 expected

  The 5 passers are **all the old-half lineage** (`#12`, `#14`, `#15`, `#16`, `#17`): pairwise
  **active**-return rho 0.883-0.980, **total**-return rho 0.985-0.998, and **1 effective trial** by
  `protocol.effective_n_trials`' own rule. Re-counted:

      clustering                              clusters  passes  expected  clustered mean pctile (z)
      total returns, single linkage rho .95        7        1      0.7        0.364 (-0.98)
      ACTIVE returns, single linkage rho .95      25        3      2.5        0.468 (-0.44)
      ACTIVE returns, single linkage rho .80      18        1      1.8        0.378 (-1.43)
      ACTIVE returns, single linkage rho .50       8        1      0.8        0.406 (-0.73)
      ACTIVE returns, COMPLETE linkage rho .50    12        1      1.2          --

  **Every row gives the chance count, and the clustered mean is below 0.5 in every row.** The only
  departure from uniformity is **over-dispersion**, which is what *designed* books produce whether
  or not they work — five of the lab's objects were pre-signed in a published direction that lost
  here, putting mass in both tails. **Scope, because it is easy to over-read: no recorded number,
  verdict, DSR, board position or gate changes.** M3's validation skill is still **+0.124, 90% CI
  [-0.11, +0.42], DSR 0.1635**, and it is still the board's lead. What is removed is the reading
  that "5 of 27 cleared a 10% gate" is aggregate evidence of anything. **Standing rule: read the
  set of `null_pctile` values, clustered on ACTIVE returns, after every session** — it is one block,
  it costs no trial, and it is the only instrument here that charges for the search rather than for
  the candidate. One post-hoc description, flagged as such because the split was chosen after seeing
  that all five passers share a family: price-trend's 9 trials mean 0.797 and the other 18 mean 0.362
  (z -2.02). It has at least one mechanical channel that is not absence of skill — **the null matches
  type and region but NOT liquidity tier**, so a book selecting illiquid names pays a higher per-name
  cost than its own replicas (`#3` at percentile 0.01 is the clearest case). That bias is signed, it
  sits in the binding gate, and it is unmeasured.

- **[Measured 2026-11-16, nightly — CORRECTS THIS FILE'S OWN PRE-TRIAL FIGURE FOR THE SEAT, IN THE
  DIRECTION OF A FIRMER CLOSURE] THE REQUIRED-SKILL BAR IS SELF-REFERENTIAL, SO `benchmark + 1.645*se`
  IS NOT THE SKILL A CANDIDATE MUST REACH — THE FIXED POINT IS 24% HIGHER AND THE SEAT NEEDS A PAIRED
  t OF 4.4.** `metrics.deflated_skill` scales its benchmark by `var(trial_skills)` and
  `run_experiment.py` passes **`skills + [this candidate's skill]`**, so a better candidate raises the
  dispersion term it is judged against. Solving `r = bench(skills + [r], N_eff) + 1.645*se` on the
  current board (27 v3 skills, sd 0.1233, `N_eff` 43, `bench` +0.2734):

      se       naive bar   FIXED POINT    gap    required paired t
      0.0745     +0.396      +0.470     +0.074        6.30
      0.1234     +0.476      +0.581     +0.105        4.71
      0.1410     +0.505      +0.623     +0.118        4.42    <- board median se
      0.1647     +0.544      +0.679     +0.135        4.13    <- #16's se
      0.1930     +0.591      +0.748     +0.157        3.88

  The 2026-10-30/31 entry's **+0.552 at #16's `se` is the naive figure; the requirement is +0.679**.
  At the board's median error bar the seat needs validation skill **+0.62** — a validation Sharpe near
  **+0.96** against a pool at **+0.34**, net of v3 costs — against a board best of **+0.124 at t 0.88**.
  **No recorded `dsr` is wrong**: the engine always evaluated the fixed point. What was wrong is the
  number a session would pre-register against, and note the shape — **a wider error bar needs a higher
  skill but a LOWER t**, so the bar cannot be reached by tightening tracking error either (`t` goes
  from 4.1 to 6.3 as `se` falls from 0.165 to 0.075).

- **[Measured 2026-11-16, nightly — FINISHES THE 2026-10-30/31 ENTRY] `N_eff` IS SATURATED AND
  NON-MONOTONE, SO "EVERY TRIAL PERMANENTLY RAISES THE DEFLATED BAR" IS NOW FALSE IN BOTH OF THE
  DEFLATOR'S CHANNELS.** Holding the board's dispersion fixed:

      N_eff      10      20      30      43      44      50      60      80     120     200
      bench  +0.1941 +0.2343 +0.2556 +0.2734 +0.2745 +0.2806 +0.2891 +0.3021 +0.3198 +0.3409

  The 44th effective trial costs **+0.0011** of required skill (required `t` 3.58 -> 3.59); reaching
  `N_eff` 200 costs +0.07. And the count is **path-dependent**, because `effective_n_trials` is
  single-linkage clustering at rho 0.95 and a trial landing *between* two clusters merges them:

      after record   119    126    127    131    133    134    135    136
      N_eff           45     45     44     45     46     45     43     43

  Seven of the last seventeen recorded trials added **+0**, three *lowered* `N_eff`, and
  `sl_trend_span_masked` alone took it 45 -> 43. Net over seventeen trials **-2**. The dispersion
  channel was already known to cut both ways (2026-10-30/31: a near-mean trial is free or better);
  the count channel now does too. **Two riders. (i) NOT a design target** — a candidate may not be
  aimed at bridging clusters, and none has been. **(ii) Stop quoting the deflator as the reason a
  session declines a trial.** The honest reason is the absence of a screened object; the deflator now
  prices a marginal scout trial at about a thousandth of a Sharpe.

- **[Measured 2026-11-16, nightly] WHICH GATE BINDS, CENSUSED: 22 OF 24 v3 GATE_FAILS ARE THE
  RANDOM-SELECTION NULL AND 12 ARE IT ALONE — AND ACROSS OBJECTS THE NULL GATE AND THE SKILL
  STATISTIC ARE NEARLY THE SAME TEST.**

      gate                    fails      combinations
      random-selection null     22        12  null alone      5  null + train
      train skill                9         3  drawdown + null + train
      drawdown                   5         2  drawdown + null
      causality                  1         1  train alone     1  causality
      turnover / min positions   0

      corr(validation skill, null percentile)   pearson +0.864   spearman +0.886   (n 27)
      corr(train skill, validation skill)       pearson -0.081   spearman +0.016   OLS slope -0.179
      corr(train skill, null percentile)        pearson -0.034   spearman -0.081

  Three readings. (i) The two construction gates sessions worry about (turnover 50x, positions >= 4)
  have **never fired** under v3, and drawdown fires only alongside the null. (ii) **+0.86 qualifies
  2026-10-14/15's "the two gates pull in opposite directions in `k`"** — that holds *within* a blend
  of one score, where `k` trades concentration against dilution; **across objects the null gate and
  the skill statistic are the same test**, so there is no object-level trade between them to exploit.
  (iii) The train/validation coefficient at **n = 27** supersedes the n=7 figure of -0.345 that the
  2026-10-16/17 entry already retired as a qualification rule: against validation *skill* the right
  number is **zero** (-0.08 pearson, +0.02 spearman), not negative. Four nights of "a clean train
  screen is not evidence" now have a board-wide coefficient.

- **[Measured 2026-11-16, nightly] THE BREADTH MANDATE COUNTS LABELS, NOT BETS: 7 OF 26 TRIALS ARE
  ONE BET WITH THE BOARD LEAD ACROSS THREE FAMILIES, AND THE LEADERBOARD'S `distinct_mechanisms` IS
  COMPUTED OVER LEADS ONLY.** Active-return rho to `pt_oldhalf_overlap6`: `pt_oldhalf_sync6` +0.980,
  `pt_decade_old_half_depth_neutral` +0.937, `pt_old_half_ex_anniversary` +0.902,
  `pt_old_half_ex_phase6_control` +0.883, `pt_decade_reversal_band_warm` +0.584,
  **`rv_clv_momneutral_overlap6` +0.554** (`range-variance`), **`pl_decade_invvol_floored` +0.533**
  (`portfolio-learning`). Across all 351 pairs, **61 exceed +0.5**; complete-linkage clustering
  (every pair inside a cluster must clear the threshold, so no chaining) puts the board at **12**
  independent bets at rho 0.5 and **7** at rho 0.2, against 27 trials and 8 family slugs. **So a
  session can satisfy `program.md`'s family allocation to the letter and still spend its night on one
  return stream** — the failure mode that section exists to prevent, measured over the whole board
  rather than over the leads for the first time. **Standing rule: check a planned candidate's active-
  return rho against the board lead and against its own family's lead before writing it, not after.**

- **[Method, 2026-11-16] FOUR OBJECTS DECLINED BEFORE A SCREEN BY THE ANTI-CANDIDATE LISTS, WHICH IS
  WHAT THEY ARE FOR — AND ONE STRUCTURAL HOLE IN THE NULL, RECORDED AND NOT USED.** Declined on the
  record alone, at zero cost: the **overnight/intraday partition** of the trailing return
  (2026-10-24/25); **information discreteness / frog-in-the-pan** (2026-11-01/02, where `ID` over a
  window is 42% the mean return over the same window); **Novy-Marx's intermediate-horizon echo**,
  declined by its own paired source — `notes/2026-08-17-momentum-horizon-echo.md` carries Goyal-Wahal
  finding no echo in 37 non-US countries and diagnosing the US result as reversal contaminating the
  recent leg, on a panel that is 48% non-US after 2009 and where plain 12-1 momentum is already a null
  under the joint control; and **upside/downside return capture**, which is `rho_vol`-loaded by
  construction and would be read against the de-risking-in-costume check that has converged three
  times on "Sharpe is flat in beta on this panel". The **ETF / country-index unit** stays closed on the
  2026-11-02/03 benchmark argument. One true structural note taken while reading
  `benchmarks.random_null_v3` and deliberately **not** built on: the null matches **type and, for
  stocks only, listing region**, so an **ETF book's replicas are drawn from all eligible ETFs and do
  not inherit its asset-class mix** — an ETF book's null percentile would not be a selection statistic
  at all. It is moot because the class is refused one gate earlier, and exploiting a gate's blind spot
  is not a result. **Anti-candidates travelling with this entry: the intermediate-horizon (12-7) return
  as a score on this panel; upside/downside capture or any up/down-participation ratio; and any
  candidate whose case is that the null cannot imitate it.**

- **[Measured 2026-11-17, nightly — ZERO trials spent; THE HEADLINE, AND IT IDENTIFIES A TERM THIS
  FILE HAS CARRIED AS *NOT IDENTIFIED* SINCE 2026-10-19/20] `null_p50 − pool` IS THE REPLICAS' OWN
  COST BILL — 74% OF ITS VARIANCE AT THE MECHANICALLY PREDICTED SLOPE — SO THE NULL GATE'S IMPLIED
  SKILL BAR FALLS MONOTONICALLY IN TURNOVER AND CROSSES ZERO AT 4.9x.** The 2026-10-19/20 entry
  refuted two explanations of this term, bounded its region content at ~5% of book mass and ruled
  it unidentified. The missing variable was never geography: each replica pays its own cost bill,
  and a bps of replica cost is a bps of replica return, i.e. `1/vol` of replica Sharpe. Measuring
  the replicas' realized cost and their own volatility together (`random_null_v3`'s draw loop
  reproduced byte-identically, 6 draws; its mean Sharpe tracks the recorded 200-draw `null_p50` to
  within 0.03–0.06 throughout, which is the harness check):

      regression of (null_p50 - pool) on -(replica cost)/vol, n=27, PREDICTED slope +1.0
        deflated by the CANDIDATE's vol    slope +1.185 +-0.154  int +0.019  R2 70.2%  t(=1) +1.20
        deflated by the REPLICA's own vol  slope +1.249 +-0.149  int +0.023  R2 73.9%  t(=1) +1.67

  Replica volatility is itself near constant — **0.159 ± 0.007** across 27 books whose own vol
  spans 0.115–0.240 — because a region/type-matched random draw of 100–200 names is always about
  as diversified. The residual is sd **0.025** against a raw sd of 0.048 and sits in the three
  *lowest*-turnover books (`#3` +0.082, `#11` −0.059, `#1` −0.046), which is where the record's
  ~5%-of-book-mass region bound can in fact live. **Because the term enters the gate's bar
  one-for-one:**

      turnover bucket      replica cost bill    implied skill bar (null_p90 - pool)
      1.27- 1.80x (n=7)        38 bps/yr                 +0.057
      1.81- 2.48x (n=7)        51 bps/yr                 +0.052
      2.71- 4.41x (n=7)        79 bps/yr                 +0.027
      4.43-10.59x (n=6)       159 bps/yr                 -0.022

      bar = -0.0542 * ln(turnover) + 0.0862     corr(ln turnover, bar) = -0.744     zero at 4.91x

  A 10x book may be **0.04 of skill worse than the pool** and still clear the gate that 22 of 24
  v3 GATE_FAILs failed; a 1.3x book must beat the pool by **0.06**. The gate itself is correct — it
  holds construction fixed and tests selection — but **relative to the lab's objective it is
  easier the more a candidate churns, and the lab's favoured low-turnover constructions sit at its
  strictest end.** **Two riders. (i) NOT a design route**: "exploiting a gate's blind spot is not a
  result" and "any candidate whose case is that the null cannot imitate it" is already an
  anti-candidate (2026-11-16); there is also no exploitable direction, since churn buys a lower
  null bar at ~19.5 bps per unit and costs more against pool and seat than it buys at the gate.
  **(ii) Its use is interpretive** — it is how to read 24 recorded GATE_FAILs — and structural, for
  the human owner, since the fix lives in `engine/` and `program.md`.

- **[Measured 2026-11-17, nightly] THE NULL GATE'S BAR IN THE UNITS CANDIDATES ARE WRITTEN IN IS
  +0.03 OF SKILL — TWENTY TIMES BELOW THE SEAT'S — SO "THE GATE THAT REFUSES EVERYTHING" IS A
  STATEMENT ABOUT THE OBJECTS, NOT THE GATE.** The gate asks `validation Sharpe > null_p90`; in
  skill over the equal-weight pool, which is the lab's objective, that is `null_p90 − pool`:

      implied skill bar, 27 v3 trials    mean +0.030   median +0.031   range [-0.094, +0.145]
      recorded validation skill          mean -0.056   median -0.033   range [-0.340, +0.124]
      DSR fixed point for the seat                                     +0.623  -> 20.1x the bar

  **22 of 24 GATE_FAILs failed a +0.03 skill bar while the board's median skill is −0.033** — the
  reading `corr(validation skill, null percentile) = +0.86` (2026-11-16) already implied, never put
  in skill units. **Three standing riders. (i)** The bar is candidate-specific and sometimes
  **negative** (−0.094 at `#2`, +0.145 at `#3`), so it cannot be pre-registered against; its
  variance is 114% the composition term's and 7% the dispersion term's, and the composition term is
  the cost bill of the entry above. **(ii) The gate and the pool comparison are different tests and
  neither nests the other**: seven trials beat the pool and failed the gate (`#18`–`#23`, `#27`,
  all low-turnover sleeve books) and `#14`/`#15` cleared the gate on *negative* bars — so "passed
  the null gate" is not "has skill", and this file should stop using them interchangeably.
  **(iii)** The bar is **flat in book size** (`corr(bar, ln positions) = +0.054` over 99–442
  positions), which **reproduces the v2 2026-10-07 finding under v3** and in skill units, by the
  same mechanism: the replica sd falls with size (`corr −0.73`) while the mean rises to match.

- **[Measured 2026-11-17, nightly — CLOSES THE 2026-11-16 HANDOVER'S IDEA (ii), AND DISCHARGES A
  RIDER OPEN SINCE 2026-10-07] EVERY COST CHANNEL THE NULL FAILS TO MATCH IS WORTH AT MOST 0.011
  SHARPE AND FLIPS NO VERDICT, BECAUSE A POINT-IN-TIME INDEX-MEMBER PANEL HAS NO ILLIQUID NAMES.**
  `random_null_v3` matches type and, for stocks, listing region — not the liquidity tier
  `costs.py` prices a fill with (15/20/30/40 bps per side by trailing 63d median USD ADV). Measured
  exactly, with the engine's own cost model wrapped so every fill is recorded and then re-priced at
  the mean tier of the (type, region)-matched eligible pool on the same row:

      tier channel only, 27 trials   mean +0.0007   median +0.0005   |max| 0.0028 sharpe   18/27 positive
      ALL channels (tier+tax+drift)  mean +0.0004   sd 0.0048        range [-0.0061, +0.0105]

  The maximum of the tier channel is **`#3 lv_illiq_peer_neutral_band`** — the case the record named
  as clearest — at +4.56 bps/side, +6.0 bps/yr, **+0.0028 Sharpe**, explaining **1.4%** of its own
  0.197 shortfall to its p90; board-wide the handicap covers a median **0.56%** and a maximum
  **4.86%** of each trial's gap. Running the gate's **own** null (same seed, 12 draws) with the cost
  model instrumented bounds every channel at once, including the **drift** the null cannot control,
  at a median **4.9%** of each trial's gap, and **crediting every candidate its measured gap flips
  none of the 27 verdicts.** **The structural reason outlives the bias:** the eligible pool's traded
  tier mix is **47% / 37% / 16% / ~0%** at 15/20/30/40 bps, mean **19.5 bps/side**, and the most
  illiquidity-tilted book this lab has built reaches only **23.6** (the 40-bps bucket is 0.4–1.6% of
  traded weight typically and 5.4% even in `#3`). **So on this panel the v3 liquidity tier is nearly
  a constant across designed books and per-name cost is not a design dimension at all** — the whole
  cost dispersion between candidates is turnover and region tax. That also discharges, under v3 and
  against the pool, the rider the 2026-10-07 v2 entry left open ("a bet that 15 bps a side is the
  right cost model on names selected *for* high price impact — the one obvious way it could be an
  artifact, and untested"). **Anti-candidate travelling with this entry: any book whose case is a
  liquidity or price-impact tilt priced against this null.**

- **[Method, 2026-11-17] A GATE SHOULD BE PRICED IN THE UNITS CANDIDATES ARE DESIGNED IN, AND THIS
  LAB HAD TWO GATES QUOTED IN DIFFERENT SPACES FOR A MONTH.** The 2026-11-09/10 entry already
  established that "a bar and a screen must be quoted in the same space"; tonight is the same error
  one level up, between two *gates*. The deflated bar has always been quoted in skill (+0.62) and
  the null gate in raw validation Sharpe ("0.392 ≤ p90 0.399"), so the record acquired the belief
  that the null gate was the hard one — it is twenty times the easier — and the belief that its
  failures were evidence of a demanding test rather than of negative-skill objects. **The general
  form: whenever a gate is expressed as a comparison to a benchmark the candidate does not control,
  subtract the lab's own benchmark from both sides before reading it.** Doing that is one line, it
  is free, and here it changed the interpretation of 24 of 27 recorded verdicts. The corollary used
  in F4: once a gate's bar is in skill units, its *components* are too, and a component that is
  mechanically a cost divided by a volatility can be regressed against its predicted slope of 1.0
  rather than argued about by sign — which is the discipline `research/SUMMARY.md` `#450` asks for
  ("report the spread, never a direction") arriving from the other side.

- **[Measured 2026-11-18, nightly — ZERO trials spent; THE HEADLINE, AND IT IS THE FIRST STATEMENT
  IN THIS FILE ABOUT WHETHER THE DESIGN COULD SEAT A STRATEGY AT ALL] THE SEAT'S BAR IS 4.34
  STANDARD ERRORS, SO IT IS A STATEMENT ABOUT WINDOW LENGTH AND NOTHING ELSE — AND BECAUSE THE
  DEFLATION BENCHMARK ALONE (+0.31 OF SKILL) IS 2.5x THE BEST SKILL EVER RECORDED HERE, THE SEAT IS
  UNREACHABLE AT EVERY DSR THRESHOLD, NOT MERELY AT 0.95.** Solving the engine's own self-referential
  fixed point (`r = E[max | var(skills+[r]), N_eff] + 1.645·se`, the 2026-11-16 correction) on the
  27-trial board at `N_eff` 43, and then reading its *power* — `P(measured skill ≥ bar | true skill s)`:

      se        bench      bar      bar/se = required paired t
      0.0745   +0.3470   +0.4695            6.30
      0.1391   +0.3896   +0.6184            4.45
      0.1467   +0.3951   +0.6364            4.34   <- board median se
      0.1930   +0.4306   +0.7481            3.88

      true skill   +0.000   +0.124   +0.200   +0.300   +0.400   +0.620   +1.000
      P(DSR>=.95)   0.001%   0.024%   0.147%   1.093%   5.357%  45.559%  99.341%
                             ^ #16, the board's best MEASURED skill

      DSR threshold   0.50     0.75     0.90     0.95     0.99
      required skill +0.3087  +0.4376  +0.5603  +0.6364  +0.7836
      of which bench +0.3087  +0.3387  +0.3723  +0.3951  +0.4424

  **A threshold of 0.50 — a coin flip — still demands +0.31**, against a board best of +0.124 and
  an equal-weight pool whose own Sharpe is +0.337. Priced against the undeflated alternative the
  deflation costs **2.64x in `t`** (4.34 against 1.645), i.e. **6.96x the window**, and takes power
  at a true skill of +0.30 from **65.6% to 1.1%**. **That reconciles two figures this file has
  carried side by side without noticing they disagree**: the detectability aside quoted on
  2026-11-07/08 and 2026-11-08/09 ("MDE of order 0.2–0.5 at 80% power") describes an *undeflated*
  test and is correct — this design can **detect** about **+0.24** of skill — while the seat needs
  **+0.64**. So the lab can measure a real effect of ordinary size and be structurally unable to act
  on it, and `#16`'s +0.124 at `t` 0.88 is below even the detection threshold, which is the same
  statement as its 90% CI `[-0.11, +0.42]`. **Three riders. (i) It removes the BENEFIT of a
  `challenge` trial, not its cost** — 2026-11-16 priced the marginal trial at a thousandth of a
  Sharpe and that stands; what is now arithmetic rather than inventory is that the gate cannot seat
  anything this panel has produced. **(ii) Both fixes are in frozen files** (`engine/protocol.py`,
  `program.md`) and were recorded for the human owner, not acted on. **(iii) It says nothing about
  whether an object here has skill** — only that this design cannot resolve one.

- **[Measured 2026-11-18, nightly — SECOND, INDEPENDENT ROUTE TO THE 2026-11-16 CHANCE-RATE FINDING,
  AND IT TESTS THE DEFLATOR'S OWN STATED NULL ON THE BOARD IT IS COMPUTED FROM] THE DISPERSION
  `metrics.deflated_skill` CHARGES FOR IS STATISTICALLY INDISTINGUISHABLE FROM PURE MEASUREMENT
  NOISE: THE BOARD'S SKILL SPREAD IS *BELOW* THE NOISE FLOOR AND IMPLIED var(TRUE SKILL) IS
  NEGATIVE.** The function's own docstring names the null that licenses its benchmark — *"under the
  null of no skill the spread of independent trials' skill estimates is exactly their sampling
  error"* — and every scored v3 trial stores both `skill` and its paired block-bootstrap `skill_se`,
  so the test is two lines and had never been run:

      n 27     sd(MEASURED skill) 0.1233   var 0.015195
               rms(skill_se)      0.1391   mean var 0.019346      median se 0.1467
               implied var(TRUE skill)    -0.004151  (NEGATIVE)
               ratio var(measured)/mean var(se)   0.785

      null of IDENTICAL true skill, 200k draws at each recorded se_i
        errors independent               E[ratio] 0.999  5-95% [0.558, 1.557]  P(>=0.785) 0.740
        errors at the board's active rho E[ratio] 0.918  5-95% [0.513, 1.433]  P(>=0.785) 0.647

  **The second row is the honest one and it was computed because the first row's assumption is
  false**: all 27 skills are differences against **one** pool over **one** window, so their errors
  are positively correlated and the null's expected cross-sectional variance is *lower* than the
  mean `se²`. The board's mean pairwise **active**-return rho is **+0.0888** (median +0.0293, range
  −0.743 to +0.980), and modelling the errors at it moves the null's mean 0.999 → 0.918 — i.e. **the
  correction makes the null easier to satisfy and so strengthens the reading.** Either way the
  observed ratio sits below the null's mean and the best estimate of the cross-trial dispersion of
  **true** skill is **zero**. Consequences: (i) this is 2026-11-16's result from the skills and their
  error bars rather than from the 27 `null_pctile` values, and it says the board is consistent with
  27 objects of **identical** true skill — the same thing `rank_trials.py` says as "27 of 27 trials
  are in tier 1"; (ii) therefore `bench = c(N_eff)·sd(skills)` with `c(43) = 2.2179` is driven by
  **window length**, not by how different the lab's strategies are, which is what makes the entry
  above a window statement; (iii) **scope, repeating the warning the 2026-11-16 entry needed**: no
  recorded number, verdict, DSR, board position or gate changes, and "cannot resolve the
  differences" is not "there are none". **Standing rule: this test is free after any session that
  records a trial — `sd(skill)` against `rms(skill_se)` — and it is the cheapest check on whether
  the board has started to contain anything.**

- **[Measured 2026-11-18, nightly] THE DEFLATOR'S TRIAL-COUNT CHANNEL IS WORTH ~14x IN POWER AND THE
  ENGINE USES THE MOST PUNITIVE OF THE THREE COUNTS THE BOARD ITSELF SUPPORTS.** `c(N_eff) =
  E[max]/sd` is flat in the count (2: 0.520; 7: 1.387; 12: 1.665; 20: 1.901; 43: 2.218; 100: 2.531),
  which is the 2026-11-16 saturation result in its cleanest form. But flat is not free, because the
  *level* decides the bar:

      N_eff   required skill   required t   power @ +0.30   power @ +0.20
         2        +0.3139         2.14         46.23%          21.88%
         7        +0.4560         3.11         14.37%           4.05%
        12        +0.5100         3.48          7.61%           1.73%
        43        +0.6364         4.34          1.09%           0.15%

      power @ true skill +0.30, window x N_eff
        6 yr (now)  14.37% / 7.61% / 1.09%      25 yr  83.68% / 73.02% / 40.21%
        12 yr       41.43% / 27.94% / 7.41%     50 yr  99.63% / 98.95% / 92.59%   (N_eff 7/12/43)

  `N_eff` 43 is `protocol.effective_n_trials`' **single**-linkage count at rho 0.95; 2026-11-16
  measured the same board at **12** (complete linkage, rho 0.5) and **7** (rho 0.2). So the
  clustering choice is worth about **fourteen times** the gate's power at +0.30 — more than any
  candidate this lab has ever built has been worth — and the engine's choice is the harshest of the
  three. **Even at `N_eff` 7, a +0.30 strategy has one chance in seven on this window**; 80% power
  needs ~25 yr at 7 or ~40 yr at 43. **Rider: NOT a design target and not a session's decision.**
  `effective_n_trials` is in `engine/`, frozen, and a candidate may not be aimed at the count
  (2026-11-16's rider (i) stands). Its use is interpretive and structural, for the human owner.

- **[Method, 2026-11-18 — THE RULE NINE ZERO-TRIAL SESSIONS SHOULD HAVE BEEN FOLLOWING] ASK WHETHER
  A DESIGN COULD DETECT WHAT IT IS LOOKING FOR *BEFORE* SPENDING ANOTHER NIGHT LOOKING — AND NOTE
  THAT THIS LAB CARRIED THE ANSWER AS AN UNEVALUATED ASIDE FOR SIX SESSIONS.** The detectability
  arithmetic entered the record on 2026-11-05 from `research/SUMMARY.md` `#393`–`#400` and was
  quoted twice in journal prose ("MDE of order 0.2–0.5 at 80% power") without once being run against
  the lab's own recorded board or its own gate's fixed point. Nine consecutive sessions then reported
  "the idea inventory is empty", which is an inventory fact; the measurable fact was that the design
  could not **certify** an object even if one were handed to it. **The general form, and it is a
  sibling of 2026-11-17's "price a gate in the units candidates are designed in": a gate has a bar
  AND a power curve, and a lab that has only ever computed the bar does not know its own miss
  rate.** Doing it here cost four free blocks and no trial, used only stored records, and changed the
  framing of every zero-trial night in the file. **Two corollaries worth carrying.** (a) When a bar
  is proportional to a standard error — check this first, it is one division — the bar is a statement
  about **sample size**, and arguing about the object is arguing about the wrong term. (b) A
  threshold is only the binding constraint if the bar's *other* terms sit below the target; here the
  benchmark alone exceeds any attainable skill, so "relax the threshold" was never a fix and the
  record should stop implying it is one.

- **[Measured 2026-11-19, nightly — ZERO trials spent; THE HEADLINE, AND IT IS THE FIRST NULL THIS
  LAB'S PRE-TRIAL SCREEN HAS EVER HAD] THE FREE REGION-MATCHED FORWARD-EXCESS SCREEN — THE
  INSTRUMENT THAT SELECTED OR DECLINED EVERY OBJECT IN THE RECORD — OVER-REJECTS BY 1.4x TO 2.7x
  IN THE CELLS THE LAB QUOTES, AND AT h252 ON A MONTHLY GRID A TRUE NULL CLEARS |t| > 1.96 **57%**
  OF THE TIME.** 60 AR(1) scores at M3's own measured monthly rank persistence (phi = 0.9803,
  `pt_oldhalf_overlap6.py` F6), masked to M3's own scorable set, through the identical screen
  (top-100, forward `h`-day return in excess of each name's region mean over the eligible set,
  `t` on the per-date series), train 1997-2017:

      horizon     grid    sd(t iid)   90% CI on sd   sd(t NW)   rej iid   rej NW
         21    monthly      0.87      [0.75, 1.02]     0.87        5%       5%
         63    monthly      1.44      [1.26, 1.71]     1.08       20%      12%
        252    monthly      2.65      [2.31, 3.13]     1.24       57%      17%
         63  quarterly      0.92      [0.80, 1.08]     0.92        7%       7%
        252  quarterly      1.60      [1.40, 1.89]     1.23       35%      17%

  **The two non-overlapping cells are correctly sized** (`sd(t)` 0.87/0.92, CIs covering 1.0,
  rejection 5%/7%) — that is the harness check, it passes, and it localises the fault to the
  overlap rather than to the screen. The cause is mechanical: with step < horizon consecutive
  observations share their forward window, and the lab's slices also share their *names* — the
  top-100 pick retains **90%** month-to-month, 80% at 3 months, 60% at 12. The per-date series'
  autocorrelation implies **~24 effectively independent observations against a nominal 155** at
  h252, and `sqrt(155/24) = 2.54` against the simulated `sd(t)` of **2.65**: two routes with no
  shared step agreeing to 4%. **Newey-West at lag `ceil(h/step)-1` is a mitigation, not a repair**
  (17% rejection at h252 on either grid; Bartlett at lag 11 on n=155 is itself biased).
  **Measured on three unrelated scores the inflation is a property of the cell, not the score**
  (h63 monthly 1.46/1.44/1.10; h252 monthly 2.19/2.33/1.53; h63 quarterly 0.99/0.99/0.99 — the
  inert cell reading exactly 1.00 on all three), and it is **larger for more persistent scores**
  because their slices overlap in names too. **Also: the record's own non-overlapping cross-check
  never covered h252** — a 252-day horizon on a *quarterly* grid is still four-fold overlapping
  (factor 1.32, lag 3), and the 2026-11-11/12 F6 table reads it as agreement. **Standing rule,
  and it replaces every bare `t` this file quotes from a forward-excess screen: quote a screen as
  a sigma-multiple against its own cell's simulated null, not as a `t`. The only cells needing no
  calibration are those with step >= horizon.** The correction is **one-sided with respect to the
  record**: every declined object was declined on a `t` that was already small, and dividing a
  small `t` by 1.4-2.7 leaves it smaller — so **this can only remove an admission, never resurrect
  a declination**, the ~14 anti-candidate objects stay declined, and no re-audit is owed.

- **[Measured 2026-11-19, nightly — THE ONE CONSEQUENCE FOR A RECORDED OBJECT, AND IT IS A
  RESCALING RATHER THAN A DEMOLITION] M3'S FOUR QUOTED SCREEN READINGS ARE NOT FOUR CORROBORATIONS
  BUT ONE OBJECT MEASURED FOUR OVERLAPPING WAYS, AND IN SIGMA UNITS THEY RUN +0.8 TO +2.2 RATHER
  THAN THE RECORD'S +2.1 TO +3.0 — WITH THE STRONGEST CELL BEING THE ONLY CORRECTLY-SIZED ONE.**
  The 2026-11-11/12 F6 readings divided by their own cell's null `sd(t)` from the entry above:

      cell                 record t (simple / log)   null sd(t)   sigma (simple / log)
      h63   monthly           +2.36 / +2.29             1.44         +1.64 / +1.59
      h252  monthly           +2.14 / +2.14             2.65         +0.81 / +0.81
      h63   quarterly         +2.03 / +1.96             0.92         +2.21 / +2.13   <- the clean cell
      h252  quarterly         +2.84 / +3.04             1.60         +1.78 / +1.90

      corr(per-date h63 excess, per-date h252 excess) = +0.574 (n=155)

  **Against M3:** the four cells are one reading (the two horizons' per-date series correlate
  +0.574, the slices are 90% the same names), the median sigma-multiple is ~1.7, and the table's
  *largest* number (h252 monthly, +299.9 bps at `t` +2.14) carries the *least* information of the
  four. **For M3:** its best cell at **+2.21 sigma** is the one cell that needed no correction, so
  the reading that survives is the one that was never inflated, and M3 is still the board's lead,
  still the only object clearing the null gate, and its recorded validation skill **+0.124, 90% CI
  [-0.11, +0.42], DSR 0.1635** is untouched — no recorded number, verdict, board position or gate
  changes. **One flagged assumption:** the null is calibrated on a plain top-100 slice while the
  record's statistic is peer/depth-quota selected; the quota changes which names are in the slice,
  not the grid/horizon overlap that sets the null's width, so the rescaling should hold, but that
  is an argument and a quota-matched null is the cheap follow-up.

- **[Measured 2026-11-19, nightly — DISCHARGES RESEARCH `#472`, THE ONE MEASUREMENT THE FOLDER
  SAYS IS "NOT THIS FOLDER'S TO RUN"] THIS PANEL'S CROSS-SECTIONAL DEPENDENCE IS ENORMOUS RAW AND
  EXACTLY ZERO AFTER THE LAB'S OWN BENCHMARK SUBTRACTION, SO NO DEPENDENCE CORRECTION IS OWED TO
  ANY ERROR BAR IN THIS REPO.** Pairwise-complete correlations of daily returns, eligible
  stock-days, 1997-2017, 434k-436k usable pairs at a median overlap of ~2,000 days, with Pesaran's
  CD and the design effect `1 + (N-1)·rho_bar` a cross-sectional mean of `N` names pays:

      residual definition                                mean rho   mean |rho|      CD     design effect @ N=900
      RAW daily returns                                   +0.2082     0.2114    +5823.4        188.1  (13.7x SE)
      POOL-demeaned (vs the equal-weight eligible pool)   -0.0083     0.1303     -176.6          <1
      REGION-demeaned (the region-matched convention)     -0.0008     0.0633      -12.2         0.33

  Raw, a name-averaging statistic treated as independent would be wrong by **13.7x** in SE — that
  is the market factor. Demeaned, the mean signed pairwise correlation is **-0.0008** and the
  design effect is **0.33**, i.e. a naive within-date i.i.d. SE is **conservative**. The reason is
  not luck and is worth carrying: **demeaning a cross-section forces its average residual to zero
  on every date, so it imposes `rho_bar ~= -1/(N-1)`** — the lab has always measured excesses over
  the benchmark it is graded against, and that act removes the strong-dependence term by
  construction. What survives is weak dependence signed both ways (mean |rho| 0.063, sd 0.095)
  that averages out. CD is still formally outside +-1.96 at -12.2, but CD is a *sum* over 434k
  pairs and detects `rho_bar` of order 1e-4; the decision-relevant quantity is the design effect.
  **So `#460`'s bracket collapses, `#473`'s "either correlation at zero suffices" is the operative
  branch, and the whole dependence-robust-inference vein (`#454`-`#478`) is closed with a
  measurement.** **And note which axis it closes:** the cross-sectional one, which is what the
  folder asked about — while the *temporal* axis, which the folder's own 2026-11-18 lesson said
  would be where the cost is, is where this lab's actual error was (entry above). **Anti-candidate
  travelling with this entry: any cluster-robust, spatial or CD-corrected standard error for a
  statistic already taken in excess of the pool or the region mean.**

- **[Measured 2026-11-19, nightly — ANSWERS THE 2026-11-18 HANDOVER'S IDEA (i), AND IT IS THE
  FIRST NUMBER ON AN INSTRUMENT THIS LAB HAS ASSERTED DOZENS OF TIMES] A PAIRED TRIAL BUYS A 3.8x
  FINER RULER INSIDE A MECHANISM CLUSTER, AND EVERY ONE OF THE LAB'S OWN TEN PAIRED COMPARISONS IS
  STILL UNRESOLVED AT |t| > 1.96.** Stored records and stored validation frames only, the
  five-trial old-half lineage (`#12`, `#14`, `#15`, `#16`, `#17`), all ten pairs, paired SEs from
  `metrics.sharpe_diff_se`:

      within the M3 lineage (n=5)   sd(skill) 0.0395   rms(skill_se) 0.1521   ratio 0.067
      whole v3 board (n=27)         sd(skill) 0.1233   rms(skill_se) 0.1391   ratio 0.785

      median within-cluster:  rho +0.990   |d skill| 0.043   unpaired se 0.216   PAIRED se 0.0562  -> 3.8x
      resolved |t| > 1.645:   1 of 10        |t| > 1.96:   0 of 10
      board-wide (351 pairs): median rho +0.910, paired se 0.170 vs unpaired 0.196 -> 1.1x; 11% / 4%

  **Both halves are the result.** The pairing is real and large — `sharpe_diff_se`'s `(1 - rho)`
  term at rho 0.99 shrinks the bar from 0.216 to 0.056 — and **the construction effects the lab
  aims it at are smaller than the ruler**: median |d skill| **0.043** against a paired SE of
  0.056, so `#16` over `#12`, the comparison the overlap operator exists to make, reads **+1.17**,
  and the largest of the ten is **-1.81**. Board-wide the pairing is worth only **1.1x** because
  distinct objects do not correlate, which is why the board is 27-of-27 tier 1 while the paired
  controls felt decisive. **Three standing consequences. (i)** Stop describing a paired validation
  comparison as having settled anything at this effect size; quote its paired `t`. **(ii)** A
  paired design needs a pre-registered effect **above ~0.06 of skill** to be worth the trial at
  this cluster's rho, and no construction change in the record has produced one. **(iii)** The
  `var(measured) vs mean var(se)` level test (2026-11-18) is **uninformative inside a cluster by
  construction** — ratio 0.067 there against 0.785 board-wide — so it is a board-wide instrument
  only.

- **[Method, 2026-11-19 — THE SIBLING OF 2026-11-17's "PRICE A GATE IN THE UNITS CANDIDATES ARE
  DESIGNED IN" AND 2026-11-18's "A GATE HAS A BAR AND A POWER CURVE"] A SCREEN HAS A NULL, AND A
  LAB THAT HAS ONLY EVER COMPUTED ITS SCREEN'S POINT ESTIMATE DOES NOT KNOW ITS OWN FALSE-POSITIVE
  RATE.** Two nights ago the lab priced its gate's bar in its own units; one night ago it computed
  that gate's power curve. Both were about the *back* end. The front end — the free screen that
  decides what gets built — had never had either, and it turned out to be mis-specified in a way
  that is visible in one simulation costing one block: 57% rejection at a nominal 5% in its
  most-quoted cell. **The general form: whenever a statistic is a mean over a grid whose step is
  shorter than its own horizon, its null is wider than its formula says, and the only honest
  width comes from simulating the null in that exact cell.** Three corollaries worth carrying.
  **(a)** The harness check comes free and must be read first: run the same simulation in a cell
  where the correction *must* be inert (step >= horizon) and confirm it is — here 0.99 on three
  scores, which is what licenses reading the other cells. **(b)** The non-overlapping grid is the
  honest instrument but it pays the phase lottery (2026-10-27/28, 2026-11-11/12) and throws away
  two thirds of the dates; the resolution is not to pick a phase but to keep every date and take
  the width from the null, which is the same "average over the region a knob can take" rule as
  2026-10-28/29 applied to a *screen* rather than to a book. **(c)** Check the direction of a
  newly-found bias against the record before re-auditing anything: a bias that inflates `t`
  cannot rescue an object declined for a small `t`, so a one-sided correction costs one paragraph
  and no re-measurement.

- **[Measured 2026-11-20, nightly — ZERO trials spent; THE HEADLINE, AND IT IS THE FIRST READING OF
  THE BOARD'S ONE LIVE OBJECT IN A CELL WITH ITS OWN MEASURED NULL] SIX OBJECTS THROUGH ONE
  HARNESS IN THE TWO CORRECTLY-SIZED CELLS: FIVE ARE NULLS UNDER THE MANDATORY JOINT CONTROL, AND
  M3 IS NOT — IN ONE CELL, BY A MARGIN INSIDE ITS NULL'S OWN ESTIMATION ERROR.** Region-matched
  forward excess (each name against its own `calendar_peers` group's eligible mean), top-100,
  train 1997-2017, sigma against a null measured at **each object's own** monthly rank
  persistence:

      object        phi      | ME/h21  raw sigma   ctrl sigma | QE/h63  raw sigma   ctrl sigma
      m3_oldhalf   0.9794    |          +1.39        +0.39    |          +1.68        +1.65
      mom12_1      0.8849    |          +0.75        +0.88    |          -0.06        +0.39
      vol126 (low) 0.9695    |          -0.75        -0.07    |          -2.05        +0.44
      amihud126    0.9966    |          +1.17        -0.23    |          +1.76        -0.69
      dvs252       0.8775    |          +0.32        -0.20    |          +0.35        -0.47
      vchurn252    0.9836    |          -2.34        -0.58    |          -3.10        -1.07

  **M3's QE/h63 control is free** (+1.68 → +1.65, a cost of 0.03 sigma) where `amihud126` loses
  **2.45** and `vol126` loses **2.49** in the same cell, and it is the only pre-signed reading to
  clear its cell's 12-draw noise ceiling (+1.65 against max |sigma| 1.20 at phi 0.984). **Two
  riders, both load-bearing and neither optional.** (i) That ceiling rests on the **lowest**
  `sd(t)` in the night's null table (0.70, 12 draws, `sd(sd) ~ 0.2`); at `sd(t) = 1.0` the same `t`
  reads **+1.16 sigma** and clears nothing — so this is corroboration inside the null's estimation
  error, not a result, and the fix is **more draws on that one cell**, not another object.
  (ii) **M3's screen evidence is horizon-dependent, which the record did not have**: at ME/h21 the
  joint control takes it **+1.39 → +0.39**, so **72% of the 21-day reading is the `logP`/`vol126`
  term**. Nothing recorded changes (the record always quoted M3 at 63 days and above); the new
  content is that the short end of it was never real. **Three closures re-read free from a
  direction the record did not have**: `amihud126` is a null under the control in both calibrated
  cells (**fifth** reproduction of the back-adjustment level contaminant); `vol126`-low is a null
  and its *raw* QE sign is **negative** at −2.05 sigma (**fifth** instrument converging on "Sharpe
  is flat in beta on this panel"); and plain 12−1 momentum is a null in both cells on both
  treatments, reproducing the 2026-11-13/14 closure in a cell that needs no Newey-West apology.

- **[Measured 2026-11-20, nightly] TWO NEW OBJECTS BUILT TO THE RECORD'S OWN THREE CONDITIONS FOR A
  SLOW PROPOSAL, SCREENED AGAINST A RULE FIXED IN WRITING FIRST, AND BOTH REFUSED — AND BOTH WERE
  AN OLD OBJECT IN COSTUME, CAUGHT PRE-TRIAL AT THE COST OF ONE BLOCK.** `dvs252` =
  `RS-/(RS- + RS+)` over 252 daily log returns (skew preference: negatively-skewed names are cheap,
  pre-signed **+**). `vchurn252` = mean `|d log V|` over 252 days (Miller disagreement: high
  activity instability → lower returns, pre-signed **−**). Both meet all three conditions — a
  cross-sectional **first**-moment claim, a **ratio** so the as-of-fetch back-adjustment factor
  cancels by construction, and **slow** (phi 0.878 / 0.984). Within-region name-weighted Spearman:

      score              logP    vol126   amihud126   mom12_1   m3_oldhalf
      dvs252            -0.087   +0.100     +0.033     -0.645     -0.041
      vchurn252         -0.105   +0.076     +0.548     -0.021     -0.002

  **`dvs252` is 12−1 momentum at rho −0.645** — mechanical once seen, since a name that rose over
  the year had its variance delivered by up-days — and **`vchurn252` is `amihud126` at rho +0.548**.
  Neither loading was anticipated when the objects were chosen. **Each then fails for a different
  reason, and the two failure shapes are the transferable content.** `dvs252`'s only positive cell
  (+1.07 sigma) **exists only once a momentum control is added**: raw it is +0.32/+0.35 and under
  the mandatory pair alone it is *negative* in both cells — the "control creates a reading" shape
  of 2026-11-12/13's `rank_stability`, and a positive living in exactly one treatment of one cell
  is noise. Its QE negation invariant also fails (signed +0.32 against placebo +0.18, both positive
  and the same size). `vchurn252`'s **pre-signed direction is refuted with the wrong sign at the
  only two readings of the night that exceed their cell's noise ceiling** (−2.34 / −3.10 sigma: the
  low-churn slice loses 15 bps/21d and 43 bps/63d to its own region), the high-churn side is not a
  finding either (+0.68/+0.30) so there is no sign to flip even were flipping permitted, and under
  `logP`+`vol126` **alone** the reading collapses to −0.58/−1.07. **Anti-candidates travelling with
  this entry: the sign-partitioned share of realized variance at any window or sign, and any second
  moment of the volume series (churn, dispersion, coefficient of variation) at any window or sign.**
  That takes the record's by-name declined list from fourteen objects to **sixteen**.

- **[Measured 2026-11-20, nightly — CORROBORATES 2026-11-19 ON THE TEST ITS OWN TABLE DID NOT GIVE
  IT] NAME OVERLAP ALONE DOES NOT INFLATE THE FORWARD-EXCESS `t`: AT phi 0.984 A step >= horizon
  CELL IS STILL CORRECTLY SIZED, SO LAST NIGHT'S LOCALISATION OF THE FAULT TO THE FORWARD-WINDOW
  OVERLAP SURVIVES.** Information-free scores through the identical screen — iid reseeded per date,
  and AR(1) rank scores at the night's two objects' own measured persistences — masked to the same
  scorable set, 12 draws per row:

      cell      phi      mean sigma   sd(t)   max |sigma|   turn
      ME/h21   0.000       +0.22      1.09       2.19       8.56
      ME/h21   0.878       +0.31      1.26       2.85       3.06
      ME/h21   0.984       +0.26      1.04       2.25       1.18
      QE/h63   0.000       +0.04      1.30       3.00       2.87
      QE/h63   0.878       +0.12      1.24       2.33       1.06
      QE/h63   0.984       -0.25      0.70       1.20       0.45

  All six `sd(t)` sit in **[0.70, 1.30]** and at 12 draws (`sd(sd) ~ sd/sqrt(22) ~ 0.2`) every
  interval covers 1.0 — none of the 1.4x-2.7x inflation last night measured in the overlapping
  cells. **The new cell is phi 0.984**, where a top-100 slice retains nearly all its names month to
  month and last night's "the lab's slices also share their *names*" clause predicted inflation:
  there is none. So the mechanism is the **shared forward window**, not the shared slice, and
  2026-11-19's attribution stands on a test it had not been given. **Rider against over-reading
  this**: these point estimates run above last night's 0.87/0.92 by about one `sd(sd)` on a
  different implementation of the screen, which is **not** a correction to that entry and is not
  quoted as one. **Second rider, and it is the practical one: 12 draws is not enough to use a cell's
  `sd(t)` as a divisor for a near-threshold reading** — it is what makes tonight's M3 margin
  unresolvable, and the cheap fix is ~100 draws on the one cell that matters rather than 12 on six.

- **[Method, 2026-11-20 — FOURTH INSTANCE OF ONE RULE IN THIS FILE, AND THIS TIME THE ERROR WAS
  MINE AND WAS CAUGHT INSIDE THE SESSION] CALIBRATE THE HARNESS BEFORE SETTING THE BAR, NOT AFTER:
  A PRE-REGISTERED THRESHOLD OF +1.50 SIGMA SAT *INSIDE* THE SAME CELLS' MEASURED NOISE CEILING OF
  |SIGMA| 1.20-3.00.** The session's F3 decision rule was fixed in writing before F3 ran, which is
  right, but the cells' null was measured in F4 *after* it — so a pass at the pre-registered bar
  would have bought a trial on nothing. No conclusion turned on it (both objects missed the bar in
  at least one cell regardless), and it is recorded because a suppressed error is worse than a
  disclosed one. **The general form, and it is why this keeps recurring**: pre-registration fixes
  the *decision*, calibration fixes the *units*, and doing the first without the second
  pre-registers a number whose meaning is unknown. Siblings in this file: 2026-11-17's "price a gate
  in the units candidates are designed in", 2026-11-19's "the first thing an uncalibrated instrument
  needs calibrating against is its own harness", and 2026-11-09/10's "a bar and a screen must be
  quoted in the same space".

- **[Measured 2026-11-20, nightly] PRICE-HISTORY DEPTH IS A NECESSARY CONDITION THAT CARRIES NO
  SIGNAL — THIRD OBJECT IN FOUR SESSIONS TO CLEAR THE OWN-HISTORY-DEPTH PRE-SCREEN OUTRIGHT AND
  FAIL ON SIGNAL.** Scorable eligible stocks, train:

      year   eligible   dvs252   vchurn252   mom12-1   m3_oldhalf
      1997        159      158         158       158            0
      2001        249      245         245       245           34
      2005        307      306         305       305          255
      2009        740      740         740       740          471
      2017        904      902         902       902          849

  Both of tonight's objects are scorable on **99.8% of eligible names from the train start**,
  against `m3_oldhalf`'s **zero before 1999 and 255 of 307 in 2005** — so the record's "largest
  single confound on this panel is price-history depth" (2026-10-26/27) does not apply to either,
  and it did not help. With `signed-volume imbalance` (2026-11-13/14) that is three such objects.
  **Stop quoting depth as a reason an object is promising**; it is a reason an object is
  *interpretable*, and the two are not the same claim.

- **[Measured 2026-11-21, nightly — ZERO trials spent; THE HEADLINE, AND IT IS A STATEMENT ABOUT
  THE LAB RATHER THAN ABOUT ANY OBJECT] EVERY OBJECT ON THE v3 BOARD IS A NULL ON ITS *LONG* LEG
  UNDER THE MANDATORY JOINT CONTROL, AND THE STRUCTURAL REASON IS THAT THE LONG LEG CARRIES ONLY
  ABOUT A THIRD OF ANY OBJECT'S CROSS-SECTIONAL SPREAD ON THIS PANEL.** Five objects through one
  harness (region-quota top-100 book, region-matched forward excess, train, truncated at
  2017-12-31) against a **quota-matched null at 100 draws**, `sigma` against that null:

      object                  treat | ME/h21 bps      t  sigma | QE/h63 bps      t  sigma
      m3_oldhalf  (+=high)    ctrl +1|      +10.5  +1.30  +1.01 |      +23.0  +0.85  +0.75
      m3_oldhalf              ctrl -1|      -24.0  -2.63  -2.84 |      -37.1  -1.21  -1.21
      mom12_1     (+=high)    ctrl +1|       +6.8  +0.66  +0.38 |       -4.1  -0.12  -0.17
      vol126      (+=LOW )    ctrl +1|       -4.2  -0.37  -0.62 |       +6.5  +0.15  +0.09
      amihud126   (+=high)    raw  +1|      +19.3  +2.08  +1.78 |      +54.3  +1.61  +1.49
      amihud126   (+=high)    ctrl +1|       -1.3  -0.21  -0.47 |       -6.4  -0.30  -0.34
      logP        (+=high)    raw  +1|      -46.5  -6.62  -6.76 |     -140.9  -5.97  -5.75
      logP        (+=high)    ctrl +1|      -16.1  -1.35  -1.59 |      -11.2  -0.35  -0.39

      fraction of the spread sitting on the LONG leg, quoting only |spread| > 25 bps
        m3 ctrl ME +0.30 (+34.5)   m3 ctrl QE +0.38 (+60.2)   mom12_1 ctrl ME +0.26 (+26.4)
        amihud raw ME +0.52 (+37.2)  amihud raw QE +0.46 (+117.0)
        logP raw ME +0.47 (-98.6)   logP raw QE +0.45 (-314.7)  logP ctrl ME +0.44 (-36.4)

  The largest |sigma| on any **reachable** row (`+1`, controlled) is **1.59** and it is `logP`,
  negative; the best positive is M3's **+1.01**, against a null whose signed `p95 t` is +1.48 to
  +1.84. **The long-leg share clusters at 0.26-0.52, and at 0.26-0.38 for the two signal objects
  under the joint control.** Three consequences. **(i)** It is the lab's own measurement of the
  quantity `research/SUMMARY.md` `#495` demands be reported, from this panel rather than from a US
  industry cross-section, and it lands near the folder's "about 40% of the benchmark-adjusted
  spread is on the long leg". **(ii) It is a property of the panel, not of an object, so it is a
  standing discount: an external long-short result needs roughly 3x the spread before it is worth
  a trial here**, and that is the cheapest available use of the folder's Tier-A sources. **(iii)
  It reaches the seat's arithmetic from the other side** — the 2026-11-18 entry says the seat needs
  +0.64 of skill; tonight says the long leg alone has to supply it. **Riders: train only, one
  selection rule, and `#500` (Tier A) says a grouped statistic is specific to its reference set**
  — this is the panel's number in this cell, not a universal constant. **Nothing recorded moves.**

- **[Measured 2026-11-21, nightly — DISCHARGES THE #1 CARRIED FREE ITEM OF TWO HANDOVERS AND
  CORRECTS THE 2026-11-20 HEADLINE] WITH THE NULL QUOTA-MATCHED AND AT 100 DRAWS, `sd(t)` IN THE
  (QE/h63, HIGH-phi) CELL IS 0.940 RATHER THAN THE 0.70 THAT 12 DRAWS GAVE — SO M3'S "+1.65 SIGMA"
  WAS A CORRECTLY-SIZED READING AGAINST AN UNDER-SAMPLED CEILING, AND M3'S LONG LEG IS A NULL IN
  BOTH CORRECTLY-SIZED CELLS.**

      quota-matched null, 100 draws, region-quota top-100, m3-scorable mask (375 names/row)
      cell        phi      mean t   sd(t)   p95 t   max t   p95|t|
      ME/h21     0.791     +0.268   1.019   +1.792  +2.526   1.901
      ME/h21     0.980     +0.107   0.988   +1.843  +2.516   1.921
      QE/h63     0.791     +0.055   1.048   +1.643  +2.457   1.895
      QE/h63     0.980     +0.102   0.940   +1.479  +2.232   1.706

      M3 in the same harness, sigma against the phi-0.791 row
        raw  +1   ME/h21 +0.45    QE/h63 +0.16
        ctrl +1   ME/h21 +1.01    QE/h63 +0.75

  At 100 draws `sd(sd) = sd/14.1`, so the term is pinned to +/-0.07. **The 2026-11-20 entry's own
  rider (i) — "at `sd(t) = 1.0` the same `t` reads +1.16 sigma and clears nothing" — was the
  correct reading and is now measured rather than conjectured.** What is strictly refuted is the
  *inference* that +1.65 cleared a ceiling of 1.20; **`#500` forbids calling it a refutation of
  the object**, because the selection rule differs (region-quota top-100 on the m3-scorable mask
  against a plain top-100) and a grouped statistic read on a new reference set is a new object.
  **Nothing recorded moves**: M3's skill (+0.124), its 90% CI ([-0.11, +0.42]), its DSR (0.1635)
  and its board position are untouched — and that interval always said this. **Standing rule
  this closes: when a free screen's margin is inside its null's own estimation error, more draws
  on the one cell beat another object. It cost one block and settled a claim two sessions carried.**

- **[Measured 2026-11-21, nightly — ANSWERS RESEARCH `#494` AND CORRECTS ITS SPECIFICATION IN BOTH
  HALVES] ON A PANEL WITH NO INDUSTRY LABELS THE ONLY GROUP IS THE REGION, SO AN EQUAL-WEIGHTED
  PEER AVERAGE IS NEARLY ONE NUMBER PER REGION AND **THE WEIGHTING MATRIX IS THE WHOLE TRADEABLE
  CONTENT OF A PEER AGGREGATE** — THE FOLDER'S "THE NETWORK IS DECORATIVE" PREDICTION INVERTED.**

      score rank correlation, influence-weighted vs equal-weighted, 252 train month-ends
        POOLED across regions      mean +0.2639   (pre-2009 -0.0834, 2009+ **+0.7271**)
        WITHIN region (demeaned)   mean -0.0437   (pre-2009 -0.0834, 2009+ +0.0092)

      score dispersion        within-region sd   total sd   within/total
        influence-weighted         0.02657        0.04120      0.645
        equal-weighted             0.00531        0.02363      0.225

  **`#494`'s first statistic is not computable as written**: it asks for the rank correlation of
  the directed row weights against *equal* weights, and equal weights are **constant**, so there
  is no ordering to correlate (0 usable rows of ~5,800). **Its second, read pooled as the text
  implies, says "decorative" at +0.73** — carried almost entirely by the region mean, the one
  component the region-matched null gate neutralises (2026-10-11). Read **within region**, the two
  constructions are **uncorrelated**. Confirmed on returns: the equal-weighted peer score screens
  as a clean null in every treatment (|t| <= 1.02). **The general form, and it is the sibling of
  2026-11-17's "subtract the lab's own benchmark from both sides": read a screen on a GROUPED
  statistic inside the group the gate neutralises, or it measures the one component the lab cannot
  trade.** Free, one line of demeaning, and here it flipped the answer to a Tier-A-sourced screen.

- **[Measured 2026-11-21, nightly] THE FOLDER'S `#493` BOOK IS AN ANTI-CANDIDATE, REFUSED ON THREE
  OF FOUR PRE-WRITTEN CLAUSES — AND IT IS THE FIRST OBJECT IN A LONG RUN TO CLEAR THE NOVELTY
  BLOCK OUTRIGHT, WHICH LOCATES THE BOUNDARY OF THE EXHAUSTION CLAIM RATHER THAN REFUTING IT.**
  Construction (fixed in writing first): per-region VAR(1) on daily log Parkinson range vol,
  `w = 500`, annual refit, generalized FEVD at `H = 21`, composite centrality = PC1 of
  (to-degree, closeness, eigenvector), top-decile-centrality peers' influence zeroed, score =
  influence-weighted average of peers' 126-day return, top 30% within region.

      treatment                  sgn | ME/h21   t   sigma | QE/h63   t   sigma
      influence raw               +1 |        +0.57  +0.49 |        +0.98  +0.97
      influence ctrl logP,vol     +1 |        +1.35  +1.28 |        +0.78  +0.77
      influence ctrl +equal-peer  +1 |        +1.89  +1.82 |        +1.34  +1.35
      influence ctrl logP,vol     -1 |        +0.19  +0.10 |        +0.74  +0.73
      influence ctrl +equal-peer  -1 |        +0.56  +0.47 |        +1.05  +1.05

  Bar (pre-written after the null was calibrated): `t >= +2.5` in **both** cells controlled; raw
  `t >= +1.0` in both; placebo not above +1.0; survives the equal-peer control. **Clause 1 fails**
  (+1.35/+0.78 against +2.5). **Clause 2 fails**, and the ME/h21 reading is **created by its
  controls** (+0.49 -> +1.28 -> +1.82 sigma as they are added) — the `dvs252` shape of
  2026-11-12/13. **Clause 3 fails in QE/h63**: signed +0.73 against placebo +0.73 controlled, and
  +1.35 against +1.05 under the triple control — **both signs positive at the same magnitude, the
  dispersion-artifact signature**, which also makes clause 4 worthless. The best reading sits at
  the **95th percentile of the measured null**. **Novelty, and it is the interesting part:** max
  |rho| to anything on the board is **+0.071** (`mom12_1`), an order of magnitude below the
  loadings that closed `dvs252` (-0.645) and `vchurn252` (+0.548). **The 2026-11-20
  "sixteen-object list is the panel's OHLCV characteristic space" entry is therefore not refuted —
  its scope is the CHARACTERISTIC space, and an aggregate over *other* names sits outside it.
  Carry that as the claim's boundary.** Persistence recorded free: **phi 0.738**, decomposing into
  **0.783 within an estimated network** and **0.216 across the annual refit**.
  **Anti-candidates travelling with this entry:** `#493` as specified; any peer aggregate weighted
  by a **volatility**-VAR decomposition; and any reading of a grouped score taken pooled across
  the groups the null gate matches on.

- **[Method, 2026-11-21 — THE FIRST NIGHT IN THIS FILE WHERE THE ORDERING RULE WAS FOLLOWED RATHER
  THAN REPAIRED, AND IT WAS TESTED] CALIBRATE, THEN WRITE THE BAR, THEN READ — AND THE TEST OF
  WHETHER A LAB ACTUALLY HAS THIS DISCIPLINE IS WHAT IT DOES WHEN A LATER TREATMENT COMES IN
  HIGH.** 2026-11-20 recorded the **fourth** instance of setting a bar before measuring the cell.
  Tonight: the null was calibrated first (50 draws, all six `sd(t)` in **[0.960, 1.035]** at three
  persistences including 0.90 — a **third independent corroboration** that a step >= horizon cell
  is correctly sized), the four-clause bar was written into `PREREG.md`, and only then was the
  screen read. When the triple-control cell then came in at **+1.82 sigma** — the highest reading
  of the night and the kind of number a session wants — **no clause was flipped and no trial was
  bought**, because clause 2 had already been written to catch exactly a control-created reading.
  **Two corollaries worth carrying. (a)** A bar is only a bar if it is written where it can refuse
  the result you are hoping for; a bar set after the reading is a description. **(b)** Write the
  refusal *conditions* as well as the pass condition — tonight three of the four clauses that
  fired were refusal clauses (control-created reading, placebo parity, inside-the-envelope), and
  none of them is expressible as "the number must be big enough".

- **[Measured 2026-11-22, nightly — FOUR trials spent after twelve consecutive zero-trial nights;
  THE HEADLINE, AND IT IS THE FIRST TIME THE GATE THAT REFUSES EVERYTHING HAS BEEN CLEARED] THE
  HIGH-VOLUME RETURN PREMIUM BEATS ITS OWN REGION- AND TYPE-MATCHED NULL AT p = 0.010 WITH THE
  LARGEST POSITIVE SELECTION TERM EVER RECORDED HERE — AND 86% OF ITS EDGE IS ITS OWN COST BILL.**
  `lv_volume_shock_gkm_band` (trial #32): score = mean log share volume over the last 5 printing
  days minus the median over the preceding 45, split-guarded, K = 100, (calendar peer x instrument
  type) quota, monthly, 200-name band.

      book                        pool  null med  cand   geography  selection  pctile  MC p
      lv_volume_shock_gkm_band   +0.34    +0.23  +0.37     -0.11      +0.14      99%   0.010
      previous board best (#2)   +0.34    +0.17  +0.22     -0.17      +0.049     80%   0.209

  Validation skill **+0.031** (90% CI [-0.14, +0.159], the tightest on the board), **-0.149 at 2x
  liquidity costs**: the bill is ~**0.18** of Sharpe and the GROSS skill ~**+0.21**. It is a
  GATE_FAIL — it failed the **train**-skill gate at -0.124 — and that combination is new: the
  random-selection null refused 22 of the previous 24, and this is the object that passed it.
  **Three consequences that are not about this book.** (i) **The record's cost-per-turn constant is
  a LOW-CHURN constant.** The ~11 bps/yr per 1x of one-way churn was measured at 1.3x; at 16.6x the
  charged bill is ~320 bps/yr, i.e. **~19 bps per 1x**, because the liquidity tier and the
  UK/HK/FR/IT/ES taxes bite harder on exactly the names a volume shock selects. Do not extrapolate
  it. (ii) **`null_median - pool` has at least two sources and the candidate's turnover tells you
  which.** The 2026-10-15/16 entry traced that term to a candidate's un-invested warm-up; this book
  is never in cash and its term is still -0.11, because the replicas inherit the candidate's
  SCHEDULE and so pay its 16.6x bill while earning nothing for it. Read the term as warm-up for a
  slow book and as **the cost of your own schedule** for a fast one. (iii) **There is no cheaper
  construction for this object, and that is arithmetic rather than untested.** Churn is the fraction
  of the book replaced per period times the frequency; the premium's documented horizon is 1-4
  weeks, so holding longer to trade less dilutes the signal proportionally and the net/gross ratio
  does not improve. A blend does not fix it either (2026-10-14/15: cost and active return both
  scale in `k`; 2026-10-15/16: combining legs ADDS 36% to churn). **Rider from `research/#506`: the
  source localises the premium toward smaller names and this panel is nine countries' large caps,
  so +0.21 gross is an upper bound on what a book here could ever have collected.**

- **[Measured 2026-11-22, nightly — THE INSTRUMENT FOUR OF THIS LAB'S TURNOVER PRE-REGISTRATIONS
  HAVE NEEDED] CHURN IS PREDICTABLE BEFORE A TRIAL FROM THE SCORE'S MONTH-TO-MONTH RANK
  PERSISTENCE, AND A RETENTION BAND IS INERT UNLESS THAT PERSISTENCE IS ABOVE ~0.97.** 251 train
  month-ends, K = 100, B = 200; `exit top-200` is the share of last month's top-100 that has fallen
  outside the top 200, i.e. what the band cannot hold:

      score                        phi    exit200  exit100   charged churn tr / val
      oldhalf (board lead, M3)   +0.980     0.5%     9.7%        1.0x / 1.3x
      -vol126                    +0.970     0.4%     9.9%        0.9x / 1.8x
      vv demeaned                +0.920     3.0%    18.9%        2.6x / 4.5x
      vol_shock_5_45             -0.022    27.4%    52.2%        9.0x / 16.6x

  **`train one-way churn ~ 1.0 + 0.29 x (exit200 in %)` fits all four to within 0.8x, and
  validation churn ran 1.30-2.00x the train figure on every one** — which widens the "29-49% above
  train" band the previous four trials of one mechanism had set. **Pre-register turnover from this,
  not from intuition**: tonight registered 0.6-1.8x against a charged 2.6x/4.5x and 2.0-6.0x
  against 9.0x/16.6x, while the two slow books' ranges held. **The general form, and it is why a
  band is not a cost fix: a band controls churn only against a score whose ORDERING is persistent,
  and persistence of the STATISTIC is not persistence of its RANK.** `vv` is a 252-day standard
  deviation — as slow a statistic as this panel has — and demeaning it within moving volatility
  terciles took its rank persistence to 0.92 and tripled its churn. Caveats: four points, one
  panel, one (K, B) cell.

- **[Measured 2026-11-22, nightly — A CONSTRUCTION RULE THAT APPLIES TO EVERY FAMILY, AND THE
  GENERAL VERSION OF IT IS REFUTED IN THE SAME BLOCK] QUOTA EVERY CHARACTERISTIC SORT ON INSTRUMENT
  TYPE, NOT ONLY ON THE REGION PROXY — BUT THE CONFOUND IS SPECIFIC TO VOLATILITY-LEVEL SORTS AND IS
  NOT A PROPERTY OF RISK-FLAVOURED SCORES IN GENERAL.** The panel carries 42 ETFs against ~1,400
  stocks (**5.5%** of a median train month-end). `random_null_v3` matches type and, for stocks only,
  listing region — so it matches **nothing inside the ETF type**, and a book overweight in ETFs has
  a fifth of its replicas drawn as *random* (mostly equity) ETFs while it bought the quietest funds
  on the panel. The one-operator pair:

      book                            quota cells   cand   null med  geography  selection  pctile  ETF share
      pt_lowvol126_quota_band         peer         +0.196   +0.346     +0.006     -0.150      0%      20.8%
      pt_lowvol126_typequota_band     peer x type  +0.237   +0.331     -0.009     -0.094      6%     ~5.0%

  Matching the asset class moved the selection term **+0.056** and took geography to -0.009 — the
  cleanest benchmark alignment recorded under v3 — and it is inside the error bars, so one paired
  instance puts the channel at about a third of that book's deficit rather than measuring it at
  0.056. **What survives: an asset-class- and region-matched low-volatility book STILL loses,
  selection -0.094 at the 6th percentile, so none of the six measurements behind "Sharpe is flat in
  beta on this panel" is withdrawn — the rider is on their MAGNITUDE, because each was taken on a
  book whose ETF share nobody had measured.** The free ETF census (holdings only, train) then
  **refuted the general form of the claim within the session**, which is why it is stated narrowly:

      book                            ETF share  97-08  09-17   v3 val skill
      pt_lowvol_gk_quarterly (#1)       24.7%    19.2%  32.0%      -0.03
      lv_illiq_peer_neutral_band (#3)   10.4%    15.3%   5.6%      -0.05
      rv_coskew_low_overlap6 (#25)       6.8%     9.0%   3.7%      -0.19
      pt_oldhalf_overlap6 (#16, lead)    6.7%     5.8%   7.6%      +0.12
      sl_micro_span_masked (#28)         6.7%     8.7%   4.0%      +0.055
      rv_dcorr_low_overlap6 (#24)        5.2%     4.5%   6.0%      -0.30
      rv_arbrisk_peer_neutral (#4)       1.6%     2.3%   0.8%      -0.23

  **The three worst range-variance books are panel-matched or UNDERweight**, so the hypothesis that
  the bottom of the v3 board is an ETF artefact is dead. The mechanism is narrower and makes sense
  of it: a fund's volatility and range are compressed, so a volatility-LEVEL sort buys funds, while
  a fund's comovement is HIGH and its idiosyncratic share LOW, so arbitrage-risk, low-correlation
  and co-skewness sorts push funds out. **Exactly two recorded objects carry the confound and both
  are low-volatility books** (`#1` at 24.7% and tonight's `#30` at 20.8%). Type is static,
  survivorship-free and the protocol's own matching axis, so reading it is not hindsight.

- **[Method, 2026-11-22 — WHY TWELVE CONSECUTIVE NIGHTS RECORDED NOTHING, AND IT IS THIS FILE'S OWN
  RULE BEING BROKEN IN THE ONE DIRECTION NOBODY CHECKED] "A TRAIN SCREEN MAY REFUTE BUT MAY NOT
  QUALIFY" ALSO FORBIDS DECLINING AN OBJECT BECAUSE A TRAIN SIGMA FELL SHORT OF A BAR.** The
  2026-10-16/17 rule was written against reading a strong train sheet as evidence of skill, and
  every session since has honoured it in that direction. But the sessions of 2026-11-09 through
  2026-11-21 each declined their one object on a *threshold* read off the same instrument — the
  pre-signed sigma against a bar of +2.5, and so on — which is the same forbidden inference with
  the sign flipped. The rule's own justification is explicit that refutations hold only because
  "no validation luck overturns ARITHMETIC"; a sigma short of a bar is not arithmetic. Two
  measurements in this file say the instrument cannot carry either inference: **corr(train skill,
  validation skill) = -0.08 pearson / +0.02 spearman over 27 trials** (2026-11-16), and the free
  region-matched forward-excess screen **rejects a true null 57% of the time in its most-quoted
  cell** (2026-11-19). Tonight pre-registered a decision rule containing **no threshold on a train
  signal statistic** — declining only on arithmetic grounds (not computable or contaminated;
  relabelling at score-level |rho| >= 0.90; cost >= prize by construction; wrong panel; direction
  not pre-signable) — and it declined three objects on those grounds, including one of the night's
  own pre-registered candidates and one of its own fixes, while passing four to the engine.
  **The result that settles it: the object the night's best train sheet would have rejected (train
  skill -0.124) is the one that cleared the null gate at p = 0.010, and the object with the best
  train sheet (+0.09) finished at the 6th percentile.** Marginal deflator cost of a scout trial
  remains ~0.001 of Sharpe (2026-11-16), so the trials were close to free; what twelve nights of
  unlimited free train-side screening cost instead was an uncounted search that enters no
  multiple-testing ledger anywhere. **Corollary: a lab whose only instrument is one it has measured
  to be uninformative should spend trials, not screens.**

- **[Measured 2026-11-22, nightly] TONIGHT ADDED TWO GENUINELY INDEPENDENT BETS TO A BOARD THE
  RECORD HAD PRICED AT 7-12 OF THEM, WHICH IS THE BREADTH MANDATE BEING SATISFIED IN BETS RATHER
  THAN IN LABELS.** Active-return correlations over the 1,562 validation days against all 31 stored
  v3 objects: `lv_volume_shock_gkm_band` max |rho| **+0.265** (to `sl_trend_span_masked`), to the
  board lead **-0.012**, **zero** pairs at or above 0.5 — the most decorrelated object on the board,
  and the one that cleared the null. `rv_volofvol_neutral_band` max |rho| **+0.389**, to the board
  lead +0.238, zero pairs at or above 0.5. The engine's clustering assigns them **M10** and **M9**.
  The two low-volatility books correlate **+0.984** with each other, which confirms at the return
  level that the pair really was one operator apart, and each sits in the 7-object M1 cluster. **So
  the 2026-11-16 finding that "the breadth mandate counts labels, not bets" is answerable: check
  the ACTIVE-return rho of a planned object against the board, and a score whose rank persistence is
  near zero is decorrelated from this board almost by construction, because everything on it is
  slow.**

- **[Measured 2026-11-24, nightly — FOUR scored trials; THE HEADLINE, AND IT IS THE FIRST TIME THIS
  LAB HAS PRICED A COMBINATION OPERATOR IN A TRUE ONE-OPERATOR PAIR] RESEARCH `#513`'s
  FILTER-THEN-DECONCENTRATE — THE ONE COMBINATION OPERATOR IN `portfolio-learning` THE LAB HAD NEVER
  RUN — IS WORTH MINUS 0.090 OF VALIDATION SKILL, AND THE FREE SCREEN THAT WAS SUPPOSED TO PREDICT
  ITS SIGN GOT IT BACKWARDS.** Three legs (long-horizon reversal, 12-1 momentum, split-guarded 5/45
  volume shock), 90 names per leg, (peer x type) quota, equal weights within a leg, equal allocation
  across legs, monthly, identical dates. The only difference between the arms is whether a leg's
  final 90 are the deepest on its OWN score or the best on the OTHER two legs' composite:

      arm                     val sharpe   skill    90% CI             @2x cost   train skill   null pctile   IR vs pool   churn tr/val   avg_pos
      #34  filtered (#513)       +0.31     -0.026   [-0.246, +0.142]    -0.197      -0.133          99%          -0.16     5.3x / 13.7x      168
      #35  own-score control     +0.40     +0.064   [-0.118, +0.218]    -0.071      -0.140         100%          +0.19     4.7x / 11.8x      220

  The filter costs **-0.090** of skill, **-0.126** at 2x costs and **+1.9x** of validation churn
  (membership moves when ANY of three legs moves, not when one does), and does not touch train skill
  (-0.133 against -0.140). **`#513`'s nonlinearity argument is right as mathematics and worthless as
  a construction: the filter genuinely falls outside both Breiman's simplex bound and Novy-Marx's
  linear-composite equivalence, but escaping a bound that caps your upside is not the same as having
  upside.** The folder's standing rule — *the value of an aggregation operator is the value of its
  nonlinearity* — is confirmed in form and refuted in sign.
  **The screen result is the more reusable half.** Research `#514` prescribes a free holdings-only
  pre-trial screen that claims to predict the sign of the mix-versus-composite comparison before
  anything is spent. Run on 252 train month-ends before either file was written, it returned a
  per-leg Jaccard of **0.425** between the two arms' selections — its own "low overlap, past the
  crossover, the composite is the better bet" reading. **The mix won.** Its companion dilution
  statistic also failed a pre-registered expectation: the mean rank of one leg's selection on
  another leg came out at the **median** (+0.500 to +0.529, never below 0.5), i.e. long-horizon
  reversal and 12-1 momentum are nearly **orthogonal** in rank on this panel at these windows, not
  offsetting as both the source and the hypothesis assumed. **`#514` therefore joins the list of
  screens that may refuse on arithmetic and may not qualify; it has been tested once here and
  predicted the wrong sign.** Its one clause that did work is the D2 refusal test — a Jaccard at or
  above 0.90 would correctly have identified the two arms as one object, and 0.425 correctly said
  they were two.
  **One property of the operator that must travel with any future use of it: the filter makes the
  legs CONVERGE.** At an identical 90 names per leg the filtered book holds 142 distinct names on
  train month-ends against the control's 202 (168 against 220 on validation), because selecting each
  leg by the other legs' composite pushes all three toward the same names. That is the source's own
  structural warning — composite-selected names are more correlated with each other than average
  names — observed directly, and it means a composite arm has strictly less diversification
  available than its mix. The two arms are consequently NOT size-matched, and size-matching would
  require a second operator change, so this is a property to report rather than a flaw to fix.

- **[Measured 2026-11-24, nightly — THE MOST TRANSFERABLE NUMBER OF THE NIGHT, AND IT SEPARATES TWO
  THINGS THIS LAB HAD BEEN TREATING AS ONE] THE BLEND BUYS GATE CLEARANCE; THE SIGNAL BUYS SKILL.**
  A plain equal-allocation mix of three mechanically unrelated 90-name selections
  (`pl_ownscore_deconcentrate_3leg`, #35) cleared the region- and type-matched random-selection null
  at the **100th percentile of 200 replicas** — candidate +0.40 against a null median +0.28 and a
  90% quantile +0.33 — the strongest reading of that gate in 35 v3 trials, on the gate that refused
  **22 of the previous 24** candidates, with a selection term of **+0.12** and an information ratio
  against the pool of **+0.19** (the first positive IR on this board outside the volume-shock
  lineage). Swapping the one fast leg for a slow one and holding everything else fixed:

      book                       val sharpe   skill    @2x cost   gross skill   train skill   null pctile   sel term   IR vs pool   churn tr/val
      #35  rev + mom + vshock       +0.40     +0.064    -0.071      ~+0.199       -0.140         100%        +0.12       +0.19      4.7x / 11.8x
      #36  rev + mom + lowvol       +0.33     -0.003    -0.062      ~+0.056       -0.089          92%        +0.04       -0.14      2.7x / 5.0x

  So the 100th-percentile clearance and all of the skill came from the **fast leg**. But the
  remainder is real and is the part that generalises: `#36` **still passed** the null gate, with
  three legs every one of which is a measured null or near-null on its own. **Assembling independent
  selections into one book moves a book past the gate that refuses single-score books; it does not
  produce skill.** Two consequences. (i) A 100th-percentile null reading is no longer evidence of a
  signal — it is partly evidence of a construction, and the two must be reported apart. (ii) The
  mix's hypothesis as written (Breiman: skill no higher than the average of its legs) was
  **confirmed to inside any error bar**: its legs' recorded v3 skills are +0.124, a null and +0.031,
  averaging ~+0.05 against a measured +0.064. **That second half corrects this file's own standing
  reading.** "Naive dilution is already priced and already loses" has been carried since v1; on a
  three-leg mix of independently-selected 90-name sleeves under v3, dilution did **not** lose — it
  paid the average of its legs, neither above nor below, and bought a 100th-percentile null reading
  with it. The v1 claim was measured on blends of finished return series inside one family; it does
  not reach a mix of independent selections at matched size.

- **[Measured 2026-11-24, nightly — INVERTS THE PREMISE THE 2026-11-22 AND 2026-11-23 HANDOVERS BOTH
  LED WITH] A COST BILL IS ONLY WORTH REMOVING IF THE THING PAYING IT IS NOT ALSO PAYING FOR ITSELF,
  AND THIS LAB HAD NEVER RUN THAT SUBTRACTION.** Both handovers put "the volume-shock premium at
  matched tail depth in the cheapest cost tier" first, on the ground that 86% of that object's edge
  was its own cost bill. Two things happened to it.
  **(a) The axis as specified is closed by this file's own contamination rule.** A liquidity tier is
  a cross-sectional comparison of `dollar_volume` LEVELS, and the standing operating rule since
  2026-10-21/22 is that a candidate may use ratios, returns and trends of the stored panels but not
  their levels, because `dollar_volume` carries the dividend half of the as-of-fetch back-adjustment
  factor — the factor that accounted for Amihud's entire measured IC here. **Declined on those
  grounds; do not re-propose a cost-tier, liquidity-decile or ADV-threshold universe cut.**
  **(b) The reachable form — change the LEG, not the universe — was run, and cheapening lost money.**
  From #35 to #36 the bill (skill minus skill-at-2x) fell from ~**0.135** to ~**0.059**, almost
  exactly the halving the 2026-11-22 churn predictor forecast from 4.7x to 2.7x train churn. But
  GROSS skill fell from ~**+0.199** to ~**+0.056**. **The fast leg paid for itself about two to one:
  ~+0.14 of gross skill for ~+0.076 of bill.** The operative change: before proposing any cheapening
  of a recorded object, write down the gross skill the cheapening removes alongside the bill it
  saves, and refuse the proposal if the ratio is above one. The lab has eight recorded objects whose
  2x-cost stress is already stored, so that subtraction is free in every case.

- **[Measured 2026-11-24, nightly] THE COST-PER-TURN CONSTANT IS SET BY WHAT A BOOK HOLDS, NOT BY HOW
  FAST IT TRADES — ~10-11 bps PER 1x OF CHURN FOR FUNDS AND LIQUID NAMES, ~19 bps FOR THE NAMES A
  VOLUME SHOCK SELECTS.** `pt_aggregate_unit_stmom` (#37) is the fastest book ever recorded here —
  15.0x train / 17.2x validation one-way churn — and its bill is ~**0.174** of Sharpe, i.e. ~**10 bps
  per 1x**, the slow-book constant, because the panel's funds sit in the cheapest liquidity tier and
  carry no UK/HK/FR/IT/ES purchase tax. The 2026-11-22 entry measured ~**19 bps per 1x** on the
  volume-shock book at a nearly identical 16.6x. **Same churn, nearly double the bill, and the
  difference is entirely the holdings.** This was pre-registered in #37's docstring and confirmed,
  which makes it a forecast rather than a fit. It replaces the undifferentiated "~11 bps/yr per 1x"
  the record carried: the constant is a property of the liquidity tier and tax jurisdiction a score
  selects into, so it must be predicted from the score's selection and not from its speed.

- **[Measured 2026-11-24, nightly] THE AGGREGATE INSTRUMENT IS REFUTED AS A TRADED UNIT ON THIS
  PANEL — AND REFUTED BELOW THE RANDOM MEDIAN OF ITS OWN MATCHED NULL, WHICH IS THE STRONGEST FORM
  AVAILABLE.** `pt_aggregate_unit_stmom` (#37) sorted the eligible non-stock sleeve on its previous
  month's return and held the top eight, equal-weighted, monthly, with **no peer quota** (the quota
  is what deletes this object, so its absence was the design, not an omission). Validation Sharpe
  **+0.11** against a null median **+0.18** and 90% quantile **+0.34** — the **30th percentile**: a
  coin-flip selection of eight funds rotated on the same dates beat the sort. Train skill -0.322;
  both binding gates failed; the 90% skill interval [-0.834, +0.317] is by far the widest on the
  board, which is what an 8-name book buys.
  **The skill decomposes and most of it is not the sort**: the random replicas earn +0.18 against the
  ~1,000-name pool's +0.34, so about **-0.16** of the -0.223 skill is the fund sleeve itself (asset
  class plus the schedule's own cost) and only about **-0.07** is the sort. **For any all-fund or
  mostly-fund book the null PERCENTILE is the statistic that tests the claim and skill-versus-pool is
  mostly an asset-class term** — pre-registered in the docstring and confirmed.
  **Scope of the refutation, stated narrowly.** Refuted: short-horizon cross-sectional CONTINUATION
  at the aggregate level, one-month formation, on this panel's 42-fund sleeve, long-only, net of v3
  costs. NOT refuted: the country-index claim as the literature states it — the non-stock sleeve is a
  superset of country and region funds (it also holds sector, bond and commodity funds) and no
  fund-to-country mapping exists anywhere a candidate may read, so the unit tested is "aggregate
  instrument", not "country". **And one research reading rule is now measured once**: research
  `#370` holds that a near-zero developed-market long-SHORT spread cannot by itself refuse a
  long-only construction, because the effect lives in the long leg. That was used to decline a D4
  refusal before the run. It is correct as logic and was wrong as a forecast here — the long leg is
  not merely weak, it is below its own matched random median.

- **[Method, 2026-11-24 — TWO FREE RULES, BOTH LEARNED FROM A MISS] NAME A LEG WITH THREE OR MORE
  LETTERS AND RUN `static_check` BEFORE SPENDING A RUN; AND FOR A SMALL-K BOOK FROM A SMALL POOL,
  COMPUTE THE MECHANICAL ROTATION CEILING INSTEAD OF REACHING FOR THE CHURN PREDICTOR.**
  **(a)** Trial #33 was refused by the hindsight guard before anything ran because its three legs
  were keyed `"R"`, `"M"` and `"V"` in a dict and a module-level tuple — all three are real ticker
  ids on this panel, and `protocol._stock_ids()` also confirms `A` and `C`. The guard cannot tell a
  dict key from a hard-coded holding and behaved exactly as designed; the cost is a recorded trial
  that scored nothing, stored no returns, and raised the deflated-Sharpe bar for every later
  candidate. `protocol.static_check(path)` is free, runs in under a second, and catches this.
  **(b)** #37 registered train churn at 4.0-9.0x and was charged **15.0x**. The error was arithmetic:
  a monthly reform of an 8-name book drawn from ~40 units can replace the whole book every month,
  which is ~12x one-way before any drift-undoing, so 12x was the floor. The 2026-11-22 predictor
  (`train churn ~ 1.0 + 0.29 x exit200%`) is calibrated on K=100 books from ~1,000 names and does not
  transfer to small K. **Where K/N is large, the rotation ceiling is the rebalance frequency itself
  and the predictor is the wrong instrument.**
  **(c) A refinement of the 2026-11-22 validation multiplier, now on three more books.** That entry
  set validation churn at 1.30-2.00x the train figure. #36 ran at **1.85x** (inside) while the two
  blends carrying a near-zero-persistence leg ran at **2.58x and 2.51x** (outside). **The >2x
  multiplier is a property of books holding a fast leg, not of multi-leg books**: 2018-2023 name
  churn ran well above train's, and a leg whose ordering is already random amplifies that while a
  slow leg does not.

- **[Measured 2026-11-25, nightly — SIX scored trials; THE HEADLINE, AND IT RE-ATTRIBUTES THE LAB'S
  MOST-QUOTED v3 RESULT WITHOUT WITHDRAWING IT. **MECHANISM SUPERSEDED 2026-11-27**: the numbers
  below stand, but "baseline purity" is NOT what the in-window term is — trial #50 traded the
  cut's own quantity with the shock sort removed and measured gross +0.118, which a
  baseline-cleaning interaction cannot produce. Read this entry with the 2026-11-27 state entry.] A SHOCK SCORE'S BASELINE WINDOW MUST NOT CONTAIN A
  JUMP: EXCLUDING THE NAMES WHERE IT DOES IS WORTH ~+0.11 OF GROSS VALIDATION SKILL, REPLICATED ON
  TWO INDEPENDENT PANELS AT THE SAME MAGNITUDE, AND IT IS THE NODE #32's OWN FILE DOCUMENTS AS
  HYGIENE.** `lv_volume_shock_gkm_band` (#32) was the only object in 36 prior v3 trials to clear the
  region- and type-matched random-selection null (p = 0.010). One of its nodes drops any name whose
  daily |log share volume change| exceeds log(3) anywhere in the 50-day scoring window. Six books
  matched on K = 100, band = 200, (peer x type) quota, monthly schedule and equal weighting; bill =
  net skill minus skill-at-2x-liquidity-costs, gross = net + bill:

      panel   arm                               val sharpe  net skill   bill   GROSS   null pctile  churn tr/val
      volume  guard IN window (#32)                +0.368     +0.031   0.180  +0.211      99%       9.0 / 16.6
      volume  guard DISPLACED to -100..-51 (#41)   +0.250     -0.085   0.186  +0.101      97%       9.2 / 16.9
      volume  NO guard (#40)                       +0.200     -0.138   0.204  +0.066      95%      11.2 / 19.0
      range   purity filter IN window (#42)        +0.250     -0.084   0.203  +0.119      95%       9.1 / 16.4
      range   NO filter (#38)                      +0.183     -0.154   0.164  +0.010      79%      11.0 / 18.2
      range   purity filter DISPLACED (#43)        +0.146     -0.190   0.181  -0.009      58%       9.2 / 16.2

  **In-window position: +0.110 of gross skill on the volume panel, +0.109 on the range panel.
  Displaced: +0.035 and -0.019.** So the volume term splits **76/24** between purity and a
  cross-sectional stability characteristic and the range term is **100/0**. The bill is flat across
  the volume arms (0.180/0.186/0.204), so none of it is cost. **Mechanism: a "last 5 days minus the
  preceding 45" score whose 45-day BASELINE itself contains an explosion is measuring a decaying
  baseline rather than a fresh event.** The displaced arms are the controls that make this a
  mechanism rather than a shrinkage effect: matched on exclusion rate (45.6% vs 44.7%; 49.8% vs
  50.0%), on persistence (phi -0.028 vs -0.022; -0.012 vs -0.007) and on charged churn (9.2x vs
  9.0x; 9.2x vs 9.1x), keeping substantially different names (Jaccard 0.344 and 0.434), and
  differing **only in which window the exclusion reads**.
  **What this does to the record's reading of #32.** Both volume arms clear the null gate, so **the
  GATE CLEARANCE belongs to the volume shock and only the SKILL belongs to the guard**: the
  high-volume return premium's own gross contribution on this panel is **~+0.07, not +0.21**. The
  2026-11-22 entry is re-attributed, not refuted.
  **Four arithmetic corrections to #32's file, all free.** (i) The guard's exceedance rate at log(3)
  over 2,545,241 eligible printing day-names is **2.34%**, not the 0.57% quoted — that is the rate
  at log(5), and log(10) gives 0.15%. (ii) It is a rolling 50-day **maximum**, so the per-day rate
  compounds: 1-(1-0.0234)^50 = 69% if independent. (iii) Measured, it removes **55.3% of the
  eligible panel** (34.1% / 47.1% / 50.1% scorable by era against 99.7% raw) and changes **73% of
  the holdings** (top-100 Jaccard 0.274). (iv) **It cannot catch the split it was written for**:
  stored volume carries the split half of `D_i(t)`, so a window spanning a **2:1 split — the modal
  split — steps by log(2) = 0.693, BELOW log(3) = 1.099.**
  **Operative rules.** (a) Every "recent window minus baseline window" score in this lab is exposed
  and should carry an in-window purity filter; state its exclusion rate, because a filter at a 55%
  rate is a first-order construction operator, not hygiene. (b) **Price a candidate's own
  exclusions before reading its selection term**: `random_null_v3` draws replicas from the full
  region- and type-matched eligible pool and never from a candidate's own sub-panel, so any
  exclusion a candidate performs is scored as its selection. (c) Prefer the parameter-free form —
  drop names above the date's **cross-sectional median** in-window jump — which fixes the exclusion
  rate without a threshold; a literal log(3) transplant onto the range panel was **inert** (0.00% of
  day-names exceed it; top-100 Jaccard **1.000**) and was refused on D2 before it was run.

- **[Measured 2026-11-25, nightly] THE PURITY FILTER DOES NOT TRIM A BOOK, IT REPLACES ITS RETURN
  STREAM — AND THE TWO BARE SHOCK SCORES ARE ONE BET.** Active-return rho over the 1,562 validation
  days against all 41 stored v3 objects: the unfiltered 5/45 **range** shock and the unguarded 5/45
  **volume** shock correlate **+0.638** — two different panels, same bet — while the
  purity-filtered range arm correlates **-0.004** with the unguarded volume arm and **+0.018** with
  its own unfiltered twin. Half the names removed on an in-window jump criterion leaves a book
  essentially uncorrelated with the book it came from. `lv_volume_shock_displaced_guard` is the most
  decorrelated of the six (**0 pairs at or above 0.5**, max |rho| +0.460, engine cluster M10).
  **Consequence for the breadth mandate: a new SCORE is not a new bet (the two bare shocks prove
  that), and a new EXCLUSION can be. Check the active-return rho of the construction, not of the
  score.**

- **[Measured 2026-11-25, nightly — A NEW SCORE CLASS, PRICED AND NULL ON ITS OWN; the purity rule
  this score hosted was CLOSED as channel-specific on 2026-11-26 — it needs a scored quantity that
  is persistent in LEVEL, and both qualifying channels are now exhausted] THE 5/45
  LOG-RANGE SHOCK IS THE CLEANEST AND BEST-COVERED SCORE THIS LAB HAS AND IT CARRIES NOTHING BARE.**
  Mean `log(high/low)` over the last 5 printing days minus the median over the preceding 45, taken
  only on days with a volume print (high/low are forward-filled on the same 10-day cap as the close,
  so a holiday would otherwise repeat yesterday's range). It is a **within-day ratio**, so BOTH
  halves of the as-of-fetch back-adjustment factor cancel exactly — splits included — and so does
  the day's FX rate; no guard of any kind is needed. Scorable on **99.7% of eligible names in every
  era** against the split-guarded volume shock's **44.7%**. phi **-0.009** (the lab's second fast
  object), rank rho **-0.019** to trailing 126-day volatility, **+0.025** to 12-1 momentum, **+0.010**
  to the board lead, **+0.395** to the volume shock. Bare it is a **null**: gross skill **+0.010** at
  the **79th** percentile, net -0.154, three gates failed. **So the Merton-recognition /
  Barber-Odean attention channel read on the range panel is refuted as a bare sort** — and the
  score's value is as the second panel on which the purity rule was replicated. **Anti-candidate
  travelling with this entry: the bare 5/45 log-range shock as a traded sort, at any K or band.**

- **[Measured 2026-11-25, nightly — RESOLUTION LIMIT ADDED 2026-11-26: monotone only COARSELY; the
  percentile is near-exactly a monotone transform of the SELECTION term (spearman +0.991 over 46
  trials), ranks gross skill at +0.946 and NET skill at only +0.788, and three books whose gross is
  flat within 0.009 ran 36%/19%/9%. See the 2026-11-26 entry before quoting this.] THE
  RANDOM-SELECTION NULL'S PERCENTILE IS MONOTONE IN GROSS SKILL, WHICH IS THE FIRST READABLE EXCHANGE RATE FOR THE GATE THAT REFUSED 22 OF THE FIRST 24
  CANDIDATES.** Across the six matched books above: gross +0.211 -> 99%, +0.119 -> 95%, +0.101 ->
  97%, +0.066 -> 95%, +0.010 -> 79%, -0.009 -> 58%. Six points, two panels, one construction family
  (K = 100, band, peer x type quota, monthly), so it is a calibration to re-measure and not a
  constant — but it is the first time the null gate can be read in a quantity a candidate is
  designed in, and it says the 90% bar sits near **gross skill +0.03 to +0.05** for a book of this
  shape. Note what it does NOT say: the gate is insensitive to NET skill (two books at +0.119 and
  +0.066 gross both read 95% while their net skills are -0.084 and -0.138), so it prices the
  selection and not the bill. Sibling of 2026-11-17's "price a gate in the units candidates are
  designed in".

- **[Measured 2026-11-25, nightly — REFUTES A PREDICTION WRITTEN BEFORE THE RUN, AND IT WAS MINE]
  A MIX'S SKILL IS NOT THE AVERAGE OF ITS LEGS' RECORDED SKILLS, AND A NULL LEG IS CHEAP BALLAST
  RATHER THAN DEAD WEIGHT.** The 2026-11-24 handover's idea (i) run as `#39`: `#35`'s three-leg mix
  with the measured-null 12-1 momentum leg removed and everything else identical. Pre-registered at
  **+0.078** (the mean of the two surviving legs' recorded skills, +0.124 and +0.031); measured
  **+0.061** against #35's **+0.064**.

      book                        fast-leg share   net skill   bill    GROSS skill
      #36 rev + mom + lowvol            0            -0.003   0.059      +0.056
      #35 rev + mom + vshock           1/3           +0.064   0.135      +0.199
      #39 rev + vshock                 1/2           +0.061   0.153      +0.214

  Dropping the null leg raised gross by **+0.015** and the bill by **+0.018**, almost exactly
  cancelling: **marginal gross per unit of bill is 1.9 from zero to a third of the book in the fast
  leg and 0.83 from a third to a half**, so there is an **interior optimum near a third** and the
  2026-11-24 cost subtraction has now been run on its own margin. **Two consequences.** (i) The
  2026-11-24 reading that a mix "pays the average of its legs" is refuted in the family it was
  measured in — #35's landing on that average was a coincidence, and a mix's expected skill is NOT
  computable from its legs' records. (ii) A slow leg in a fast mix is doing cost work: it dilutes
  churn, so removing it returns the saving to gross and the cost to the bill together. The null
  percentile stayed at **100%**, replicating "the blend buys gate clearance, the signal buys skill".

- **[Measured 2026-11-25, nightly — TWO CORRECTIONS TO STANDING TURNOVER RULES, BOTH ON SIX FRESH
  BOOKS] THE >2x VALIDATION MULTIPLIER BELONGS TO MIXING A FAST LEG WITH SLOW ONES, NOT TO HOLDING
  ONE; AND A FAST BOOK'S BILL CAN MOVE OPPOSITE TO ITS CHURN.** (a) The 2026-11-24 entry put the
  >2x validation/train churn multiplier on "books holding a near-zero-persistence leg". Tonight's
  two **pure** fast books ran at **1.65x** (#38, 11.0 -> 18.2) and **1.70x** (#40, 11.2 -> 19.0) —
  inside the 1.30-2.00x band — while the **multi-leg** mix carrying a fast leg ran at **2.57x**
  (#39, 5.3 -> 13.6), as #34/#35 did at 2.51x/2.58x. Restated: a fast book alone sits in the
  ordinary band; a fast leg mixed with slow legs amplifies the multiplier, because the slow legs'
  low train churn is the denominator. (b) `#42` **cut** churn (11.0x -> 9.1x train, 18.2x -> 16.4x
  validation) and its bill **rose** 0.164 -> 0.203, i.e. **9.0 -> 12.4 bps per 1x**, because the
  purity filter moves the book into a more expensive liquidity tier. Fourth instance of
  2026-11-24's "the cost-per-turn constant is set by what a book holds, not by how fast it trades"
  and the first where churn and bill move in **opposite** directions — so never pre-register a bill
  from a churn forecast alone. All six turnover pre-registrations landed inside their ranges.

- **[Method, 2026-11-25 — RESEARCH `#519` RUN FOR THE FIRST TIME, AND IT EARNED ITS KEEP AS A
  REFUSAL INSTRUMENT RATHER THAN AS A SCREEN] THE TOP-K AGREEMENT MEASURE ANSWERS A QUESTION THIS
  LAB'S RANK CORRELATIONS CANNOT, AND IT REFUSED A CANDIDATE BEFORE IT WAS WRITTEN.** Fagin, Kumar
  & Sivakumar's prefix-weighted intersection metric `delta^(w)` — the average over prefixes
  `i = 1..K` of the normalised symmetric difference of the two lists' top-`i` sets — is provably
  **not** in the Kendall/footrule equivalence class, so a full-cross-section rank correlation and a
  top-K membership measure are different objects. Measured here on 252 train month-ends at K = 100:
  the range and volume shocks rank-correlate **+0.395** and their top-100 sets overlap at Jaccard
  **0.202** (`delta^(w)` **0.763**); the board lead against the volume shock is Jaccard 0.110.
  **Where it paid: as the D2 refusal instrument.** A literal transplant of #32's log(3) guard onto
  the range panel returned Jaccard **1.000** against the unfiltered arm — the threshold is inert in
  range units — and the object was declined before it cost a trial, which is what produced the
  parameter-free median restatement that then carried the night's result. **Keep `delta^(w)` as a
  refusal instrument and a grouping statistic; it is not a qualifier** (same standing as every other
  column of the pre-trial sheet). **And `#518` closed an axis for zero trials:** mean-of-ranks is
  already the maximum-likelihood aggregator in the weak-judge regime, the source's own empirical
  ranking of alternatives measures agreement with its inputs rather than accuracy, and the
  independence-of-judges assumption fails on this lab's leads — so a Kemeny / Copeland /
  local-Kemenization candidate has no pre-signable direction and is a **D5** decline. **Do not
  re-open the aggregator axis by analogy.**

- **[Measured 2026-11-26, nightly — SIX scored trials; THE HEADLINE, AND IT CLOSES A TWO-CHANNEL
  RULE BY ITS OWN PRE-COMMITTED REFUSAL. **MECHANISM RE-ATTRIBUTED 2026-11-27**: the necessary
  condition and every number below stand; what level persistence buys is not a cleanable baseline
  but a measurable short-lived STATE. See the 2026-11-27 entry.] BASELINE PURITY PAYS ONLY WHERE THE SCORED QUANTITY IS
  PERSISTENT IN LEVEL — A NECESSARY CONDITION, MEASURED ON THREE CHANNELS AND FAILED ON THE
  THIRD.** The 2026-11-25 claim was that excluding names whose scoring window contains the largest
  jumps is worth ~+0.11 of gross skill for any "recent window minus baseline window" score. Run on
  the third and last reachable ratio-only channel, close-to-close `|log return|` (`dollar_volume`
  cannot host the test — it keeps the dividend half of `D_i(t)`), with gross skill = net skill plus
  the skill-minus-2x-cost bill:

      channel  bare     in-window  displaced   IN-WINDOW TERM   displaced term  phi of the level
      volume   +0.066    +0.211     +0.101        +0.145            +0.035          persistent
      range    +0.010    +0.119     -0.009        +0.109            -0.019          persistent
      RETURN   -0.086    -0.077     -0.081        **+0.009**        **+0.005**      -0.014

  Pre-registered at +0.08..+0.14 with a refusal written at +0.035; measured **+0.009**, and the
  ETF-matched contrast (in-window vs displaced, 14.5% vs 14.2% ETF share, Jaccard 0.436) is
  **+0.004**. The refusal fired: **no third threshold, no knob, no fourth channel.** Mechanism:
  `|r|` has no level persistence, so `max |d|r||` over 50 rows is merely the largest absolute
  return in the window and the operator degenerates from baseline-cleaning to event-exclusion.
  **The decisive evidence that this is about the OPERATOR and not the signal: the bare return
  shock and the bare range shock are nearly the same bet (active-return rho +0.829 over 1,562
  validation days) yet the identical filter adds +0.009 to one and +0.109 to the other.** What the
  filter DOES buy on a non-persistent channel is risk and nothing else: both filtered arms cut the
  drawdown identically (train -66.0% -> -49.2%/-45.0%, validation -47.1% -> -39.3%/-41.9%), and a
  position-INDEPENDENT effect is by construction a characteristic effect, which sits exactly where
  2026-10-17/18's "the whole risk axis is worth nothing under this protocol" predicts.
  **Screen to carry: any future "recent minus baseline" score should print the rank persistence of
  the SCORED QUANTITY'S LEVEL (not of the score) in its docstring. Share volume and log(high/low)
  pass; `|r|` fails. Both passing channels are now exhausted.**
  *Anti-candidate travelling with this entry: the bare 5/45 close-to-close return shock as a
  traded sort, at any K or band, and the median-jump filter on any non-persistent quantity.*

- **[Measured 2026-11-26, nightly — THE FIRST REPLICATION OF ANYTHING IN THIS LAB'S v3 RECORD]
  THE BOARD'S ONLY POSITIVE RESULT SURVIVES THE DELETION OF ITS ONLY TUNED NUMBER, AND THE "SPLIT
  GUARD" WAS ALWAYS A CROSS-SECTIONAL MEDIAN SELECTION WEARING A CORPORATE-ACTION LABEL.** `#47
  lv_volume_shock_median_guard` is `#32` with the fixed log(3) cut replaced by the cross-sectional
  **median** of the identical in-window max |d log volume|:

      book                      val sharpe  net skill  bill   GROSS   null med  geography  pctile
      #32 lv_volume_shock_gkm     +0.368     +0.031    0.180  +0.211    +0.226    -0.111     99%
      #47 median cut              +0.360     +0.024    0.181  +0.205    +0.226    -0.111     99%

  **Gross differs by 0.006 and the bill by 0.001, with 31% of the holdings different** (top-100
  Jaccard 0.687) and the benchmark decomposition identical. All five pre-registrations landed.
  **The free correction that explains why: log(3) = 1.099 sits at the 44.8th percentile of the
  cross-sectional in-window-max-jump distribution** (252 train month-ends), and the median cut
  keeps 50.1% — the two rules agree on the threshold's LOCATION to 5pp while disagreeing about a
  third of the book, because a fixed cut of a time-varying distribution is not a cut of its rank.
  With 2026-11-25's finding that log(3) cannot catch the split it was written for (a 2:1 step is
  log 2 = 0.693), the corporate-action story is closed. The fixed cut also leaves 37 of 252 train
  month-ends unscorable where the rank cut scores all of them. **Prefer `#47` to `#32` as the
  lab's statement of its one non-null selection: no tuned parameter, full coverage, and 12%
  decorrelated from `#32` in active returns (rho +0.877).** What it is NOT: net +0.024 with a 90%
  CI of [-0.131, +0.153], train skill -0.100, -0.157 at 2x costs, so **86-88% of the gross is the
  book's own bill** and `research/#506`'s small-name rider stands. **A replication of a selection
  effect, not of a tradeable edge. General rule: when a construction node carries a result, re-run
  it with the node's free parameter replaced by a rank cut — it costs one trial and it is the only
  replication instrument this lab has found.**

- **[Measured 2026-11-26, nightly — CORRECTS A LESSON LINE WRITTEN EARLIER IN THE SAME SESSION,
  AND CHECKED FREE ON ALL 46 RECORDED v3 TRIALS; **SHARPENED 2026-11-27** — `selection` IS GROSS
  SKILL, because `geography` is the schedule's own cost bill, so the gate is a test of PRE-COST
  skill rather than merely "not skill"] THE RANDOM-SELECTION NULL'S PERCENTILE IS NEARLY
  AN IDENTITY ON THE SELECTION TERM, AND SELECTION IS NOT SKILL.**

      the null percentile, ranked against ...        pearson   spearman
        the SELECTION term (cand - own null median)   +0.944     +0.991
        GROSS skill (net + the 2x-cost bill)          +0.901     +0.946
        NET skill over the pool                       +0.754     +0.788
        the null MEDIAN alone                         -0.190     -0.190

  The identity is `skill = selection + geography`, `geography = null median - pool`; board-wide
  `sd(selection) = 0.109` against `sd(geography) = 0.076` at a correlation of only -0.229, and
  null medians span **+0.100 to +0.424** against a pool of +0.337. **Two consequences, each
  demonstrated twice in one session.** (i) Selection is `cand - own null median`, so **a
  construction change that lowers a book's own replica benchmark raises its percentile with the
  book unchanged**: `#1 -> #48` dropped the null median +0.286 -> +0.215 with the candidate's
  Sharpe flat at +0.30, taking the percentile 63.5% -> 94% and the skill nowhere (-0.033 ->
  -0.036). **`#48` is the first object in the record to CLEAR the null gate while LOSING to the
  pool.** (ii) 2026-11-25's claim that the percentile is monotone in GROSS skill breaks at fine
  resolution: the return triple's gross is flat within **0.009** while its percentiles run **36%
  -> 19% -> 9%**, tracking selection (-0.020 -> -0.060 -> -0.080) faithfully. **So that
  calibration stands only as a coarse one, with a resolution limit of roughly 0.02-0.05 in gross.
  Operationally: the null gate is a sound test of selection against a matched benchmark and is NOT
  a test of skill over the pool — quote a percentile only beside the book's own geography term,
  and rank with `scripts/rank_trials.py`.** The night also took the gate's membership from one
  object to three (#32, #47, #48), which is a rider on the "gate that refused 22 of 24" framing:
  that is a statement about those 24 constructions, not a bar that measures selection skill.

- **[Measured 2026-11-26, nightly — DISCHARGES A RIDER CARRIED ON FOUR CONSECUTIVE HANDOVERS] AN
  INSTRUMENT-TYPE QUOTA BUYS BENCHMARK ALIGNMENT WORTH ABOUT +0.07 OF SELECTION TERM AND BUYS ZERO
  SKILL.** `#48` is `#1 pt_lowvol_gk_quarterly` — the record's highest ETF share at 24.7% — with
  an instrument-type quota, one node, ETF share -> 6.8% against the panel's own 5.5%, 29% of the
  book displaced:

      book                        cand sharpe  null med   pool   selection  geography  skill   pctile
      #1  pt_lowvol_gk_quarterly    +0.304      +0.286   +0.337    +0.018     -0.051   -0.033   63.5%
      #48 pt_lowvol_gk_typequota    +0.301      +0.215   +0.337    +0.086     -0.122   -0.036   94.0%

  **The book's own Sharpe moved -0.003 and its skill -0.003, while selection and geography moved
  +0.068 and -0.071 — equal and opposite to within 0.003.** The mechanism is about the replicas,
  not the book: matching asset class means they hold ~7% random (mostly equity) ETFs instead of
  ~25%, which drops the replica benchmark; the quiet stocks that replaced the quiet funds in the
  BOOK earned the same Sharpe. This is larger than the one recorded instance (`#30 -> #31`, +0.056)
  and in the same direction. **So the 2026-11-22 ETF-confound hypothesis is CONFIRMED in the
  selection term and REFUTED as a route to skill; `#1`'s -0.03 is not an ETF artefact; and the six
  measurements behind "Sharpe is flat in beta on this panel" are confirmed rather than merely
  un-withdrawn. Read a type quota as a correction to the FAIRNESS of a comparison, never as an
  improvement to a book.** The record now has no object carrying the type-mismatch rider.

- **[Measured 2026-11-26, nightly — CLOSES THE ALLOCATION AXIS AND REFUTES ONE OF ITS TWO CANDIDATE
  MECHANISMS] IN A MIX OF INDEPENDENTLY-SELECTED SLEEVES THE LEG COUNT IS INERT, THE FAST SHARE IS
  THE ONLY LIVE VARIABLE, AND THE SURFACE BETWEEN A THIRD AND A HALF IS FLAT.** `#49` is the one
  cell of the (leg count x fast share) grid the recorded mixes bracketed but none occupied:

      book                      legs  fast  net skill  bill   GROSS   pctile  churn tr/val
      #36 rev+mom+lowvol          3     0     -0.003   0.059  +0.056   100%        --
      #35 rev+mom+vshock          3    1/3    +0.064   0.135  +0.199   100%   5.3 / 13.6
      #39 rev+vshock              2    1/2    +0.061   0.153  +0.214   100%   5.3 / 13.6
      #49 rev+vshock              2    1/3    +0.069   0.130  +0.199   100%   4.6 / 11.7

  **ALLOCATION at a fixed leg set** (#39 -> #49): gross -0.015, bill -0.023, **marginal gross per
  unit of bill 0.65** — confirming 2026-11-25's 0.83 estimate within one leg set for the first
  time, and confirming it is below 1. **LEG COUNT at a fixed fast share** (#35 -> #49): gross
  **0.000**, bill -0.005 — so "three legs dilute a fast leg's churn better than two" is
  **REFUTED**, and a null leg at a fixed fast share is not even ballast, it is free. **But all
  three mixes sit within 0.008 of each other in net skill against intervals about +-0.18 wide, so
  the surface is FLAT and 2026-11-25's 1.9-vs-0.83 marginal ratio was reading mostly the bill.**
  Pre-registered as the most likely of three named outcomes and it is the one that happened. Axis
  closed; no third allocation. *Anti-candidate: a fourth point on the rev+vshock allocation curve.*

- **[Method, 2026-11-26 — TWO CORRECTIONS TO THE CHURN PREDICTOR, BOTH FROM THE SAME CAUSE] THE
  2026-11-22 CHURN PREDICTOR FAILS WHEN A NODE CHANGES *WHAT* A BOOK HOLDS RATHER THAN HOW OFTEN
  IT TRADES, AND SO DOES ANY BILL FORECAST BUILT ON IT.** Thirteen pre-registrations in, the first
  two misses are `#44` (train 10.8x against a registered 11-17x) and `#48` (train 1.3x /
  validation 1.6x against 0.3-0.9x / 0.4-1.3x, where the free screen's 12.5% -> 14.3% quarterly
  replacement rate understated it because the type quota forces the book deeper into the stock
  cross-section, where the volatility ordering is less persistent). Both are selection-composition
  changes. Separately, `#45` **cut** churn (10.8x -> 8.9x train, 18.3x -> 16.3x validation) while
  its bill **ROSE** 0.159 -> 0.197, i.e. **8.7 -> 12.1 bps per 1x** — the range channel gave 9.0 ->
  12.4 on the identical operator, so **the purity filter's COST effect transfers across channels
  even where its SKILL effect does not**, and this is the fifth instance of 2026-11-24's
  "cost-per-turn is set by what a book holds, not by how fast it trades". **Rule: forecast churn
  from `exit200` only when the node under test changes the SCHEDULE; when it changes the HOLDINGS,
  widen the range and never forecast the bill from the churn at all.** One confirmation also
  landed: the >2x validation/train multiplier belongs to the PRESENCE of a slow leg in the
  denominator, not to the mix's weights — `#49` cut its fast share from 1/2 to 1/3 and still ran at
  **2.54x** (#34 2.51x, #35 2.51x, #39 2.58x), while the night's three pure fast books sat at
  1.69x / 1.83x / 1.82x inside the ordinary band.

- **[Method, 2026-11-26] `distinct_mechanisms` CAN FALL WHEN THE BOARD GAINS A FAMILY BEST, SO
  CHECK A PROSPECTIVE LEAD'S ACTIVE RHO TO THE M1 LEAD BEFORE RUNNING IT.** `#49` displaced
  `pl_ownscore_deconcentrate_3leg` as `portfolio-learning`'s family best on net skill (+0.069 vs
  +0.064, a margin the data cannot see) and the engine clusters `#49` as **M1** where the old lead
  was **M3** — so `distinct_mechanisms` went **6 -> 5** as a result of a *better* number. The count
  gates `program.md`'s per-family cap of 2, which re-imposes itself at 4. **The breadth statistic
  is a property of the leads, not of the trials, so improving a lead can destroy breadth; and
  total-return correlations cannot see any of this (every pair on this board exceeds +0.95 — always
  subtract the pool before quoting a rho).**

- **[Measured 2026-11-27, nightly — ZERO trials spent; THE HEADLINE, AND IT RENAMES A STATISTIC
  THIS FILE AND THE LAST HANDOVER BOTH LEAD WITH] THE `geography` TERM IS THE SCHEDULE'S OWN COST
  BILL CHARGED TO THE BENCHMARK, SO `selection` IS GROSS SKILL AND THE NULL GATE IS A TEST OF
  PRE-COST SKILL.** The 2026-11-26 handover's idea (i) asked what predicts
  `geography = null_median - pool` (it named K, rebalance frequency, type mix, cash share) so that
  a book could be designed with geography near zero instead of -0.11 to -0.23. Fitted on all 47
  recorded v3 trials with a stored null:

      geography = -0.0034 - 0.0102 * ann_turnover      R2 0.738   resid sd 0.038
      cost bill = -0.0047 + 0.0111 * ann_turnover      R2 0.974   resid sd 0.011
                                   ^^^ the two slopes sum to +0.0009

  (`bill` is the recorded `skill - skill_cost2x`.) K is inert (spearman +0.146, +0.011 of R2) and
  cash share cannot be it — `active_days` is 1562 for all 47 books. **The mechanism:
  `random_null_v3` gives each replica the candidate's own SCHEDULE, so a random book churned 17x a
  year pays 17x of costs and earns nothing, and falls below the fully-invested pool by exactly that
  bill.** Three consequences. (i) **The handover's idea is arithmetically empty and no candidate
  should be written for it**: moving geography to zero means trading at ~1x, and the candidate pays
  the bill it saves its replicas, so selection falls by the same amount. (ii) **`selection` is
  gross skill** — pearson +0.942, spearman +0.943, mean difference +0.0014 (sd 0.040) — which is
  the mechanical derivation of 2026-11-26's F4 (the percentile ranks gross at +0.946, net at
  +0.788) and upgrades "selection is not skill" to **the null gate is a test of PRE-COST skill and
  is blind to the bill precisely because it charges the bill to the benchmark too.** A book can
  clear it at the 99th percentile while being unaffordable, and three of the four objects that have
  cleared it are. (iii) **The per-1x constant is board-wide**: the linear form (R2 0.974) beats the
  log form (R2 0.922) at **+111 bps of Sharpe per 1x of charged annual turnover**, i.e.
  2026-11-24's "~10-11 bps per 1x" measured on 49 books rather than one, with the 0.011 residual sd
  holding the holdings-dependent part. **Confirmed out of sample the same night**: the fit predated
  both candidates and forecast `#50` at 10.2x churn to geography -0.107 (measured -0.10) and bill
  +0.108 (measured 0.104). **Stop calling the term geography; quote it as the schedule's bill.**

- **[Measured 2026-11-27, nightly — trials #50/#51, A ONE-OPERATOR PAIR; RE-MECHANISES THE BOARD'S
  ONLY POSITIVE RESULT WITHOUT WITHDRAWING ITS NUMBER] RECENT SHARE-VOLUME QUIETNESS IS A
  SHORT-LIVED STATE WORTH +0.135 OF GROSS SKILL IN THE WINDOW AND NOTHING ONE WINDOW EARLIER — SO
  #32's "HYGIENE" NODE IS NEITHER BASELINE CLEANING NOR A NAME CHARACTERISTIC.** 2026-11-25 ran
  three arms of a 2x2 and never ran the fourth: the cut's own quantity as the score with the 5/45
  shock sort removed. One node changed from `#47`:

      arm                                        gross skill  null pctile  churn tr/val  engine M
      #40 bare 5/45 volume shock, no cut            +0.066        95%       11.2 / 19.0      M1
      #32 shock + cut read IN the window            +0.211        99%        9.0 / 16.6      M1
      #41 shock + cut DISPLACED to -100..-51        +0.101        97%        9.2 / 16.9      M1
      #50 THE CUT'S QUANTITY ALONE, no shock sort   +0.118        98%        5.1 / 10.2     M10
      #51 the same, window displaced                -0.017        62%        5.2 / 10.1     M11

  `#50` was pre-registered at **[-0.05, +0.05]** for the interaction (baseline-cleaning) reading
  and **above +0.08** for the main-effect reading; `#51` at **+0.05..+0.12** if the premium belongs
  to the NAME and **-0.03..+0.04** if it belongs to the window before the rebalance. Both landed
  (+0.118, -0.017), and nine of nine pre-registrations across the pair landed. **In-window term
  +0.135 on this construction against +0.110 on the shock construction — two constructions, one
  displacement, matching to 0.025.** So removing the shock sort did not delete the term (refuting
  baseline purity as stated) and displacing the window did (refuting a quiet-name characteristic
  premium). **The 2026-11-26 necessary condition survives with a new mechanism attached: a quantity
  persistent in LEVEL is what makes "quiet recently" a measurable STATE at all, which is why `|r|`
  — phi -0.014, no level — hosted nothing in either position.**
  **The pair is the best-matched control this lab has built, and the matching is the result.**
  Score phi +0.627 both, scored-level phi +0.705/+0.709, coverage 99.9%/99.7%, exit200
  22.1%/21.8%, ETF share 6.9%/6.8%, US share 77.2%/77.3%, and the three slow confounds the score
  does carry loaded identically: **amihud126 -0.294/-0.306, seasoning +0.264/+0.266, log mean
  dollar_volume +0.287/+0.296** — all within 0.012, while the two books share 27% of their
  holdings. **A matched-loading design excludes the size, liquidity and price-history-depth axes
  without orthogonalising against a contaminated level, which the 2026-10-21/22 engine issue
  forbids. Prefer it to orthogonalisation wherever a displacement or a lag can be matched.**
  `#50` is the **fourth** object ever to clear the null gate, the first near-orthogonal to every
  reference object (|rank rho| <= 0.060 to the volume shock, 12-1 momentum, the board lead's
  reversal score, 126-day volatility; and -0.002 to +0.059 against ret5/ret21/ret63/|ret21|/range50
  on the post-hoc check), and the first with **zero** active-return pairs at |rho| >= 0.50 on the
  whole board. **Standing rider: net skill +0.014, 90% CI [-0.108, +0.141], train skill -0.116,
  -0.09 at 2x costs — 88% of the gross is the book's own bill. An attribution result, not an edge.**

- **[Measured 2026-11-27, nightly — free, from stored returns] THE SHOCK BOOKS' RESEMBLANCE TO THE
  QUIET BOOK RUNS ENTIRELY THROUGH THE CUT, WHICH IS THE ABOVE ENTRY CONFIRMED FROM REALISED
  RETURNS RATHER THAN FROM GROSS-SKILL ARITHMETIC.** Active-return rho over the 1,562 validation
  days: `#50` vs `#40` (shock, **unguarded**) **+0.062**; vs `#41` (displaced cut) +0.236; vs `#32`
  **+0.414**; vs `#47` **+0.472**; vs the board lead `#16` +0.145; max over all 48 objects +0.487.
  **Adding the cut is what makes #32/#47 resemble a book that has no shock sort in it.** Total
  returns say nothing as always (`#50` ~ `#32` +0.957, `#50` ~ `#16` +0.934) — always subtract the
  pool. **And a rider on the breadth statistic in the opposite direction to 2026-11-26's:** the
  engine opened two new clusters (M10, M11) where #32/#40/#41/#47 are all M1, yet
  `distinct_mechanisms` stayed at **5**, because neither new cluster is a FAMILY LEAD
  (`liquidity-volume`'s lead is still `#32` at +0.031 against `#50`'s +0.014). **A board can gain
  two mechanisms and measure no extra breadth, just as it can lose one by gaining a family best.**

- **[Measured 2026-11-27, nightly — THE NIGHT'S STATEMENT FOR THE HUMAN OWNER, AND IT IS A
  STRUCTURAL CEILING RATHER THAN A SEARCH FAILURE] AN IN-WINDOW STATE NEEDS A FRESH WINDOW, A FRESH
  WINDOW NEEDS FAST TRADING, AND F1 PRICES FAST TRADING AT 111 bps OF SHARPE PER 1x.** Combining
  the two findings above: `net = gross - 0.0111 x turnover`, so beating the board lead's +0.124
  requires `gross > 0.124 + 0.0111 x turnover` — **gross +0.235 at 10x churn, which exceeds every
  gross skill ever recorded here.** Now list the board's objects with gross above the slow corner's
  +0.124 ceiling: `#32` +0.211, `#39` +0.214, `#35` +0.199, `#49` +0.199, `#50` +0.118 — **every
  one of them is an in-window state or a mix containing one, and none can be traded slowly**,
  because the payoff dies when the window goes stale (`#51` is the direct measurement of that, and
  the shock's own phi of -0.009 to -0.028 is the same statement for #32). **So the only route to a
  new board lead is a SLOW score with gross skill above +0.124, and every slow score the lab has
  found is a null. Any future hypothesis should state its gross-and-turnover pair against that line
  before it is written.** This generalises 2026-11-24's one-off cost subtraction into a standing
  refusal: **do not propose cheapening an in-window state; the bill IS the price of the signal's
  freshness.**

- **[Method, 2026-11-27 — TWO CORRECTIONS, ONE TO AN INSTRUMENT AND ONE TO THE DECISION RULE
  ITSELF] FOR A PERSISTENT SCORE WITH A RETENTION BAND, `24 x exit200%` BEATS THE CALIBRATED CHURN
  PREDICTOR BY AN ORDER OF MAGNITUDE; AND D2's ABSOLUTE VALUE CONFLATES A RELABELLING WITH A
  COMPLEMENT.**
  **(a)** The 2026-11-22 predictor (`train churn ~ 1.0 + 0.29 x exit200%`) forecast **7.4x** and
  **7.3x** for tonight's two arms; they were charged **5.1x** and **5.2x**. The arithmetic — a
  banded K-book replaces `exit200%` of its holdings a month, so one-way annual churn is
  `12 x exit200%` and the charged figure counts **both sides**, giving `24 x exit200%` — forecasts
  **5.30x** and **5.23x**, both within 0.2x. The regression is calibrated on near-zero-persistence
  books and should not be used where the score's phi is high; **and this resolves a standing
  confusion in this file, where several churn pre-registrations compared a ONE-WAY name-overlap
  screen against a TWO-SIDED charged figure and were then recorded as "lower bounds".**
  **(b)** The pre-trial rule refuses a relabelling at **|rank rho| >= 0.90**. That is right for
  +1 (the same ordering) and wrong for -1: a **complement** holds disjoint names and is a different
  book. Tonight's jumpy-half book was declined to honour a pre-registration written with the
  absolute value, and it is the one object a corrected rule would admit. **The rule should be
  `rho >= +0.90` plus a separate top-K Jaccard test.** The jumpy half is worth one trial because it
  is not a mechanical mirror: a symmetric state predicts about -0.118 of gross, a tail-only
  (option-like) effect predicts near zero, and 2026-11-04/05 measured five of eight scores on this
  panel as carrying as much in the bottom as the top. Pre-signable in both branches.

- **[Measured 2026-11-28, nightly — ZERO trials spent; THE HEADLINE, AND IT IDENTIFIES THE TERM
  THAT MAKES THE TRAIN GATE REFUSE EXACTLY THE BOOKS VALIDATION LIKES] TRAIN AND VALIDATION PRICE
  ANNUAL TURNOVER AT -188 AND -54 bps OF SHARPE PER 1x, A RATIO OF 3.5x, AND THE WHOLE EXCESS SITS
  IN 2009-2017 AT -435 bps PER 1x.** Measured on the 49 v3 trials recorded before
  tonight's pair (the window-by-window table below adds `#52`, n = 50), slopes of skill on the
  **same split's** charged annual turnover, bootstrapped over the engine's own 11 mechanism
  clusters, so the non-independent objects are not counted as independent:

      slope of skill on that split's annual turnover   point       90% CI            P(sign)
      TRAIN  GROSS skill ~ train turnover            -67.8 bps/1x [-135.8,  -19.0]    0.961
      VALID. GROSS skill ~ val   turnover            +56.9 bps/1x [ -21.5, +104.8]    0.905
      TRAIN  NET   skill ~ train turnover           -187.5 bps/1x [-270.1, -128.5]    0.998
      VALID. NET   skill ~ val   turnover            -54.2 bps/1x [-136.2,   +4.4]    0.946
      the BILL's own slope                     train +119.7       validation +111.1

  and the same slope computed window by window, which is where the mechanism is:

      window                              net skill ~ turnover       t       r
      1997-2008 (thin panel, 96% US)         -50.8 bps/1x         -2.23   -0.307
      2009-2017 (SAME panel as validation)  -435.2 bps/1x        -10.35   -0.831
      1997-2017 (what the gate reads)       -187.5 bps/1x         -7.81   -0.748
      2018-2023 (what the objective reads)   -54.2 bps/1x         -2.03   -0.281

  **Five consequences.** (i) 2026-11-27's F1 (+111 bps of Sharpe per 1x of charged turnover)
  **replicates on a split it was not fitted on**, at +119.7 — the bill is the one term that is
  stable across windows. (ii) **The `min_train_skill = 0.0` gate charges speed at 3.46x the rate
  the objective does.** That is the arithmetic behind 2026-11-16's census (9 of 24 GATE_FAILs are
  train skill, 44 of 47 trials fail that gate) and behind the board's best validation objects being
  its fastest: a fast book must clear a benchmark in the window where trading was most expensive
  relative to opportunity. (iii) **The excess penalty is a 2009-2017 REGIME quantity, not a panel
  quantity**: 1997-2008 prices turnover at -51 bps/1x, almost exactly validation's -54, while
  2009-2017 — the *same* ~800-name, 48%-US panel validation runs on — prices it at **-435**, eight
  times validation. The post-GFC years are the most hostile regime to trading in the whole record
  (mean trial net skill -0.0872 there against -0.0080 in 1997-2008, pool train Sharpe +0.524
  against validation's +0.337): a benchmark compounding at a high Sharpe without trading, and
  little cross-sectional dispersion to earn a turn back. (iv) **CORRECTS 2026-11-27's structural
  ceiling arithmetic.** That entry wrote `net = gross - 0.0111 x turnover` and concluded "the only
  route to a new board lead is a SLOW score with gross above +0.124". The missing term is that
  **gross itself rises with turnover on validation** (+57 bps/1x), so the net price of speed on
  validation is about **-54** bps/1x, not -111 — fast trading costs about half what that statement
  implies, and the gross threshold at 10x churn is about **+0.17**, not +0.235. The ceiling claim
  is not refuted; its arithmetic is, and the honest version quotes the resolved quantity: the net
  slope, -54 [-136, +4]. (v) **By validation-turnover tercile the ordering inverts completely**:
  train gross +0.035 / +0.023 / -0.028 and validation gross -0.019 / -0.031 / **+0.073** from slow
  to fast. **Standing consequence: quote a candidate's gross-and-turnover pair against the -54
  bps/1x validation line, and never against the train line, which is a different regime's price.**

- **[Measured 2026-11-28, nightly — free; SHARPENS 2026-10-16/17 AND 2026-11-16 ONTO THE STATISTIC
  THE LAB ACTUALLY DESIGNS IN] "TRAIN SKILL CARRIES NO INFORMATION" IS TRUE OF NET SKILL AND FALSE
  OF GROSS SKILL, WHERE TRAIN ANTI-PREDICTS VALIDATION AT -0.44 — AND THE BILL IS WHAT HID IT.**

      corr(train, validation)                    pearson   spearman
      NET   skill (the standing figure)           +0.042    -0.041
      GROSS skill                                 -0.437    -0.369
        mechanism-cluster bootstrap: median -0.447, 90% CI [-0.687, -0.184], P(<0) 0.984
        one representative per mechanism (n 11):  -0.598    -0.582

  The net statistic reads zero **because the bill is subtracted from both splits and the bill is
  the term that behaves the same in both** (+120 and +111 bps/1x), so it cancels the signal in the
  correlation. Since 2026-11-27 established `selection = gross`, this is a statement about the
  quantity every candidate is designed in. **Two explanations were written down before measuring
  and BOTH ARE REFUTED, which is the useful part.** (a) *Panel composition.* The train split is two
  panels glued together — 1997-2008 runs 150-344 eligible names at **95-98% US**, 2009-2017 runs
  733-891 at **47-49% US**, validation 909-1034 at 49-50% — so the natural reading is that train
  averages a panel that no longer exists. But the **same-panel** sub-period anti-predicts just as
  strongly (-0.389, 90% CI [-0.692, -0.117]) as the full window (-0.382) and the dead-panel
  sub-period is the **weaker** anti-predictor (-0.249). Refuted. (b) *One calendar year.*
  Leave-one-year-out keeps corr(val gross, remaining active return) inside **[+0.65, +0.81]**
  against a full +0.78, and 2020 explains least of all (+0.276 against non-2020's +0.651).
  Refuted — though 8 of the top 12 objects do earn **more than 100%** of their cumulative active
  return in a single year, the years simply differ across objects (2018, 2022, 2023). What survives
  is the turnover axis of the entry above, and it is partial: the inversion holds **within** each
  turnover tercile at -0.27 / -0.33 / -0.39. **Standing rule, a tightening and not a relaxation:
  do not quote a train statistic as support for a candidate — and do not quote its negative
  either.** Trading the measured sign would be fitting the screen, and tonight's two trials were
  pre-registered with no train statistic in either direction.

- **[Measured 2026-11-28, nightly — trials #52/#53, THE COMPLEMENT PAIR THAT COMPLETES THE
  QUIETNESS (SIDE x WINDOW) DESIGN] THE SHARE-VOLUME QUIETNESS SORT IS ANTISYMMETRIC ON VALIDATION,
  WHICH REFUTES BOTH THE TAIL-ONLY AND THE WINDOW-LEVEL READINGS OF THE 2026-11-27 IN-WINDOW
  TERM.** The 2026-11-27 session declined its own score's complement to honour a relabelling clause
  it had written with an absolute value, and flagged the clause as wrong in the same entry. The
  corrected rule (`rho >= +0.90` **plus** a top-K Jaccard test) admits it: rho **-1.000** to #50's
  score but top-100 Jaccard **0.022** to #50's book. Four cells, each one node apart, everything
  else byte-identical:

      cell                              side    window      val GROSS   net     null %ile   churn tr/val
      #50 lv_volume_quiet_alone         quiet   in-window     +0.118   +0.014      98%       5.1 / 10.2
      #51 lv_volume_quiet_displaced     quiet   shift(50)     -0.017   -0.118      62%       5.2 / 10.1
      #52 lv_volume_jumpy_half          jumpy   in-window     -0.135   -0.233       8%       5.1 /  8.9
      #53 lv_volume_jumpy_displaced     jumpy   shift(50)      -0.118  -0.218      4%     5.0 /  8.9

  **#52 landed inside the SYMMETRIC-STATE branch of three disjoint pre-registered branches**
  (-0.16 to -0.08 symmetric, [-0.05,+0.05] tail-only, above +0.05 window-regime), at -0.135, and
  **six of six of its pre-registrations landed**: gross -0.135, null percentile 8% (< 40%), train
  churn 5.1x (in 3.0-5.5), validation churn 8.9x (in 6.0-11.0), bill 11.0 bps/1x (above #50's 10.2,
  forecast from holdings: 17.8% vs 37.5% in the >=$100M tier, 13.5% vs 4.5% taxed), train skill not
  predicted. **The quiet and jumpy sides are near-exact mirrors (+0.118 and -0.135, mean -0.009),
  so the sort carries no level term.** Two readings die. The **tail-only** reading dies because the
  jumpy side is the most negative object on the whole board and sits at the 8th percentile of its
  own matched null — the lowest percentile in 50 trials. The **window-level** reading dies because
  a 2018-2023 level effect would have lifted BOTH sides of the sort. **So the in-window term is a
  genuine cross-sectional sort on validation**, and 2026-11-27's "state" language survives this
  pair. **The 8th percentile is itself the result worth keeping: the region- and type-matched null
  gate has now been failed from below as decisively as #32/#47/#50 cleared it from above, by the
  complement of one of them, which is the first two-sided reading that gate has had.**
  **AND THE FOURTH CELL CORRECTS THE SIZE OF THE CLAIM.** `#53` was pre-registered in two disjoint
  branches — within 0.05 of zero if jumpiness is a short-lived STATE, within 0.05 of `#52`'s -0.135
  if it is a persistent NAME CHARACTERISTIC — and landed at **-0.118**, inside the characteristic
  branch, with five of five pre-registrations landing. Read the design as a **sort** rather than as
  one side of one:

      position      spread between sides   common level (mean of the two sides)
      in-window           +0.253                      -0.009
      shift(50)           +0.101                      -0.068

  **So 2026-11-27's +0.135 "in-window term", measured on the quiet side alone, is two things added
  together: a real 60% decay in the sort's cross-sectional content (+0.152 on the spread, +0.076 a
  side) and a -0.059 COMMON LEVEL SHIFT that has nothing to do with the sort.** The per-side
  displacement term is +0.135 on the quiet side and only **-0.017** on the jumpy side — the design
  is antisymmetric in the SIDE dimension and not in the WINDOW dimension, which a one-sided
  displacement cannot see. **General rule: a displacement control on one side of a sort measures
  that side's level, not the sort's content; run both sides or quote the spread, never one arm's
  delta.** The common level is reported and not explained — churn (5.0x vs 5.2x train, 8.9x vs
  10.1x validation), bill (11.2 vs 11.0 bps/1x), coverage and composition are matched across the
  two displaced arms, so it is a return-level effect of selecting on stale volume information
  rather than a cost or composition artifact, and it is the night's one open item.

- **[Measured 2026-11-28, nightly — free, from stored records; A SIGN FLIP IN THE LAB'S ONLY
  POSITIVE v3 RESULT, VISIBLE ON A SPLIT THAT WAS ALREADY PAID FOR] THE IN-WINDOW TERM IS -0.062
  ON TRAIN IN BOTH CONSTRUCTIONS, AGAINST +0.110 AND +0.135 ON VALIDATION.** The displacement pairs
  were only ever read on validation; their train arms were in `trials.jsonl` all along:

      pair (gross skill)                       validation in-window term   train in-window term
      quiet:  #50 - #51                               +0.135                    -0.062
      shock:  #32 - #41                               +0.110                    -0.062

  **Two independent constructions, one displacement, train terms identical to three decimals and
  opposite in sign to validation.** Corroborated at the score level by a free screen that scores no
  returns: the top-100 quiet slice's forward excess over the whole eligible pool runs
  **+1.6 / +0.6 / -8.0 bps** at h = 21 / 63 / 126 for the in-window arm against **+5.4 / +6.7 /
  +1.3** for the displaced arm — the displaced arm higher at every horizon, and the two arms'
  forward-window volatility ratios identical (1.063-1.068). Read with #52/#53 above, which exclude
  a window LEVEL effect, the statement is: **the quietness ordering's SIGN is split-dependent — a
  real cross-sectional sort whose sign flips between 1997-2017 and 2018-2023.** This is the
  cleanest single instance of the board-wide gross inversion two entries up, now measured on both
  sides of the sort and at both window positions, and it is the reason the lab's one positive
  result should be quoted with its split attached.

- **[Method, 2026-11-28 — THE HANDOVER'S #3 FREE ITEM, AND IT CLOSES THE OBJECT AS THE HANDOVER
  PREDICTED] A SCORE'S RANK PERSISTENCE AND ITS DECAY AGAINST ITS OWN FRESH READING ARE DIFFERENT
  QUANTITIES, AND ONLY THE SECOND PRICES THE SLEEVE OPERATOR'S PRECONDITION.**

      displacement (trading days)      1       5      10      21      50
      rank rho to the in-window self +0.979  +0.897  +0.803  +0.635  +0.269
      the arm's OWN month-to-month phi +0.625 +0.629 +0.620  +0.624  +0.625

  **The phi column is flat: it is a property of the scored quantity's level and is invariant to the
  displacement, so it says nothing about staleness.** The rho column is the one that matters, and
  it decays to +0.269 by 50 days. The 2026-10-27/28 sleeve operator requires the score's content to
  be older than the holding period; a six-month sleeve on this score would hold picks read five
  months past a decay that is already halfway gone at 21 days, so **the precondition fails by
  measurement rather than by analogy** and the operator was declined before a candidate file was
  written. Generally: **when checking the operator's precondition, measure rho(score, score shifted
  by the holding period), never the score's own phi** — #50 would have passed on phi (+0.627) and
  fails on rho.

- **[Measured 2026-11-30, nightly — FREE, zero trials; ANSWERS THE 2026-11-28 HANDOVER'S #1 IDEA,
  WHICH IT CALLED "THE ONE WORTH A SESSION"] THE BOARD'S FIVE HIGH-GROSS FAST OBJECTS ARE ALL
  NEGATIVE ON 1997-2008, THE ONE WINDOW THEY WERE NOT SELECTED ON THAT PRICES TURNOVER AS
  VALIDATION DOES; THE SLOW BOARD LEAD IS THE ONLY OBJECT POSITIVE IN ALL THREE WINDOWS.** The
  handover asked whether `#32`/`#35`/`#39`/`#49`'s gross skill (+0.199 to +0.214, the only
  readings above the slow corner's ceiling) is real or the 2018-2023 sign of its own F4, and
  observed that the stored sub-period skills make the test free. They do. 1997-2008 is the only
  admissible window: F1 of 2026-11-28 prices turnover there at -51 bps/1x against validation's
  -54, so net skill is comparable on cost-of-speed terms, where 2009-2017's -435 is not.

      trial                             val turn   val gross   val net   1997-2008   2009-2017
      #39 pl_fastslow_2leg                 13.6      +0.214    +0.061      -0.087      -0.251
      #32 lv_volume_shock_gkm_band         16.6      +0.211    +0.031      -0.031      -0.301
      #47 lv_volume_shock_median_guard     16.8      +0.205    +0.024      -0.028      -0.250
      #35 pl_ownscore_deconcentrate_3leg   11.8      +0.199    +0.064      -0.083      -0.244
      #49 pl_third_fast_2leg               11.7      +0.199    +0.069      -0.083      -0.210
      #50 lv_volume_quiet_alone            10.2      +0.118    +0.014      -0.030      -0.270
      #16 pt_oldhalf_overlap6 (SLOW)        1.6      +0.135    +0.124      +0.061      +0.053

  **Six of six fast objects negative on 1997-2008; the one slow object positive in all three.**
  Board-wide the same statement holds as a correlation: validation GROSS skill against
  1997-2008 net skill is **-0.276** (spearman -0.222) and against 2009-2017 **-0.380**
  (spearman -0.407), and of the 25 objects with positive validation gross only **11/25** and
  **8/25** are positive on the two sub-periods (means -0.010 and -0.121). **So the 2026-11-28
  handover's idea (ii) — "two objects already on the board clear the corrected bar on gross,
  which the old arithmetic said was impossible" — is answered NO: their gross does not survive
  the one window that prices speed the way the objective does.** Honest caveat, and it is why
  this is not a closure: 1997-2008 is a 150-344 name, 95-98% US panel at 40-66% Yahoo coverage,
  so "does not replicate there" is weaker than "does not replicate on a fresh modern panel",
  and no such window exists inside the rules. **Operative consequence: the fast corner is not a
  route to a board lead, and a fast candidate should not be written on the strength of a gross
  reading alone.**

- **[Measured 2026-11-30, nightly — FREE, zero trials; the sibling of 2026-11-18's
  bar-versus-power entry and the handover's idea (iii)] THE TRAIN GATE IS A TURNOVER GATE: AT
  10x TRAIN CHURN IT DEMANDS MORE TRAIN GROSS SKILL THAN ANY BOOK IN THE v3 RECORD HAS EVER
  PRODUCED.** `min_train_skill = 0.0` is a gate on train NET skill, so the gross a book must
  produce to clear it is exactly its own train bill. Fitted on the 52 v3 trials,
  `train bill = -0.0115 + 0.01197 x train_turnover` (2026-11-28's F1 at +119.7 bps/1x, here
  +119.7 again on one more trial):

      train turnover       1x     2x     3x     5x     8x    10x    15x    20x
      required train gross +0.000 +0.012 +0.024 +0.048 +0.084 +0.108 +0.168 +0.228

  Against an observed train gross whose **maximum over the whole v3 record is +0.139**
  (`pl_decade_invvol_floored`), 90th percentile +0.086, median +0.023. **So a book at 10x train
  churn needs +0.108 — above the 90th percentile of everything ever measured — and a book at 15x
  needs more than the record maximum.** Realised pass rates by train-turnover tercile:

      tercile   n   mean train turnover   passed min_train_skill   mean train gross   required
      slow     17          1.3x                 13/17                   +0.040         +0.005
      mid      17          3.4x                  8/17                   +0.013         +0.029
      fast     17          8.6x                  1/17                   -0.016         +0.091

  **This is the mechanical form of 2026-11-16's census (44 of 47 trials fail that gate) and it
  converges with the entry above from the other side: the gate refuses fast books, and the one
  window that can audit fast books refuses them too.** Two independent arguments, one conclusion
  — **a `challenge` candidate must be slow, because a fast one cannot pass the train gate at
  all.** Quote a prospective candidate's train-churn-and-required-gross pair against this table
  before writing it; this is arithmetic on the gate, not a train signal statistic, so the
  2026-11-28 prohibition does not apply.

- **[Measured 2026-11-30, nightly — trials #54/#55, A ONE-SIGN MATCHED PAIR; RESEARCH `#545`
  RESOLVED TO ITS OWN REFUSAL BRANCH] THE REALIZED-SEMIBETA DECOMPOSITION CARRIES NO SELECTION
  ON THIS PANEL IN EITHER GROUPING, AND HALF THE RESULT IS WHAT THE FREE SCREEN REFUSED BEFORE
  A FILE WAS WRITTEN.** The identity `beta = bN + bP - bM+ - bM-` is exact at every sampling
  frequency; the folder's `#545` reports `bN` positively priced, `bM-` negatively, and the
  downside-CAPM literature's "downside beta" as their sum. Three things were refused on
  arithmetic first:
  **(a) The raw form of `#545` does not exist.** `bM-` is ~6x smaller than `bN` here
  (cross-sectional means 0.089 vs 0.557), so `bN - bM-` and `bN + bM-` are rank rho **+0.842**
  apart (top-100 Jaccard 0.68) and each is **+0.95** to `bN` alone: **the semibeta story and the
  downside-CAPM story would have held one book.** Standardising each component first makes the
  contrast implementable (rho **+0.104**, Jaccard **0.142**) and is the faithful reading of a
  source whose evidence is a regression with one coefficient per semibeta.
  **(b) The P-vs-N half is refused on the source's own theorem.** With no jumps
  `plim P-hat = plim N-hat`, so that split is first-order empty; measured here at a 250-day
  window, rho(`bN`,`bP`) = **+0.874**. No trial was spent on it and no shorter window was tried
  (21 daily bars is the noise-dominated case the source concedes when it rescues its own book
  with a lambda = 0.95 smoother set by fiat).
  **(c) Volatility is neutralised by construction, not argued away.** Raw loadings on 126-day
  volatility are +0.774 (`bN`) and +0.851 (the parent); a quota across (vol quintile x
  instrument type), binding every month, takes the held books to **+0.077** and **+0.190**. A
  retention band was tried and rejected: at 3.7%/month exit it defeats the quota and the loading
  drifts back to +0.27/+0.77. **A band and a quota are not composable — the band decides most of
  the book and the quota only prices the margin.**
  The pair, everything byte-identical but the sign on `z(bM-)`:

      arm                                      gross    net    null %ile   churn tr/val
      #54 rv_semibeta_wedge_volquota   zN-zM-  +0.060  +0.024     18%        4.6 / 6.3
      #55 rv_downside_beta_volquota    zN+zM-  -0.020  -0.101     54%        5.9 / 7.6

  `#54`'s gross landed **exactly on** its own pre-registered branch boundary (+0.0600 against a
  branch at "above +0.06"), so magnitude decided nothing and **the null percentile decided the
  trial**: at 18% its median random replica (+0.41) beat it (+0.361), so 100 names chosen by the
  score did worse than 100 chosen at random on the same schedule with the same mix. Since
  2026-11-27 established `selection = gross`, **`#54`'s +0.06 of gross over the pool is schedule
  and composition, not selection.** `#55` landed inside its null branch at the 54th percentile,
  on its own null's median. **Neither pays, which is `#545`'s "US artefact / the decomposition
  carries nothing here" cell** — not its semibeta cell and not its common-level cell. **And the
  lineage is closed with the momentum rider excluded**, which is why the pair was worth two
  trials: the Econometrica co-drift bias enters `N-hat` and `M-hat` with opposite signs, so the
  wedge arm carries -0.260 of trailing-250d-Sharpe and -0.227 of 12-1 momentum loading while the
  parent arm carries **+0.002 and +0.059** — the sum cancels what the difference doubles, a
  theorem prediction confirmed on the panel before either arm ran, so **a null on `#55` cannot be
  blamed on the tilt that qualifies `#54`.** Eleven of twelve pre-registrations landed across the
  pair; the one miss was `#54`'s null percentile (40-90% predicted, 18% measured) and it is the
  miss that settled the night. The pre-committed third arm (`low bM-` alone) required `#54`'s
  gross strictly above +0.06 and did not fire; no knob was varied in any branch.

- **[Measured 2026-11-30, nightly — FREE, from the pair's own nulls; THE NIGHT'S HEADLINE, AND IT
  CORRECTS A STANDING HEADLINE ENTRY AND NAMES A NEW CONFOUND CLASS] ON A PANEL SPANNING TIME
  ZONES, ANY SCORE BUILT FROM THE SIGN AGREEMENT OF SAME-DATED RETURNS IS A REGION SCORE. THE
  DISCORDANT SEMIBETAS ARE NON-US, THE CONCORDANT ONES US, THE WEDGE ADDS THOSE LOADINGS AND THE
  PARENT CANCELS THEM.** Rank rho of each component to a US indicator, by split:

      component                      TRAIN 1997-2017   VALIDATION 2018-2023
      bN  (name down, pool down)         -0.052               +0.256
      bP  (name up,   pool up)           -0.043               +0.228
      bM- (name UP,   pool down)         -0.061               -0.260
      bM+ (name down, pool up)           -0.080               -0.329
      z(bN) - z(bM-)   TRADED            -0.008               +0.330
      z(bN) + z(bM-)   TRADED            -0.098               +0.024

  **The concordant pair loads US and the mixed-sign pair loads non-US, so the wedge sums two
  region loadings into the largest region tilt of any combination and the parent cancels them to
  zero.** The book-level consequence, on validation month-ends: the wedge holds **82.7% US
  against an eligible pool at 49.5%** — a **+33.2pp** overweight — while the parent holds 49.1%,
  dead on the pool, at identical 4.3% ETF share. **The mechanism, stated as a reading and not a
  measurement: a non-US listing closes hours before the US names that are half the pool, so a
  non-US name's same-dated return carries the previous US session's sign disproportionately and
  mechanically looks like "rising while the pool falls".** This is the same time-zone mismatch
  v3's next-real-close fill convention was built to remove from EXECUTION, re-entering through
  the SCORE, where no fill convention can reach it. **Three consequences.**
  **(i) CORRECTS 2026-11-27's F1 and 2026-11-28's (i).** Those entries establish
  `null_median - pool = -0.0034 - 0.0102 x ann_turnover` (R2 0.738) and rename the term "the
  schedule's own cost bill". The relation **replicates** on all 52 stored nulls (fit
  **-0.0015 - 0.01041 x turnover**, R2 0.682) — and tonight's wedge is **the largest residual on
  the whole board**: forecast -0.068 at 6.31x churn, measured **+0.073**, residual **+0.141**,
  where only **5 of 52** trials have a positive term at all. Its one-sign twin, at nearly the
  same turnover, is forecast -0.081 and measured -0.111. **Two books one sign apart, a 0.184 gap
  in a term the record attributes entirely to turnover. `null_median - pool` is a cost bill PLUS
  a region-composition term, and the second is invisible until a region-tilted book is run.**
  **(ii) The region-matched null is the only gate that sees this, and it worked.** It priced a
  +33pp US bet at the 18th percentile while the skill statistic — measured against the *whole*
  pool — read +0.06 of gross. `calendar_peers`' own docstring predicted exactly this; tonight is
  the first matched pair to isolate it. [**REFUTED 2026-12-01 — this clause has the gate exactly
  backwards, and the file's own 2026-10-13/14 derivation says so.** `random_null_v3` replaces each
  entered name with one of the same type AND listing region, so a region bet is inherited by every
  replica and cancels in the percentile: *"region rotation, country momentum and cross-region
  lead-lag are matched move-for-move by their own null and can never move the percentile off
  ~50%."* The 18th percentile therefore cannot be the +33pp US bet — it is the book's
  **within-region selection**, which the 2026-12-01 three-term fit prices at **-0.049**. The region
  tilt lands in the SKILL statistic (measured against a 49.5%-US pool), where the entry's own
  "+0.06 of gross" reading is correct, and the null gate is the one gate that is blind to it. Two
  contaminations, two different places; say which one a reading is about.]
  **(iii) A METHOD RULE, and it is the one I got wrong tonight: SCREEN COMPOSITION ON THE PANEL
  THE OBJECTIVE READS, NOT THE ONE TRAIN READS.** My pre-trial screen measured the wedge's US
  share on train at **+4.9pp** over the pool and I recorded it as "close". On validation it is
  **+33.2pp**. The screen was not wrong, the panel is: train is 74.3% US (1997-2008 runs 95-98%),
  validation 49.5%, so a region tilt has almost nothing to bite on in the window I screened.
  **Any composition screen — region, type, size, liquidity — quoted from the train window
  understates a tilt by however much the panel's own composition has shifted, and this one
  understated it 7-fold.** Quote both windows or quote validation.
  **(iv) The confound class is wider than semibetas**: it covers co-skewness, sign-concordance,
  up/down-capture, correlation-regime and any lead-lag construction that compares same-dated
  returns across listings. `#25 rv_coskew_low_overlap6` (-0.19) and `#24 rv_dcorr_low_overlap6`
  (-0.30) are already on the board and are members of it. **Before writing any such score,
  measure its rank rho to a region indicator on the VALIDATION panel; if it exceeds about 0.2,
  the object is a geography bet and the null gate will say so.** [**CONFIRMED IN ITS MEMBERSHIP
  AND CORRECTED IN BOTH ITS INDICATOR AND ITS CONSEQUENCE, 2026-12-01.** Membership: `#24` reads
  **+0.582** and `#25` **+0.327** on validation, `#24` being the largest clean-object loading on
  the board. Indicator: use **Asia (JP+HK)**, not "non-US" — Europe's loading is -0.089 and
  +0.073 on the two, and only Asia closes before the US session without overlap. Consequence: the
  null gate will NOT say so (the correction above), and the threshold is a SCORE statistic whose
  consequence is conditional on the BOOK's quota — the board lead's score reads +0.352 while its
  book is 6.7pp US-stock UNDERweight, because `calendar_peers` quotas it. Screen the score to know
  what the quota must absorb, and the holdings to know whether it did.]

- **[Measured 2026-12-01, nightly — FREE, zero trials; THE HEADLINE, AND IT CORRECTS THE 2026-11-30
  HEADLINE'S CONSEQUENCE (ii) WHILE CONFIRMING ITS MECHANISM BY AN INDEPENDENT ROUTE] THE
  SESSION-OFFSET CONFOUND IS AN **ASIA** EFFECT, NOT A "NON-US" ONE, AND THE REGION-MATCHED NULL
  IS THE ONE GATE THAT **CANNOT** SEE IT — THE REGION BET LANDS IN THE SKILL STATISTIC AND THE
  18th PERCENTILE WAS WITHIN-REGION SELECTION ALL ALONG.** 2026-11-30 measured the semibeta wedge
  `z(bN) - z(bM-)` at validation rank rho **+0.330** to a US indicator, read the cause as the
  non-synchronous close (recorded as "a reading, not a measurement"), and concluded that *"the
  region-matched null is the only gate that sees this and it worked — it priced a +33pp US bet at
  the 18th percentile."* Both halves were tested tonight. **(1) The mechanism is confirmed and
  sharpened, by research `#549`'s own falsification test** (GIR's structural inequality: for a
  market closing before the anchor, `corr(anchor_t, foreign_{t+1}) > corr(anchor_t, foreign_t)`),
  train, stocks only, US equal-weight anchor:

      region   n    corr(US_t, reg_t)   corr(US_t, reg_{t+1})    gap
      JP      257        0.084                 0.425           +0.341
      HK      115        0.233                 0.433           +0.200
      UK      133        0.589                 0.237           -0.352
      DE       54        0.607                 0.190           -0.417
      FR       52        0.625                 0.184           -0.441
      NL       39        0.632                 0.190           -0.442
      US anchor's OWN lag-1 autocorrelation: -0.0428 (n 5449)

  **Asia is stale and Europe is not**, and the gap orders by session overlap exactly as the
  timestamp arithmetic requires, against a US own-autocorrelation an order of magnitude smaller —
  which is GIR's own proof that the gap is measurement rather than a lead-lag mechanism. The
  semibeta components then load on exactly that split, on validation: `bM-` rho_ASIA **+0.385** /
  rho_EUR **-0.067**, `bM+` **+0.426** / **-0.018**, `bN` **-0.307** / **+0.025**, the wedge
  **-0.446** / **+0.066**. **So "non-US" was the wrong indicator and Europe behaves like the US
  on this statistic; the right description is "closes before the US session with no overlap".**
  **(2) `#547`'s horizon-invariance screen, with an attenuation control, returns the
  session-geometry branch.** `1/q` is the predicted contamination share; the observed decay has to
  beat the attenuation a coarser sample's own estimation noise produces, so split-half reliability
  was measured in the same cells (a control written into the pre-registration before any number
  was read):

      q   nobs   wedge rho_US   wedge rho_ASIA   bM- split-half reliability   sqrt(rel), q=1 = 1
      1    250      +0.331          -0.446                0.461                     1.000
      5     50      +0.108          -0.166                0.187                     0.637
     10     25      +0.067          -0.134                0.119                     0.508
     21     12      -0.060          -0.037                  --                        --

  rho_ASIA falls to **0.300** of its q=1 value and rho_US to **0.202**, against the **0.508** pure
  attenuation predicts — monotone and ~1.7x faster than noise alone, so branch (A). **(3) And the
  consequence (ii) is refuted on the record's own derivation.** `benchmarks.random_null_v3`
  replaces each entered name with one of the same type **and listing region**, so a region bet is
  inherited by every replica and cancels in the percentile — which this file already derives
  (2026-10-13/14: *"region rotation, country momentum and cross-region lead-lag are matched
  move-for-move by their own null and can never move the percentile off ~50%"*). The 18th
  percentile therefore cannot be the +33pp US bet; it is the book's **within-region selection**,
  and F3 below prices that at **-0.049**. **The two contaminations go to two different places: a
  region tilt contaminates SKILL (measured against a 49.5%-US pool) and is invisible to the null
  gate; poor within-region selection contaminates the PERCENTILE and is invisible to skill.**
  Quote which one a reading is about. Anti-candidates travelling with this entry: the "non-US"
  framing of the session-offset confound class (use the Asia/Europe split, or the measured
  staleness gap); and any claim that the region-matched null prices a region bet.

- **[Measured 2026-12-01, nightly — FREE, zero trials; ANSWERS THE 2026-11-30 HANDOVER'S #1 ITEM
  AND REFUTES THE PREDICTION I PRE-REGISTERED FOR IT] 7 OF 15 REFERENCE SCORES ARE GEOGRAPHY BETS
  AT THE 0.2 THRESHOLD **ON VALIDATION** AGAINST 3 OF 15 ON TRAIN — AND THE BOARD LEAD'S SCORE IS
  ONE OF THEM WHILE ITS BOOK IS NOT, BECAUSE THE CALENDAR-PEER QUOTA ALREADY DOES THE WORK.**
  The handover asked for 2026-11-30's validation-panel region threshold run board-wide, and called
  it the night's highest-value free item because it "could re-attribute several recorded nulls from
  *no signal* to *a region bet the null gate correctly refused*". Run on every reference score the
  record quotes (name-weighted within-date rank rho to a US / Asia / Europe indicator, eligible
  names only, 72 validation month-ends against 252 train):

      score                        VAL rho_US  rho_ASIA  rho_EUR   max|rho|  | TRAIN max|rho|
      logP [contaminant control]      +0.596    -0.598    -0.077     0.598   |     0.230
      amihud126                       -0.597    +0.513    +0.209     0.597   |     0.352
      dcorr_low      [#24's score]    -0.415    +0.582    -0.089     0.582   |     0.213
      m3_oldhalf     [#16's score]    +0.352    -0.250    -0.118     0.352   |     0.089
      coskew_low     [#25's score]    +0.206    -0.327    +0.073     0.327   |     0.111
      m3_recenthalf  [#13's control]  +0.315    -0.196    -0.157     0.315   |     0.142
      quiet50        [#50's score]    +0.164    +0.064    -0.275     0.275   |     0.183
      clv252                          +0.179    -0.160    -0.084     0.179   |     0.138
      mom12_1                         +0.130    -0.113    -0.032     0.130   |     0.048
      dvs252 / turn_trend / rev21 / vol_shock / vol126 / range_shock: all <= 0.130

  **My pre-registered prediction was that `#24` and `#25` are members and that the board lead is
  not. The first half landed — `dcorr_low` is the largest clean-object loading on the board at
  **+0.582** to Asia and `coskew_low` is a member at 0.327 — and the second half is REFUTED:
  `m3_oldhalf` is a member at +0.352.** Three things follow and the third is what makes the first
  two safe. **(i) The re-attribution the handover hoped for does not happen**, because a
  region-matched null never charged those books for geography in the first place (entry above);
  what the loading contaminates is their skill against the pool, and `#24`/`#25` are at the **0th**
  percentile of their own nulls, i.e. refused on within-region selection. **(ii) The screen is a
  VALIDATION screen or it is nothing**: 7 of 15 cross 0.2 there against 3 of 15 on train, and the
  board lead's own loading runs 0.089 train to 0.352 validation — the fourth instance of
  2026-11-30's "a composition screen quoted from the train window understates a tilt by however
  much the panel's composition has shifted" (train 75.7% US, validation 49.5%). **(iii) THE
  THRESHOLD IS A SCORE-LEVEL STATISTIC AND ITS CONSEQUENCE IS CONDITIONAL ON THE BOOK'S QUOTA.**
  Measured at book level on validation (holdings only), `m3_oldhalf`'s book is **4.3pp UNDERweight**
  US and `#24`'s is +1.0pp, because `calendar_peers` quotas them; `#54`, the only book with a large
  tilt (+33.2pp), is the one that replaced the peer quota with a (volatility quintile x type) one.
  **So the lab's standard quota neutralises a score-level region loading of +0.58, and a geography
  verdict on a SCORE is only a verdict on a BOOK that does not region-quota.** Standing rule: run
  the screen on the score to know what the quota has to absorb, and on the book's own holdings to
  know whether it did. Exactly two recorded books carry a real tilt: `#54` at +33.2pp (no peer
  quota) and `#3 lv_illiq_peer_neutral_band` at +20.0pp / `#1 pt_lowvol_gk_quarterly` at -20.8pp.

- **[Measured 2026-12-01, nightly — FREE, zero trials; DISCHARGES THE 2026-11-30 HANDOVER'S IDEA
  (ii) AND REPLACES THIS FILE'S ONE-TERM RELATION WITH A FITTED THREE-TERM ONE] `null_median -
  pool` IS THE SCHEDULE'S COST BILL **PLUS** A REGION TERM AT +0.46 OF SHARPE PER UNIT OF US-STOCK
  OVERWEIGHT **PLUS** A TYPE TERM AT +0.41 PER UNIT OF ETF OVERWEIGHT — AND THE THREE-TERM FIT
  FORECASTS LAST NIGHT'S "LARGEST RESIDUAL ON THE WHOLE BOARD" TO 0.002.** 2026-11-27 fits
  `null_median - pool = -0.0034 - 0.0102 x turnover` (R2 0.738 board-wide) and renames the term
  "the schedule's own cost bill"; 2026-11-30 finds `#54` the largest residual on the board (+0.141)
  and concludes the term must be a cost bill plus a region-composition term, leaving it unfitted.
  Fitted, on 24 trials whose candidate files were re-run for HOLDINGS ONLY (no returns scored) over
  the validation month-ends, each share taken against the eligible pool's own:

      model                             R2     resid sd   coefficients (n 24)
      turnover only                    0.256    0.0487   turn     -0.00785 (t -2.75)
      turnover + ETF share             0.282    0.0478   d_etf    -0.134   (t -0.86)
      turnover + US-STOCK share        0.717    0.0300   turn     -0.01062 (t -5.71)
                                                         d_us_stk +0.310   (t +5.85)
      turnover + US-STOCK + ETF        0.857    0.0213   turn     -0.01117 (t -8.21)
                                                         d_us_stk +0.457   (t +8.99)
                                                         d_etf    +0.414   (t +4.44)

  **Both composition channels are real and they are collinear, which is why either alone
  misleads.** `d_etf` is insignificant and wrong-signed on its own (t -0.86) and +0.414 jointly,
  because an ETF-heavy book is US-stock-light (`corr(d_us_stk, d_etf) = -0.654`, VIF 1.9). **The
  ETF coefficient independently reproduces a recorded number from a different design**: 2026-11-26
  measured a 24.7% -> 6.8% ETF change as worth +0.07 of selection term on a paired one-operator
  arm, and `0.179 x 0.414 = +0.074`. Forecast against measurement: `#54` **+0.075 vs +0.073**,
  `#3` +0.075 vs +0.087, `#1` -0.056 vs -0.051, `#16` -0.022 vs -0.016, `#28` +0.001 vs +0.007.
  **A first pass that counted the panel's 23 US-region ETFs as "US" was re-run rather than
  reported**, because the type channel is of the same magnitude as the region one and would have
  been read as it. **Scope, and it is not optional: these 24 trials were CHOSEN to include the
  known extreme residuals, so the one-term R2 of 0.256 here is NOT comparable to the recorded
  0.682-0.738 on all 52** — the finding is the improvement on a common sample (R2 0.256 -> 0.857,
  residual sd halved, all three terms past |t| 4.4), not the level of any R2. Finishing the fit on
  all 54 is free and is the obvious next free block.
  **Two uses, both immediate.** (i) The derived column `selection = skill - (null_median - pool)`
  puts the **board lead at +0.140**, larger than its headline skill of +0.124, because its book is
  6.7pp US-stock underweight. (ii) It **closes research `#545` for zero further trials**: `#54`'s
  selection is **-0.049**, measured against a benchmark already matched on region, so the region
  bet was never in the gate that graded it and no de-contamination of the score — a coarser
  sampling interval included — can rescue a selection term that came out below its own null's
  median. **Anti-candidate travelling with this entry: the semibeta wedge or the downside-beta
  parent at any sampling interval or estimation window, and any construction whose case is removing
  the session-offset confound from a score the region-matched null already graded.**

- **[Method, 2026-12-01 — AND IT IS A SPLIT ASYMMETRY IN THIS FILE'S OWN MANDATORY CONTROL] THE
  WITHIN-REGION LOG-`P` CONTROL WAS CALIBRATED WHERE LOG `P` IS NEARLY ORTHOGONAL TO REGION AND IS
  APPLIED WHERE IT IS HALF A REGION INDICATOR, SO IT REMOVES A SMALLER OBJECT ON VALIDATION THAN ON
  TRAIN. THE VOLATILITY HALF OF THE JOINT CONTROL IS UNAFFECTED.** Share of the control variable's
  own cross-sectional RANK variance that lies BETWEEN region, eligible names, per date:

      variable    TRAIN mean / median      VALIDATION mean / median
      log P         0.204 / 0.035              0.539 / 0.523
      vol126        0.098 / 0.044              0.103 / 0.079

  On validation **54%** of log `P`'s rank variation is between region, against a train median of
  **3.5%**. The 2026-11-08/09 rule ("any screen at a forward horizon beyond h = 63 must partial out
  the log price level, within region, before it is read") therefore does different amounts of work
  on the two splits, and the 2026-11-13/14 calibration that showed it "removes what it should and
  manufactures nothing" was run on train. **Two consequences.** (i) The region screen of the entry
  above is **not** redundant with the mandatory control on validation — it is most of what the
  control cannot reach there, which is why `logP` itself reads rho_US **+0.596** on validation
  against +0.230 on train. (ii) `vol126` is stable across splits at ~10%, so the de-risking-in-
  costume half of the joint control transports and only the level half is split-asymmetric.
  Nothing recorded changes: every verdict that rested on the control rested on it in the refusing
  direction, and a weaker control cannot manufacture a refusal.

- **[Measured 2026-12-01, nightly — trial `#56`, A ONE-NODE REPLICATION OF THE BOARD'S BEST
  NON-`price-trend` OBJECT] `#28`'s VALIDATION SKILL DOES NOT SURVIVE REPLACING ITS RIDGE'S FITTED
  COEFFICIENT MAGNITUDES WITH THEIR SIGNS — SELECTION GOES +0.048 TO EXACTLY ZERO AND THE
  PERCENTILE 86% TO 50% — WHILE THE PAIR IS UNRESOLVED AT |t| 2. THAT CONJUNCTION IS A THIRD
  INDEPENDENT FAILURE TO CORROBORATE IT.** `sl_micro_span_masked` (`#28`) is the only v3 trial ever
  to come within 0.007 of its own random-selection null's bar, holds the board's narrowest positive
  interval, and carries exactly one tuned constant in its pipeline
  (`learned_span.RIDGE_ALPHA = 10.0`). 2026-11-26 names the lab's only replication instrument —
  re-run the object with the construction node's free parameter replaced by a parameter-free rule —
  so the ridge's **magnitudes** were replaced by their **signs**, with the walk-forward fit, the six
  features, the window, the lag, the release floor, the fill-lagged target, the zero floor and the
  `moment_book` (K=100, peer x momentum-tercile quota, six sleeves) all byte-identical:

      arm                     gross     net    selection   null %ile   churn tr/val    se
      #28 micro_span_masked  +0.075  +0.055     +0.048        86%      2.03 / 2.48   0.1382
      #56 micro_span_signs   +0.021  -0.003      0.000        50%      2.17 / 2.76   0.0691

  **The two statistics disagree in a way that is the finding.** On GROSS the delta is **-0.054**,
  inside the pre-registered "unresolved" band (branch (i) needed within 0.04, branch (ii) more than
  0.08 below), and the paired statistic agrees rather than rescuing it: `metrics.sharpe_diff_se`
  over the 1,562 common days gives **0.0659** at rho 0.9866 for a Sharpe difference of +0.0584,
  **paired t +0.89** — the eleventh of this lab's paired validation comparisons and the eleventh
  under |t| 1.96, landing exactly on 2026-11-19's line (median |d skill| 0.043 against a paired SE
  of 0.056). On SELECTION it is not ambiguous: the sign-only book's Sharpe is **+0.3335 against its
  own null's median +0.334**, the 50th percentile, which was pre-registered as branch (ii)'s band.
  **So the point estimates say the fitted magnitudes carry about +0.05 of `#28`, and the design
  cannot certify that at |t| 2.** Read with 2026-11-08/09 (`#28` sits at the **2nd percentile** of
  its own null on TRAIN, at every sleeve count) the standing description of `#28` as "the one live
  object on the board" should be retired: it is one validation point estimate with no instrument
  agreeing with it. **Three riders.** (a) This narrows 2026-10-15/16 and 2026-11-04/05 rather than
  contradicting them: those closed a weighting over NAMES derived from the selecting score; a
  fitted linear coefficient vector is a weighting over FEATURES, and it is the first such object
  measured here. (b) **Do not sweep the alpha** — that is a parameter sweep and not a replication;
  removing the magnitudes removes the constant's whole channel in one node. (c) Score rank rho
  between the two arms was **+0.716** on validation (top-100 Jaccard 0.387) and the realised
  **active-return rho +0.753**, against the 2026-11-06/07 law `act_rho = +0.113 + 0.654 x rank_rho`
  forecasting +0.581 — inside that law's residual sd of 0.284, and a fourth case of a score-level
  rho understating a book-level one. Engine cluster M7 with `#28`; `distinct_mechanisms` unmoved.
  `#56` carries the **narrowest error bar on the whole v3 board** (se 0.0691).

- **[Measured 2026-12-01, nightly — THE TWO STANDING AFTER-SESSION BOARD CHECKS AT n = 54, AND ONE
  OF THEM NEEDS ITS THRESHOLD QUOTED FROM NOW ON] THE RAW `null_pctile` PASS COUNT HAS GONE 5-of-27
  TO 17-of-54 AGAINST 5.4 EXPECTED, WHICH LOOKS LIKE A TREND AND IS LINEAGE REPLICATION: AT A
  CLUSTERING THRESHOLD THAT ACTUALLY GROUPS ONE BET TOGETHER IT IS STILL THE CHANCE RATE.**

      unclustered, 54 scored v3 trials:  mean pctile 0.553 (U(0,1) 0.500, se 0.039)
                                         variance 0.1411 (U 0.0833), over-dispersion 1.69x
                                         17 pass the 10% gate against 5.4 expected
      clustered on ACTIVE returns, single linkage:
        rho 0.95 -> 50 clusters | 14 passes vs 5.0 expected | clustered mean pctile 0.537
        rho 0.80 -> 38 clusters | 10 passes vs 3.8 expected | 0.505
        rho 0.50 -> 14 clusters |  2 passes vs 1.4 expected | 0.433
        rho 0.20 ->  2 clusters |  1 pass   vs 0.2 expected | 0.540

  The 17 raw passers are five lineages (five old-half, five volume-shock, four mixes), and the
  2026-11-16 reading holds at rho 0.50 and 0.20 while breaking at 0.80/0.95 — thresholds that leave
  38 and 50 clusters out of 54 objects, i.e. that barely cluster. **Standing rule: quote this check
  with its clustering threshold attached, and read only the thresholds at which near-duplicates are
  actually merged.** The dispersion test is unchanged in verdict and stronger in n:
  `sd(skill)` **0.1175** against `rms(skill_se)` **0.1379**, implied `var(true skill)`
  **-0.0052 (NEGATIVE)**, ratio 0.726 with `P(ratio >= observed) = 0.869` under the
  identical-true-skill null — so at 54 trials the board is still consistent with 54 objects of
  **identical** true skill, which is the same statement as 54 of 54 in tier 1.
  **Method rider that cost the first run of this check: `skill_se` is a TOP-LEVEL field of a trial
  record, not a field of `validation`.** The 2026-11-18 entry says "every scored v3 trial stores
  both `skill` and its paired block-bootstrap `skill_se`" without saying where, and reading it off
  `validation` returns it for 0 of 54 records.

- **[Measured 2026-12-02, nightly — trials #57/#58/#59, three one-node arms; THE HEADLINE, AND IT
  SPLITS THE 2026-12-01 DECOMPOSITION INTO A FORECASTABLE HALF AND A USELESS ONE] `skill =
  selection + (null_median − pool)` IS ADDITIVE IN THE GAP TERM AND THE GAP TERM IS PREDICTABLE TO
  ±0.006; THE SELECTION TERM IS NOT A PROPERTY OF THE SCORE AND CANCELS 40–50% OF EVERY COMPOSITION
  CORRECTION.** Three arms, each changing exactly one quota node of a recorded book, each with its
  forecast written into the candidate file before the run:

      arm  book                        d(d_us)  forecast d(gap)  measured  resid   d(select)  d(skill)
       1   lv_illiq_quota_maintained   −0.192       −0.0854       −0.0810   +0.004   **+0.036**  −0.045
       2   pt_oldhalf_..._typequota    +0.070       +0.0113       +0.0000   −0.011     −0.001    −0.001
       3   pt_lowvol_gk_peertypequota  +0.262       +0.1144       +0.1170   +0.003   **−0.058**  +0.059

  Mean |residual| on the gap **0.006** over a 45pp swap range. But selection moved **+0.036 and
  −0.058 on the two large swaps — opposite directions, mean |move| 0.047, eight times the gap
  model's error** — and in all three arms it moves *against* the gap change, cancelling **37% / — /
  50%**. Mechanism: matching a book's region mix to the pool means taking worse-ranked names where
  it was under-represented, and the ranking depth given up is worth about half the composition gain.
  **Rule to carry: a composition term may be quoted as an ATTRIBUTION and must be HALVED before it
  is quoted as an expected gain.** This retires the 2026-12-01 handover's idea (i) in the form it
  was proposed, while confirming the fit it was built on. *Anti-candidate travelling with this
  entry: a fourth point on the composition-offset curve inside `price-trend` or
  `liquidity-volume`, and any candidate whose case is a composition correction quoted at full
  size.*

- **[Measured 2026-12-02, nightly — FREE, holdings only; THE CONSTRUCTION LAW, AND IT BEARS ON EVERY
  BANDED BOOK IN THIS LAB] A RETENTION BAND DISCARDS THE QUOTA ITS OWN SELECTOR ENFORCES, AND THE
  DRIFT SCALES WITH THE HOLDING PERIOD RATHER THAN WITH THE BAND'S WIDTH.** `peer_quota_select`
  enforces a per-date pool-proportional quota and a band then throws it away: the book is
  `keep ∪ additions`, not the quota'd `target`. On `lv_illiq_peer_neutral_band`, at a 97.1-of-100
  monthly keep rate:

      split                  per-date quota `target`   realised book   additions
      train 1997-2017             −0.024 US-stock         +0.068      2.4 names
      validation 2018-2023        **+0.029**              **+0.220**  2.9 names

  The quota is neutral on BOTH splits and the additions are nearly neutral too, so the +0.220 is
  neither: it is **inventory drift**. A 3%-a-month book is a multi-year moving average of the
  compositions its quota used to target, and this panel's benchmark moves under it — the eligible
  pool's US-stock share falls **67% → 47%** as the eight non-US indices join in 2009.
  **The law is identified by its negation**: `pt_oldhalf_overlap6`, whose inventory is six
  six-month sleeves, sits within **+0.009** of its own quota on both axes. So a band's effective
  holding period is not its width — at a 97% keep rate the surviving names are selected to keep
  surviving — and **a book's composition must be checked on the split it will be judged on, not on
  train**: the parent's own docstring reports "79% US against the pool's 76%", which is true on
  train and understates the validation gap by 15pp. `strategies/lib/quota_maintain.py` is the
  repair (release the excess from the over-quota groups, fill from inside the band in the
  under-quota ones; +0.223 → +0.031 for a name-churn rise of 0.35x → 0.43x/yr). **Screen to carry:
  print a candidate's US-stock and ETF share against the pool's, on BOTH splits, for any book with
  a retention band or any inventory held longer than a quarter.**

- **[Measured 2026-12-02, nightly — FREE, holdings only; DISCHARGES THE 2026-12-01 HANDOVER'S IDEA
  (ii) AND CORRECTS ONE OF ITS COEFFICIENTS] THE THREE-TERM COMPOSITION FIT REPLICATES ON ALL 54
  BOOKS AND IMPROVES; ITS ETF COEFFICIENT WAS INFLATED 1.5x BY THE SELECTED SAMPLE.**

      (null_median − pool) ~ ...                  n = 54, unselected        n = 24, selected
        turnover only                 R2 0.684 sd 0.0431 turn −0.01048    R2 0.256 turn −0.00785
        turnover + US-STOCK + ETF     R2 0.897 sd 0.0251 turn −0.01144    R2 0.857 turn −0.01117
                                               d_us  +0.43429 (t +10.1)        d_us  +0.457
                                               d_etf +0.27044 (t  +7.5)        d_etf +0.414

  Turnover and US-stock transport; `d_etf` does not, because the selected sample contained a
  100%-ETF book. **A suspicion recorded earlier in the same session — that the two composition
  terms were sample-selection distortions of the turnover coefficient — is wrong and is recorded as
  wrong.** Census over all 54: the composition term in skill units exceeds 0.05 on **7** books and
  0.02 on **20**, mean |term| 0.022, max 0.141; only **9 of 54** books are matched to within 2pp on
  both axes. The handover's "exactly three books carry a real tilt" was its selected sample
  speaking. **And the deflating half, which closes the question the handover opened:**
  `spearman(skill, composition-free skill)` over 54 is **+0.925** with the top four unchanged — the
  channel is large per book and **does not reorder the board**. Largest two re-attributions:
  `rv_semibeta_wedge_volquota` +0.024 → −0.117, `pt_lowvol_gk_typequota` −0.036 → +0.078 (arm 3
  delivered +0.023 of that, the offset above eating the rest).

- **[Measured 2026-12-02, nightly — trial #58, THE CLEANEST MATCHED PAIR IN THE v3 RECORD] THE BOARD
  LEAD IS A STOCK-SELECTION CLAIM, NOT AN ETF EFFECT, AND A PEER QUOTA DOES NOT CONTROL INSTRUMENT
  TYPE.** The lead held **11.4%** of its book in the 42 ETFs against an eligible pool at 4.4%, and
  2026-11-16 records that `random_null_v3` draws ETF replicas from all eligible ETFs **without
  inheriting a book's asset-class mix** — filed and never tested. Adding the type axis to its quota
  cells (ETF +0.0707 → +0.0005, US-stock −0.0674 → +0.0027, name churn 0.60x → 0.60x **unchanged**)
  moves skill −0.001, selection −0.001, its own null median **+0.0000**, 2×-cost skill +0.0000,
  train skill −0.001, both train sub-periods ≤0.002, at an unchanged **100th percentile**.
  **Mechanism, and it is why the handover's +0.031 was a double count**: the lead's US-stock deficit
  and ETF surplus are equal and opposite, so the peer quota IS region-neutral and simply does not
  say whether a US slot is filled by a US stock or a US-listed ETF. A hypothesis of mine that the
  tilt was quota mass dropped by `peer_quota_select`'s `n < 1` rule is **refuted**: largest-remainder
  allotment gives the identical tilt (−0.074 vs −0.074) and coarsening the cells makes it worse
  (−0.123). **Rule: (peer × type) is the minimum quota for a mixed stock/ETF panel; peer alone
  controls geography and nothing else.** Cite `pt_oldhalf_overlap6_typequota`, not the parent: same
  bet, one confound gone.

- **[Measured 2026-12-02, nightly — FREE, from stored returns; THE NIGHT'S MOST CONSEQUENTIAL NUMBER
  AND IT INVERTS THE 2026-12-01 READING OF `#28`] THE WHOLE TOP OF THE v3 BOARD IS ONE CALENDAR
  YEAR, AND `#389`'s ex-best-12-MONTHS STATISTIC CANNOT BE RUN ON VALIDATION AT ALL.** The handover
  called ex-best-12m on `#28` "the decisive free test". It is not decisive and cannot be: at n = 72
  months, 12 months is a **sixth** of the sample and the statistic is a ratio by a denominator that
  is itself insignificant, so **every** object reads deeply negative (board lead −155%; its own
  bootstrap 90% interval on the K=5 share is **[−344%, +370%]**). The instrument's threshold is a
  function of sample length and the train version worked at n = 166 with t +2.66. Rescaled to drift
  by **calendar year**, it discriminates sharply:

      object                          2018  2019  2020  2021  2022  2023  TOTAL  ex-2022
      pt_oldhalf_overlap6              +66  −282  −675  +519 +1522   +83  +1232   **−290**
      pt_oldhalf_overlap6_typequota    +81  −253  −580  +574 +1510   +85  +1417    **−93**
      pt_oldhalf_sync6                  −4  −349  −449  +430 +1385   +48  +1060   **−325**
      pt_old_half_ex_phase6_control   +358  −556  −117  +259 +1134  −257   +822   **−312**
      pt_decade_old_half_depth_neut    −16  −582  −423  +476 +1127  +192   +774   **−353**
      sl_micro_span_masked            +326   −78  +264  +227  −207   +12   +544    +751
      pl_third_fast_2leg               +12  −632   +74  +346  +655  +271   +727     +72
      lv_volume_shock_gkm_band        +242  −337   −17   −13   −54  +630   +451    +505

  **All five M3/old-half objects — the entire top of the board by skill — earn their whole
  validation active drift in 2022 and are net NEGATIVE over the other five years.** Of the 21
  positive-skill objects with stored returns, **13 have one calendar year carrying more than 100% of
  their whole drift and 14 of 21 peak in 2022.** This is the validation twin of 2026-11-12/13's
  train result ("82% of the twenty-one-year drift is 2004-2008"), reached independently on the split
  that chose these objects, so **Goyal-Welch condition 3 fails on validation as well as on train.**
  Two consequences. **(a) `#28` is the board's most robust object, not its least** — best-year share
  **60%**, ex-best-year **+218** bps, against the lead's 124% and −290 — so 2026-12-01's "`#28`
  should stop being described as the one live object" is inverted by the one `#389` instrument that
  works at n = 72. **(b) It is a breadth statistic the return-correlation clustering misses:** 14 of
  21 positive objects peaking in the same year is ONE bet, while the standing check clusters active
  returns at rho 0.50 and finds 14 clusters of 54. **Run a best-calendar-year and ex-best-year
  census beside that clustering; it is one `groupby` over stored returns and it is sharper.**

- **[Method, 2026-12-02 — TWO OF MY OWN PRE-REGISTERED PREDICTIONS FAILED AND BOTH FAILURES WERE
  WORTH MORE THAN THE THREE THAT LANDED] WHEN A FREE DIAGNOSTIC REFUTES THE PREMISE OF A WRITTEN
  PRE-REGISTRATION, AMEND IT IN WRITING *BEFORE* THE NUMBERS AND RE-AIM THE TRIAL AT THE DIAGNOSED
  CAUSE — DO NOT RUN THE ARM AS WRITTEN.** Tonight's original pre-registration aimed both arms at
  "add a type axis to the quota cells" on the strength of the handover's census. Free blocks B–D
  then found that `#3`'s tilt was inventory drift (a different fix entirely), that the board lead's
  was a type substitution (the right fix, on the other book), and that my own dropped-cell
  explanation was wrong. Amendment 1 re-aimed both arms before any skill number existed; amendment 2
  declared arm 3 before its composition was measured. **Three of five predictions landed and two
  failed — the selection-invariance band, twice, at +0.036 and −0.058 — and the failures are the
  entry above, while the three that landed only confirmed a fit that already existed.** Two
  corollaries. **(a) Pre-register the FORECAST, not the hope**: writing an exact number
  (−0.0854, +0.0113, +0.1144) into each file before the run is what made a mean residual of 0.006
  readable as a result rather than as a coincidence. **(b) A prediction of less than one residual
  standard deviation is not a test, and should be labelled as such in the same breath**: arm 2's
  forecast was 0.45 sd and its landing was reported as carrying no weight, which is why arm 2's
  value is its ETF answer and not its forecast.

- **[Measured 2026-12-03, nightly — FREE, from stored returns; FINISHES THE 2026-12-02 HANDOVER'S
  IDEA (i) AND CORRECTS ITS FRAMING TWICE] DROPPING ONE CALENDAR YEAR REORDERS THE WHOLE TOP OF
  THE v3 BOARD AND IT IS 2022 AND ONLY 2022 — BUT 2022 IS *NOT* DISPROPORTIONATELY WHERE THE
  BOARD'S CROSS-OBJECT DISPERSION LIVES, AND THE CENSUS GENERALISES A RECORDED ENTRY RATHER THAN
  DISCOVERING ONE.** Skill recomputed on each of the six leave-one-year-out windows, 57 objects,
  stored validation returns only:

      drop  pool Sharpe  spearman(skill_full, skill_ex)  top-5 overlap  n_pos
      2018     +0.540              +0.960                    4/5        15/57
      2019     +0.144              +0.938                    4/5        30/57
      2020     +0.337              +0.849                    3/5        30/57
      2021     +0.187              +0.968                    4/5        18/57
      2022     +0.572              +0.785                 ** 0/5 **      9/57
      2023     +0.268              +0.921                    4/5        17/57

  (full-window pool +0.337.) **2022 is the only drop that empties the top five**, and the five
  `price-trend` M1/M3 leaders all FLIP SIGN: +0.124→−0.043, +0.123→−0.042, +0.106→−0.051,
  +0.088→−0.040, +0.070→−0.065. The ex-2022 top of the board is a different set entirely:
  `#28` +0.096, `#19` +0.062, `#18` +0.056, `#32` +0.043, `#35` +0.017. **Median LOO spread is
  0.151 against a median |skill| of 0.084**, so one calendar year moves the statistic by ~1.8x
  the thing being measured. **First correction, and it is to the handover that asked for this:**
  "the v3 ranking is substantially a ranking of 2022 exposure" is too strong. The cross-object
  dispersion share (`cov(year drift, total drift)/var(total drift)`) is 2018 +0.012, 2019 +0.053,
  2020 +0.116, 2021 **+0.273**, 2022 **+0.306**, 2023 **+0.240**, and `spearman(that year's
  drift, recorded skill)` is **highest for 2021 (+0.697)**, not 2022 (+0.574). 2022 decides the
  *level* and the *top*; it does not own the dispersion. **Second correction: this is not new.**
  2026-11-04/05 already recorded that "January 2022 alone is 43% of `#16`'s whole validation
  active return and the other 65 months are −10.5%", with `#16`'s skill negative in 51% of
  rolling two-year windows. Tonight generalises one object's recorded entry to 57; the
  2026-12-02 handover presented it as the night's discovery and it was already in this file.
  **Also measured and NEGATIVE: the engine's mechanism count is not a 2022 artifact** —
  `ranking.mechanism_clusters` at rho 0.50 gives **14 clusters on the full window and 14 with
  2022 dropped**, so the handover's conjecture that `distinct_mechanisms` "overstates the
  board's breadth" via 2022 is refuted in the form it was proposed. What *is* true is narrower:
  only **9 of the 21** positive-skill objects stay positive ex-2022, and those 9 fall into **4**
  correlation clusters, not 14.

- **[Measured 2026-12-03, nightly — FREE; THE CONTROL THAT KILLS THE OBVIOUS DESIGN USE OF THE
  ENTRY ABOVE, AND IT IS A STANDING RULE] LEAVE-ONE-YEAR-OUT STABILITY IS ~LINEAR IN A BOOK'S
  ACTIVE RISK, SO "POSITIVE IN ALL SIX LOO WINDOWS" IS NOT A STATEMENT ABOUT ITS SCORE.** Exactly
  3 of 57 objects are positive in all six windows (`#28`, `#35`, `#39`), which reads as a
  robustness finding and mostly is not: `spearman(LOO spread, annualised active vol)` = **+0.690**
  (p 0.0000), and **`LOO spread / active vol` is FLAT in active vol** (rho +0.134, p 0.319), i.e.
  the spread scales essentially linearly in active risk. The three "survivors" sit at the
  **14th / 26th / 30th percentile** of the board's active risk and their spread-per-risk is
  **1.72 / 2.45 / 2.66** against a board median of **2.72** — so two of the three are simply
  low-active-risk books. **Only `#28` clears on the risk-scaled version**, and it is also the only
  object on the board whose information ratio **RISES** when 2022 is removed (+0.219 → +0.389);
  `spearman(IR_full, IR_ex2022)` is +0.830 and 11 of 57 objects have IR > 0 on both.
  **Standing rule: divide any year-stability or sub-window-stability statistic by the book's own
  active risk before reading it as evidence about a score.** Undivided, it ranks books by how
  little they bet.

- **[Measured 2026-12-03, nightly — FREE; THE ATTRIBUTION, AND HALF OF THE SHARED 2022 IS THE
  PANEL RATHER THAN ANY MECHANISM] 2022 IS THE ONLY YEAR IN WHICH THE AVERAGE RECORDED OBJECT
  BEAT THE POOL AT ALL, AND IT IS THE POOL'S OWN WORST YEAR — AND IT IS *NOT* A SHARED STATIC
  DEFENSIVE TILT.** Mean active drift across all 57 objects, bps per calendar year, against the
  pool's own Sharpe on the same days:

      year   2018    2019    2020    2021    2022    2023
      mean     -3    -358    -366     -72    +319    -122
      pool  -1.118  +2.001  +0.420  +1.574  -0.787  +0.905

  **36 of 57 objects have positive 2022 active drift, including 19 of the 36 NEGATIVE-skill
  ones**, so a large part of the shared 2022 is a property of the benchmark's bad year and not of
  any score. It is not only that: positive-skill objects averaged **+698** bps in 2022 against
  **+98** for negative-skill ones. **And it is not a static defensive exposure.** Regressing each
  object's active return on the pool's excess return gives pool beta mean **−0.036**, median
  −0.027, sd 0.180, range [−0.474, +0.422], 35 of 57 negative — but `spearman(pool_beta,
  recorded skill)` = **+0.046 (p 0.735)**, no relation at all. The pool lost 1338 bps of excess
  in 2022 and the pool-beta term explains only **+48 of the mean +319 bps (15%)**. Removing the
  static exposure leaves the ordering intact: `spearman(raw drift, alpha)` **+0.889**,
  `spearman(skill, alpha)` **+0.978**, top-5 overlap 3/5. **MY OWN ERROR, REPORTED:** the first
  version of this block reported a "residual drift" column and read a "top-5 overlap 0/5" off it;
  OLS residuals sum to zero by construction, so that column was identically zero and the line was
  noise on numerical zeros. The **intercept**, not the residual sum, is the object. Corrected
  above. **Method rider: when a decomposition is additive in a drift, check the identity
  (`alpha*T + beta*S = raw`) before reading any column of it** — it costs one line and would have
  caught this immediately.

- **[Measured 2026-12-03, nightly — trials `#60`/`#61`, A THREE-POINT PROFILE; RESEARCH `#547`
  RUN FOR THE FIRST TIME AND ITS LIMIT FOUND] THE OWN-RETURN AUTOCORRELATION SPAN DECAYS IN THE
  SAMPLING INTERVAL, BUT NOT LIKE `1/q` — INVERTING `#547`'s OWN LAW ON THE USABLE STEP
  ATTRIBUTES ONLY ~26% OF `#28`'s SELECTION TO THE SAMPLING INSTANT.** `#547` (the folder's #1
  owed item for four consecutive nights) says a distortion originating in the sampling instant is
  bounded in `q` while a signal term grows with it, so its share falls like `1/q`; read the TREND,
  not the level. Applied to `#28`'s span at `q = 1 / 5 / 21`, with the composition term split out
  by `skill = selection + (null_median − pool)` at pool +0.337:

      q   val Sh   skill   null med    gap   selection  null pct  train sk   2x cost
      1    0.392  +0.055     0.344  +0.007     +0.048       86%    -0.057    +0.035
      5    0.378  +0.041     0.340  +0.003     +0.038       80%    -0.023    +0.022
     21    0.247  -0.090     0.293  -0.044     -0.046       18%    -0.034    -0.112

  Of the −0.145 fall in skill, the composition/coverage term is **−0.051 (35%)** — the `#559`
  cost pre-registered as an objection before the run, since `rho_6` at `q = 21` reaches 126 days
  further back and under protocol v2 a longer window silently selects longer-standing index
  members. Selection carries the other 65%. **Inverting the `1/q` law on the `q = 1 → 5` step**,
  where the estimator still has ~470 overlapping observations: if a fraction `f` of the daily
  selection were a sampling-instant distortion, `q = 5` would read `0.048*(f/5 + 1 − f)`;
  measured +0.038 gives **`f` = 0.26**. So about a quarter of the daily span is consistent with
  the sampling instant and **about three quarters survives time aggregation** — the opposite
  weighting to the one the hypothesis assumed, which is why a landing *direction* is not a
  confirmed *mechanism*. **THE INSTRUMENT'S LIMIT, WHICH THE FOLDER DID NOT ANTICIPATE:**
  lengthening `q` attenuates a sampling-instant distortion AND degrades the estimator, in the
  same knob. At `q = 21`, `rho_6` spans 126 days of lag inside a 504-day window, and the tell is
  the null percentile — **18%**, i.e. *actively worse than random selection from its own pool*,
  which is a ridge fitted on noise plus `#388`'s floor, not the 50th percentile "no signal" looks
  like. **On a 504-day window `#547` is usable to about `q = 5` and confounded beyond it**; the
  long end needs the estimation window lengthened with `q`, which reintroduces the `#559` cost it
  was meant to avoid. That trade-off is the instrument's real price and is now measured.
  **Corroborated per region, which is `#547`'s own second instruction** (free block D, train,
  unfloored, stocks only): the three intervals are near-orthogonal in **every** session block and
  do **not** order by session offset — `rho(q1, q5)` is −0.045 (Asia, 228 names, 108 months),
  +0.034 (Europe/other, 177, 108), −0.002 (US, 326, 192). If the daily score's disagreement with
  the longer ones were the ~15h non-synchronous close, Asia would separate from the US and it does
  not. (Caveat: the non-US blocks carry 108 months against the US's 192, because the eight non-US
  indices join in 2009.) `rho(q5, q21)` is the largest pair everywhere (+0.180 / +0.177 / +0.122),
  so the two long intervals agree with each other more than either agrees with daily — consistent
  with `q = 1` carrying a distinct component, and with that component being small.
  **What this closes.** The frictions branch of `statistical-learning` is now measured at three
  sampling intervals whose scores are near-orthogonal (unfloored rank rho **+0.015 / +0.042 /
  +0.137** over ~736 eligible names at 192 train month-ends; top-100 Jaccard 0.137–0.173 against a
  random-overlap floor of 0.073), and **not one of the three clears the null gate** (86th, 80th,
  18th percentile). The family still has **no recorded lead**, because `#28` is itself a GATE_FAIL.
  **Anti-candidates travelling with this entry: the own-return autocorrelation span at any
  sampling interval `q > 5` on a 504-day estimation window, and any further point on this
  profile.**

- **[Method, 2026-12-03 — TWO RULES, ONE FROM A FREE SCREEN AND ONE FROM A PRE-REGISTRATION
  DEFECT OF MINE]** **(a) A RELABELLING TEST MUST BE RUN ON THE *UNFLOORED* SCORE OVER THE FULL
  ELIGIBLE SET.** Run with `#388`'s zero floor in place, the D2 screen on tonight's arms read
  top-100 Jaccard **0.59–0.61** against rank rho ~0.00 — two statistics that cannot both be true
  of the same pair, and the explanation is that the floor restricts the comparison to the subset
  where *all* candidates' forecasts are positive, which pre-selects agreement in exactly the tail
  the Jaccard looks at. Unfloored over ~736 names the same pairs read rho +0.015 and Jaccard
  0.137 against a 0.073 random floor. **When two agreement statistics disagree, suspect the
  selection applied before them.** **(b) A PROFILE PREDICTION MUST BE WRITTEN ON THE TREND, NOT
  ON A `max` OVER ITS POINTS.** My pre-registered flat-branch criterion was
  `max(S(5), S(21)) >= S(1) − 0.030`, which a monotone-decreasing profile with a slow first step
  satisfies — and did (+0.041 ≥ +0.025) while every point fell. Both my directional call and my
  flat-branch criterion "passed", which means the criterion discriminated nothing. `#547` itself
  says to read the trend; I operationalised it as a one-point threshold and that was the error.
  **(c) A related process miss, recorded because it was avoidable:** P4 predicted both arms would
  cluster with `#28` at active-return rho ≥ +0.50; `rank_trials.py` gives them their own labels
  **M15** and **M16**. I had measured P3's score rho of +0.015 *before* the run and did not amend
  P4, although two near-orthogonal scores cannot produce books correlating at +0.50. The
  amendment was available and unwritten. **Note on the two mechanism counters, second instance of
  the 2026-11-26 point:** `rank_trials.py` clusters all 59 recorded trials and gives both arms new
  labels, while `leaderboard.json`'s `distinct_mechanisms` stays at **6** because it clusters
  family bests only and neither arm is one. The two use different sets and different label spaces
  (the leaderboard calls `statistical-learning`'s best M5 where `rank_trials` calls it M7), so a
  mechanism label means nothing without the file that produced it.

- **[Measured 2026-12-04, nightly — trials `#63`/`#64`, A ONE-NODE PAIR; RESEARCH `#557`
  DISCHARGED AT BOTH LEVELS AND IT IS THE FIRST BOOK-LEVEL PRICE OF A SESSION-CONFOUND
  OPERATOR IN THIS RECORD] CONDITIONING A DEPENDENCE STATISTIC ON A NAME'S OWN DOMESTIC
  MARKET INSTEAD OF A GLOBAL POOL REMOVES THE REGION LOADING AT SCORE LEVEL AND IS WORTH
  **+0.023 OF SHARPE IN SELECTION** AT BOOK LEVEL — AND UNDER A PEER QUOTA IT BUYS NOTHING
  IN COMPOSITION, BY CONSTRUCTION.** `#557` asked, for free, whether the within-market
  operator removes the tilt `learnings.md` [2026-12-01] puts on every same-dated statistic on
  this panel (a US close is ~15h after a Tokyo close of the same date). Score level, one-
  parameter Clayton LTD from Kendall's tau over 252 days, 72 validation month-ends, true
  listing regions:

      leg             rho(score, Asia)   dates |rho| >= 0.20   rho(score, US)   mean LTD
      within-market        +0.044               3%                 -0.109        0.601
      global pool          -0.440              92%                 +0.360        0.437

  (train: -0.042 and -0.460; the two scores agree at rank rho +0.728 on validation, +0.886 on
  train, so this is a different book and not a relabelling.) **The operator is real.** Carried
  to a scored book — identical estimator, window, overlap floor, zero-pinning, leave-one-out
  leg, three-month refresh, (calendar peer x depth tercile) quota, K=100, six overlapping
  sleeves — and decomposed with `skill = selection + (null_median - pool)` at pool +0.337:

      leg            val Sh   skill   null med   null pct   selection   composition   train sk
      within-market   0.371  +0.034     0.311      88%       +0.060       -0.026       -0.079
      global pool     0.334  -0.003     0.297      82%       +0.037       -0.040       -0.079

  **Selection +0.060 -> +0.037: the operator's book-level value is +0.023**, and `#557`'s free
  score-level screen therefore TRANSPORTS. `#63` is the closest `range-variance` object to the
  null gate in the v3 record (0.008 of Sharpe short of the 90% bar) and is the family's best
  recorded result; **neither book clears the null bar or the train-skill gate** (train skill
  -0.079 both, train Sharpe 0.45 against the pool's 0.524, maxDD -66%). **THE LAW THAT FELL
  OUT, AND IT REFUTES MY OWN PRE-REGISTERED MECHANISM: under a peer quota a score's geography
  loading is priced in the SELECTION term and NOT in `null_median - pool`.** I pre-signed the
  global book as a US tilt that would raise skill against the whole pool while the
  region-matched null absorbed it; both books' composition terms are negative and the global
  one's is MORE negative. The quota neutralises the region axis at entry — which is the entire
  reason it is mandatory — so a score's region loading cannot reach a quota'd book's
  composition. **Any prediction about a quota'd book's composition must be made from the
  quota's own axes, never from the score's correlation with a region indicator.**
  **Anti-candidates travelling with this pair:** the GLOBAL-leg lower-tail-dependence score at
  any window or construction on this panel (now priced as strictly worse in selection); the
  volatility-decile exclusion as a route to rescuing either leg (`#563`(c) needs both the
  measurement-error and the confound argument, and the US source's GARCH-filter robustness
  supplies only one). **Recorded as UNREACHABLE rather than untried:** the within-market leg at
  the faithful five-parameter convex-copula MLE, ~70,000 fits per `generate_weights` call.

- **[Measured 2026-12-04, nightly — FREE, research `#564` DISCHARGED AND ITS OWN HEADLINE
  PROPERTY REFUTED ON THIS PANEL] THE POOLED MONTHLY TAIL EXPONENT IS *NOT* A REGIONAL-
  VOLATILITY INDEX AND THE FIXED-QUANTILE THRESHOLD DOES WHAT THE SOURCE CLAIMS — BUT THE
  STATE'S AR(1) IS +0.073 HERE AGAINST A REPORTED 0.927, AT A MEASURED RELIABILITY OF 0.935,
  AND ITS SIGN IS BACKWARDS FOR A CRASH-RISK VARIABLE.** Kelly-Jiang's estimator (threshold at
  the 5th percentile of the pooled cross-section of all eligible names' daily returns inside
  the month, `lambda = mean(ln(R_k/u))` over the exceedances), per complete month, 1997-2023,
  reported with the exceedance count behind every estimate per `#567`:

      window        series   mean lam   sd      median K   1/sqrt(K)   corr(lam, own dispersion)
      validation    POOL      +0.334   0.039       964       0.032            +0.050
      validation    US        +0.341   0.053       477       0.046            -0.107
      validation    EU        +0.324   0.050       216       0.068            +0.096
      validation    ASIA      +0.322   0.045       271       0.061            +0.230

  Mean pairwise bloc correlation **+0.503** on validation (+0.415 on train), **inside** the
  source's own 0.38-0.87 benchmark band across disjoint partitions of one market, and no bloc
  series correlates above **+0.230** with its own bloc's realised cross-sectional dispersion.
  **So `#566`'s expected failure (iii) does not fire and the threshold's claim to track tail
  SHAPE rather than SCALE is confirmed here for free.** **What does fire is a property the
  folder treated as given.** Monthly AR(1) is **+0.073** on validation (+0.281 on train)
  against the source's reported **0.927** — and that is NOT estimation noise: two disjoint
  random halves of the same month's cross-section give estimates correlating at **+0.877**
  (Spearman-Brown reliability **0.935**; train +0.762 / 0.865), so the error-corrected AR(1) is
  **+0.078**. The state is measured well and genuinely does not persist here. **And its sign is
  backwards:** corr(lambda, the pool's own monthly return) **+0.532**, corr(lambda, the pool's
  realised monthly vol) **-0.402** on validation. Mechanically it reads HIGH when a few names
  blow up in a calm market and LOW when everything falls together — a **concentration**
  statistic, not a crash-risk state. **THE GENERAL INSTRUMENT, and it is the transferable part:
  a SPLIT-HALF reliability estimate on a pooled cross-sectional statistic is strictly better
  than `#567`'s `1/sqrt(K)` and answers a question the arithmetic cannot** — it prices every
  source of estimation error, not only the exceedance count, and it is what separates "the
  series does not persist" from "the series is noise". Here `1/sqrt(K)` = 0.032 would have
  predicted at most ~8% attenuation of an AR(1); the measured attenuation was ~92%.

- **[Measured 2026-12-04, nightly — trial `#62`, FREE screens `#565`; A THIRD INSTANCE OF A
  STANDING RULE AND THE CLEANEST ONE] THE MOST ORTHOGONAL CHARACTERISTIC IN THIS LAB'S v3
  RECORD CARRIES +0.006 OF SELECTION. ORTHOGONALITY IS NECESSARY AND IS NOT CLOSE TO
  SUFFICIENT.** The aggregate-tail-state loading (each name's next-month return on the current
  pooled `lambda`, rolling 120 months, 36-month minimum) measured on validation against this
  panel's three standing confounds: rank rho **+0.045** to 252-day pool beta, **-0.059** to
  Garman-Klass volatility, **-0.059** to price-history depth, with top-100 Jaccards **0.087 /
  0.086 / 0.034** against a ~0.057 random-overlap floor — and **+0.444 / 0.219** and **+0.205 /
  0.143** against loadings on the two substitute regressors (the pool's own monthly return;
  minus its realised vol), so D2 does not fire either. `#565`'s closure condition does not
  fire and the family does not close on the folder's stated ground. Scored: skill **+0.016 =
  selection +0.006 + composition +0.010**, validation Sharpe 0.353 against the null's 90% bar
  0.405 (56th percentile), **its own mechanism label M17**. It is also the 5th of 62 recorded
  v3 objects positive on all six of {validation skill, 2x cost, delisting haircut, train skill,
  train 1997-2008, train 2009-2017} — the other four are three variants of one `price-trend`
  old-half score plus `#19` — and prints **1.29x** validation / **0.98x** train turnover, the
  2nd-lowest and the LOWEST in the v3 record. **None of that is selection.** The quota moves
  its predictive slice screen by **+0.2 bps/month** (+13.8 unquota'd -> +14.0 quota'd), which
  is what orthogonality to depth at -0.059 predicts, so `#566`'s expected failure (ii) does not
  fire either. **All three of `#566`'s stated expected failures are measured and not one fires,
  and the object still carries six thousandths of a Sharpe.** Anti-candidate travelling with
  this entry: the aggregate-tail-state loading at any estimation window on this panel (a longer
  window averages a regressor measured non-persistent at reliability 0.935; a shorter one is
  the source's own declared deviation), and any further point on the pooled-exponent profile.

- **[Method, 2026-12-04 — FOUR RULES, ALL FOUR FROM DEFECTS OF MINE IN THE SAME NIGHT]**
  **(a) A PREDICTIVE SLICE SCREEN MUST ASSERT THAT ITS RETURN INDEX IS STRICTLY LATER THAN ITS
  SCORE'S DATE, BEFORE ANY COLUMN OF IT IS READ.** Block C indexed "next-month" returns with
  `mret.loc[t]`, which is the return OF month `t`. It read **-18.6 bps/month** and I wrote
  `#62`'s pessimistic pre-registration on it; the corrected screen reads **+13.8 bps/month,
  t +0.91** unquota'd and **+14.0, t +0.80** quota'd, and the engine's own verdict agrees with
  the corrected number. Same class as the 2026-12-03 OLS-residual error: a one-line identity
  check on a derived column would have caught both. **(b) PRE-REGISTER A NULL PERCENTILE FROM A
  FORECAST OF `selection`, NEVER FROM A FORECAST OF `skill`.** Both of tonight's first two
  trials did the same thing: the skill band landed (+0.016 inside [-0.15,+0.02]; +0.034 inside
  [-0.10,+0.06]) and the null-percentile band was refuted in the same direction (56th against
  "below 50th"; 88th against "20th-70th"). The decomposition says why — the null median moves
  with the book's own composition, independently of the pool, so a book with negative
  composition reads HIGH against its null at LOW skill. Two refutations, one cause, and it is a
  calibration defect rather than two coincidences. **(c) A STABILITY SCREEN BUILT ON A MEDIAN
  SPLIT CANNOT HAVE A SMALL COUNT, AND MY P4 FORECAST WAS INNUMERATE RATHER THAN MERELY WRONG.**
  I forecast "at most 4 of 59" objects below the board median spread-per-risk AND above the
  50th null percentile; two near-independent ~50% conditions on 60 objects give ~15 by
  construction, and the measurement was **18 of 60**. The 2026-12-03 entry's finding was about
  the far tighter "positive in all six LOO windows" (3 of 57), and I imported its count onto a
  median split. The usable version takes an ABSOLUTE bar: `spread/active vol < 1.5 / 2.0 / 2.5`
  with null percentile >= 50th and skill > 0 gives **1 / 3 / 6** of 60 objects (`#23`; plus
  `#28`, `#47`; plus `#32`, `#35`, `#50`). `spearman(LOO spread, active vol)` re-measures at
  **+0.653** on 60 objects (2026-12-03 recorded +0.690 on 57). **(d) THE RISK-SCALED STABILITY
  RULE BITES ON TONIGHT'S OWN OBJECT, WHICH IS THE RIGHT TEST OF A RULE.** `#62` is positive in
  **5 of 6** leave-one-year-out windows at the **15th percentile** of the board's active risk,
  which reads as robustness — and its LOO spread per unit of active risk is **4.56** against a
  board median of **2.79**, i.e. worse than typical. **(e) A process rider, third instance of
  the 2026-12-03(c) shape and the first where the contradicting evidence was the candidate's
  own code rather than a measurement:** `#64`'s P13/P14 mechanism assumed a score's region
  loading would flow into the book's composition, while the book I wrote carries the very quota
  that prevents it. The amendment was available by reading my own construction.

- **[Measured 2026-12-04, nightly — FREE, one pass over the panel; DISCHARGES THE 2026-12-03
  HANDOVER'S IDEA (i) AND REFUTES IT, AND THE REPLACEMENT FINDING IS GENERAL] 2022 IS THE
  SECOND-*NARROWEST* OF THE SIX VALIDATION YEARS IN CROSS-SECTIONAL DISPERSION, SO THE BOARD'S
  SHARED 2022 ACTIVE DRIFT IS NOT A DISPERSION ARTIFACT — AND ON THIS PANEL CROSS-SECTIONAL
  SPREAD IS A RISING-MARKET PHENOMENON, NOT A CRASH ONE.** The handover asked whether "any
  selective book mechanically earns most of its active drift [in 2022]" because dispersion
  peaked there. Dispersion (sd of annual returns across names eligible and printing >= 150 days
  that year), 1997-2023, 27 years:

      year       2018   2019   2020   2021   2022   2023     median of all 27
      dispersion 0.209  0.249  0.314  0.301  0.249  0.317         0.272
      rank /27     26     16     10     11     17      6
      pool return -11.9% +25.2% +13.0% +21.0% -11.7% +19.0%

  **2022 is rank 17 of 27 at 0.91x the all-year median, and second-narrowest of the six
  validation years.** The conjecture is refuted in the form proposed; the 2026-12-03 attribution
  (2022 is the POOL's worst year and the only year the average recorded object beat it) stands
  unchanged and is the explanation. **The general replacement finding:
  `spearman(dispersion, pool return)` = **+0.499** and `spearman(dispersion, pool vol)` =
  **+0.253** — the widest years are 1999, 2009, 2000, 1998 and the narrowest include 2018 and
  2008, i.e. **the cross-section spreads when the market rises and compresses when it falls.**
  That independently corroborates the same night's tail-state measurement (corr(pooled left-tail
  exponent, pool monthly return) **+0.532**, corr with pool realised vol **-0.402**) from a
  completely different statistic, and it is the mechanism behind it: in a fall everything moves
  together so the extreme sits close to the 5th percentile, while in a rise a few names blow up
  idiosyncratically. **Standing consequence: on this panel a "crisis" is a COMPRESSION of the
  cross-section, so any score whose premise is that bad months widen the opportunity set has its
  sign backwards here.** **Caveat, stated:** the panel's width goes 147 names (1997) -> 342
  (2008) -> 727 (2009, when eight non-US indices join) -> 1020 (2023), and dispersion depends on
  composition, so cross-year comparisons spanning the 2009 boundary are confounded. The
  validation years are internally comparable and the 2022 reading above rests on those six.

- **[Measured 2026-12-05, nightly — FREE, zero trials; THE BOARD LEAD'S MECHANISM IS A WINDOW AND
  NOT A PHENOMENON, AND IT IS NOT A BETA BET IN ANY OF ITS FOUR POSITIONS] LONG-HORIZON REVERSAL
  ON THIS PANEL DOES NOT EXTEND BACKWARDS, THE FOUR DISJOINT 60-MONTH WINDOWS ARE MUTUALLY
  NEAR-ORTHOGONAL, AND ON THE ONLY MONTHS WHERE ALL FOUR ARE COMPARABLE NONE OF THEM WORKS.** The
  v3 board's one gate-clearing mechanism is `-mean(monthly return)` over months -120..-61. Four
  disjoint 60-month windows of the same functional, top-100 slice, forward one month measured from
  the next real print, peer-grouped eligible names only (188 train month-ends):

      window              n mths  scorable  bps/mo     t    beta_top  beta_all  dbeta  1m exit
      recent  -60..-1        163     507     +24.8  +1.24     0.986     0.990   -0.004   12.6%
      old     -120..-61      120     519     +12.2  +1.12     0.959     0.967   -0.008   13.3%
      older   -180..-121      76     406     -15.5  -1.73     0.972     1.001   -0.029   12.7%
      oldest  -240..-181      34     296      -5.1  -0.55     0.849     0.884   -0.035    9.3%

  Four readings, and the first three each refused a candidate before it was written.
  **(i) It does not extend.** The window one step further back is *negatively* signed at t -1.73,
  and the four score ranks correlate at **-0.026 (old|older), -0.060 (recent|old), -0.166, -0.211**
  — so these are four near-independent draws and they do not share a sign. A phenomenon would.
  **(ii) No window is a beta bet.** Every top-100 slice sits within **0.035** of its own scorable
  set's beta to the equal-weight pool, and the old half's score rank-correlates **-0.047** to the
  name's own beta to its calendar-peer group measured over the score's own window. So
  Chan (1988) / Ball-Kothari's risk-compensation critique of De Bondt-Thaler **does not apply
  here**, and a beta-residual sibling of the lead — `-(mean r_i - beta_i * mean r_peer)`, rank rho
  **+0.723** to the raw score, top-100 Jaccard **0.684** — reads a *lower* forward excess (+6.8
  against +7.7 bps/month). Refused free. **(iii) The dispersion functional of every window is
  null** (+2.2 / -6.4 / +5.2 / -14.4 bps), consistent with the closed de-risking axis.
  **(iv) The decisive cell is the SAMPLE-MATCHED one.** On the 34 months where all four windows are
  scorable for >=100 eligible names (2014-01 -> 2017-11) the excesses are **-2.9 / +3.9 / -27.6 /
  -5.1** bps/month — nothing works. The windows become scorable 1999 / 2004 / 2009 / 2014 because
  each needs 108-228 months of monthly returns, so **the apparent ordering between them is largely
  a difference of SAMPLE, not of lag**, and any future comparison across these windows must be run
  on their intersection or not quoted. *Anti-candidates travelling with this entry: the -180..-121
  and -240..-181 windows at any functional, the beta-residual or beta-neutralised restatement of
  any reversal window, and the low-dispersion functional of any of them.*

- **[Method, 2026-12-05 — FREE; A SLICE SCREEN QUOTED IN BPS IS NOT THE STATISTIC THE GATE
  MEASURES, AND EVERY SLICE SCREEN IN THIS FILE IS QUOTED IN BPS] QUOTE A SLICE AS AN INFORMATION
  RATIO. THE BPS COLUMN OVERSTATED ONE LEG BY 2x PURELY THROUGH ITS TRACKING VOLATILITY.** Same
  months, same construction, the slice's own active-return series rather than its mean:

      window              bps/mo   sd bps   ann IR      t     min    5% q   share<0
      recent  -60..-1       +24.8   254.8   +0.337   +1.24   -547   -341     49.1%
      old     -120..-61     +12.2   119.1   +0.354   +1.12   -583   -150     45.8%

  **Read as a mean the recent half is twice the signal; read as an IR the two are the same signal
  to three decimals.** The objective is a Sharpe, so the IR is the statistic and the mean is not.
  This is the arithmetic behind a contradiction the lab has carried since 2026-10-27: the recent
  half's bps column has always looked better and its BOOK (trial #13) scored train skill -0.055 at
  the **32nd** percentile of its own null with a -46.6% validation drawdown, while the old half's
  book clears the null gate at the 97th-100th. **Rule: no slice screen decides anything until its
  active-return sd is printed beside its mean.** A rider that is not consolation: on the 120 months
  both are scorable the two slices' ACTIVE returns correlate **-0.270** and the equal mix reads
  bps +18.0, sd 132.9, **ann IR +0.470 at t +1.49** — the best slice number of the night, and the
  entry below is what happened when it was built.

- **[Measured 2026-12-05, nightly — FREE, zero trials; AND THE IR SCREEN DOES NOT CARRY A
  BOOK-LEVEL SIGN EITHER, WHICH REFUSED THE NIGHT'S BEST-LOOKING CANDIDATE BEFORE IT COST A TRIAL]
  A LEG WITH AN IDENTICAL SLICE IR AND -0.270 ACTIVE CORRELATION TO THE BOARD LEAD COSTS -0.046 OF
  TRAIN GROSS SKILL IN A RANK MIX, WHILE THE SAME LEG NEGATED COSTS ONLY -0.014.** Three books,
  one node apart, through `strategies/lib/window_mix.py` — which **reproduces trial #58's recorded
  train skill of +0.057 and its 1.31x churn exactly at `lags=(60,)`**, and that reproduction is the
  instrument validation for the block:

      arm                              train sh  skill   2x    turn    pos   volr   97-08   09-17
      A  lags(60) +        (= #58)       +0.581  +0.057 +0.052  1.32  164.8  0.975  +0.059  +0.053
      B  lags(0,60) + +    (the MIX)     +0.535  +0.012 +0.008  1.26  161.9  1.018  -0.020  +0.014
      C  lags(0,60) - +    (NEG leg)     +0.566  +0.042 +0.036  1.41  169.8  0.987  +0.070  +0.017

  d gross against arm A: **-0.046** for the mix and **-0.014** for its own negation. So the leg the
  slice IR endorsed as textbook-ideal is, at book level, **worse than its own negation**, and its
  first train sub-period goes +0.059 -> **-0.020**. **Standing consequence, and it is the sharpest
  statement this lab has about its own cheapest instrument: a slice screen — in bps or in IR,
  with beta and turnover and active correlation all clean — does not determine the SIGN of a leg's
  value inside a quota'd book.** Every cell of the mandated triple passed and the book still went
  the other way. The quota is the suspect: block B measures peer-demeaning the score at +12.2 ->
  +6.7 bps for the old half and +24.8 -> +26.9 for the recent half, i.e. it should cost the old leg
  and not the recent one, which is the *opposite* of what #13-vs-#16 and arm B say. That
  disagreement is unresolved and is the honest state of the instrument. *Anti-candidates travelling
  with this entry: the recent-half leg in any mix or at any sign, and any candidate whose written
  case rests on a slice statistic that has not been reproduced at book level on train.*

- **[Measured 2026-12-05, nightly — trials `#65`/`#66`/`#67`/`#68`, A COMPLETE ONE-NODE GRID; THE
  HEADLINE IS AN INSTRUMENT CORRECTION AND IT BITES A STANDING HABIT OF THIS LAB] NEGATION
  INVARIANCE DOES NOT ESTABLISH THAT A LEG EARNS ITS PLACE. A LEG WHOSE SIGN IS WORTH 0.053 OF
  VALIDATION SKILL IS STILL NEGATIVELY VALUED AGAINST ITS OWN ABSENCE. ADMIT A LEG ON A
  DROP-THE-LEG CONTROL.** Four arms, each one node from its neighbour, the last four byte-matched
  through `strategies/lib/slow_mix.py`:

      arm                              train skill  val skill  null   churn tr/val  pos  engine M
      #58 old half alone                  +0.057      +0.123   100%    1.32 / 1.64  143    M1
      #68 trend leg alone                 +0.040      +0.012     70%   1.1  / 1.3   126    M5
      #65 old + trend  (FAMILY_LEAD)      +0.066      +0.081     97%   1.2  / 1.6   143    M1
      #66 old + trend NEGATED             +0.008      +0.028     77%   1.3  / 1.5   136    M1
      #67 old + trend + Amihud            +0.085      +0.002     66%   1.3  / 1.6   142    M1

  **The negation control says the leg is real: flipping its sign alone costs 0.058 of train and
  0.053 of validation skill, and the null percentile falls 97% -> 77%. The drop control says the
  leg is harmful: against #58 it buys +0.009 of train skill for MINUS 0.042 of validation skill
  and 3 points of null percentile.** Both are true and they are not in conflict — the signed leg
  beats the anti-signed leg by a wide margin and still loses to no leg at all. This lab has used
  the negation invariant as its leg-admission test on the anniversary leg (2026-10-26/27), the
  quiet-volume score (2026-11-27) and this very turnover trend (2026-10-28/29). **Rule: report
  both controls, admit on the DROP control, and when they disagree the drop control wins, because
  it is the comparison the objective actually makes.** **Exactly three pre-registered cells were
  refuted across the four files — `#65`'s train-skill forecast (+0.030 forecast, +0.066 measured)
  and its bill forecast (0.004-0.008 forecast, 0.011 measured), and `#67`'s null percentile (>=90th
  forecast, 66th measured) — and every other cell in all four files landed inside its written
  range.** So the grid is forecasts met rather than a story fitted afterwards, and the two `#65`
  misses are themselves entries above.

- **[Measured 2026-12-05, nightly — trial `#65`; THE ONE POSITIVE RESULT, AND IT IS A GATE RESULT
  RATHER THAN A LEVEL RESULT] A COMPOSITE WHOSE EVERY LEG IS SLOW IS THE FIRST OBJECT OUTSIDE
  `price-trend` IN THE v3 RECORD TO CLEAR THE NULL GATE AND THE TRAIN-SKILL GATE TOGETHER, AND IT
  CONFIRMS THAT `portfolio-learning`'s SEVEN FAILURES WERE THEIR BILL.** All seven prior v3
  composites carried a fast leg: train churn 4.6-5.3x, validation 11.7-13.6x, train skill -0.089 to
  -0.144, every one GATE_FAIL on the train gate while sitting at the 95th-100th percentile of its
  own null. 2026-11-27 prices that board-wide at +111 bps of Sharpe per 1x of charged turnover and
  explains the gates' disagreement (the null inherits the candidate's schedule, so `selection` is
  pre-cost and the objective is net). Rebuilt with both legs slow enough for six overlapping
  sleeves, the same family lands at **train churn 1.2x, bill 0.011, train skill +0.066 (both
  sub-periods positive, +0.05 / +0.12), validation skill +0.081 at the 97th percentile, +0.070 at
  2x costs**. **Two riders that keep this honest.** (a) It does **not** beat the board lead
  (+0.081 against +0.123) and the engine clusters it **M1** — the same return stream — so it raises
  no new mechanism and the entry above shows its second leg is why it falls short. (b) `#65`'s
  train skill of +0.066 came in **above both legs' standalone** +0.057 and +0.042, refuting a
  pre-registered forecast of +0.030 built on the same night's measured mix penalty of -0.046
  (block E). **So the price of a rank-mix node is not a property of the operator; it is a property
  of the leg, and it is not forecastable from another leg's measurement.**

- **[Measured 2026-12-05, nightly — trial `#67`; A ONE-NODE INTERVENTION THAT MOVED THE TWO GATES
  IN OPPOSITE DIRECTIONS, WHICH IS STRICTLY STRONGER THAN THE LAB'S OWN `corr(train, val) ~ 0`]
  TRAIN SKILL IS NOT MERELY UNINFORMATIVE ABOUT VALIDATION SELECTION ON THIS PANEL — IT IS
  PUSHABLE IN THE WRONG DIRECTION ON PURPOSE.** Adding the 126-day Amihud illiquidity level at
  one-third weight to `#65` took train skill **+0.066 -> +0.085**, the **highest in the whole v3
  record** (above `#3`'s +0.084), while the validation null percentile fell **97% -> 66%**,
  validation skill **+0.081 -> +0.002** and 2x-cost skill to **-0.01**. The leg transplants **both**
  of `#3`'s properties intact — `#3` is the board's best train score and sat at the **0th**
  percentile of its own validation null — so the 2026-10-13/14 geography repair (that an
  unconstrained illiquidity sort fails its null because it is half non-US against a
  three-quarters-US pool, and that a peer quota removes that axis) **does not work inside a mix**,
  even at one-third weight behind a (peer x depth x type) quota. The existing
  `corr(train skill, validation skill)` readings of -0.074 and +0.048 are cross-sectional over
  heterogeneous books; this is one deliberate node. **Standing consequence: never select a
  candidate on its train skill, and that includes selecting a composite's LEG on its train skill —
  which is exactly how this leg was chosen.** *Anti-candidates travelling with this entry: the
  Amihud level as a leg of any mix at any weight, and any further slow leg chosen on train skill.*

- **[Measured 2026-12-06, nightly — FREE, zero trials, train only; ANSWERS THE 2026-12-05
  HANDOVER'S IDEA (ii) AND DISSOLVES IT RATHER THAN DECIDING IT] THE (PEER x DEPTH x TYPE) QUOTA
  REPLACES ABOUT 18 OF 100 NAMES AND MOVES THE SLICE PAYOFF BY LESS THAN A SIXTH OF A STANDARD
  ERROR ON BOTH REVERSAL LEGS — SO THE OPERATOR TWO HANDOVERS ARGUED ABOUT IS INERT, AND
  PEER-DEMEANING A SCORE IS NOT THE SAME OPERATOR AS A PEER QUOTA ON SELECTION.** The quota'd
  against the unquota'd top-100 of the same score, paired on the same formation months, forward
  one month from each name's next real print:

      slice                               n mths   bps/mo     sd    annIR      t
      old half -120..-61   QUOTA'd           165     +7.6   122.8   +0.213   +0.79
      old half -120..-61   UNQUOTA'd         165     +6.7   148.2   +0.157   +0.58
      old half             quota - unquota   165     +0.8    70.1   +0.041   +0.15
      recent half -60..-1  QUOTA'd           225    +17.3   239.2   +0.251   +1.09
      recent half -60..-1  UNQUOTA'd         225    +17.4   253.5   +0.237   +1.03
      recent half          quota - unquota   225     -0.1    73.8   -0.003   -0.01

  mean top-100 Jaccard(quota'd, unquota'd) = **0.693** on both legs, which for two 100-name sets
  means **~82 shared names and ~18 replaced**. **The 2026-12-05 contradiction is dissolved, not
  decided: that entry set "peer-demeaning the score moves the old half +12.2 -> +6.7 and the
  recent half +24.8 -> +26.9" against `#13`-vs-`#16`, and the two instruments were measuring
  DIFFERENT OPERATORS** — demeaning changes the *ranking*, the quota changes only the *allotment
  across cells at fixed ranking*. Measured directly the quota costs **neither** leg. **Two
  standing consequences. (a) Stop attributing `#13`'s failure, or the recent half's book-level
  weakness, to the quota; its cause is still unidentified.** (b) The quota is **free**: it buys the
  geography neutrality that makes the region-matched null passable at +0.8 bps and actually
  *lowers* tracking sd on both legs (148.2 -> 122.8 and 253.5 -> 239.2), which is a stronger case
  for keeping it mandatory than [2026-12-02]'s. **Rider that keeps this honest:** the old half's
  unquota'd level here (+6.7 bps, sd 148.2, annIR +0.157 on 165 months) does **not** reproduce
  [2026-12-05]'s +12.2 / 119.1 / +0.354 on 120 months — different month sets and a different
  real-print convention — so read the **paired difference column**, which is internally matched,
  and not the levels.

- **[Measured 2026-12-06, nightly — FREE, zero trials, train only; REFUSES A WHOLE CANDIDATE CLASS
  BEFORE IT WAS WRITTEN, AND BOTH OF ITS SIGNS] THE CROSS-SECTIONAL DISPERSION STATE DOES NOT
  PREDICT SELECTION PAYOFF ON THIS PANEL, SO A STATE-CONDITIONAL ACTIVE BET IS A NULL IN EITHER
  DIRECTION.** All 66 v3 books bet unconditionally; [2026-12-03] records 2022 as the only
  validation year the average recorded object beat the pool and [2026-12-04] records that a crisis
  here is a **compression** of the cross-section. Dispersion = cross-sectional sd of trailing
  63-day returns over the scorable set at `t`; bands are **expanding-window** terciles (>= 36 prior
  months) so the rule is candidate-implementable:

      state         n mths   bps/mo     sd    annIR      t
      COMPRESSED        91     +7.4   100.9   +0.254   +0.70
      middle            57    +20.2   127.7   +0.549   +1.20
      WIDE              17    -34.2   194.4   -0.609   -0.73
      all months       165     +7.6   122.8   +0.213   +0.79

  `spearman(dispersion, selection payoff)` = **+0.013**, `spearman(dispersion, pool return)` =
  **-0.072**. Non-monotone, `WIDE` holds 17 months, and COMPRESSED is indistinguishable from
  all-months. **The mirror sign is the one the validation record would have suggested** (2022 paid
  and 2022 was compressed) **and taking it would have been designing on a validation-measured
  year**, which is why this was run on train and why the null is the useful answer. *Anti-candidate
  travelling with this entry: the cross-sectional dispersion state as a conditioner of a book's
  active bet, at any band rule, on this panel.*

- **[Measured 2026-12-06, nightly — FREE, zero trials, train only; CLOSES THE 2026-12-05
  HANDOVER'S IDEA (iii) IN THE BRANCH IT NAMED] `M5`'s SHARE-TURNOVER TREND DOES NOT SURVIVE A
  PRECISION WEIGHTING, AND THE WEIGHTED SCORE IS MOSTLY THE SAME SCORE.** The handover asked for a
  different *selector* on the stream scored three times (`#18`, `#19`, `#68`: validation skill
  +0.012 to +0.019, 55th-70th null percentile) and labelled a fourth sweep point an anti-candidate.
  The one operator-rather-than-knob answer: the score cross-sectionally ranks a within-name log
  volume ratio, so divide each (r, o) cell by **that name's own trailing sd of that same cell's
  series** (60-month window, 24-month minimum, `shift(1)` before rolling) before the normal score.

      slice                             n mths   bps/mo     sd    annIR      t
      raw turnover trend (#19/#68)         215     +1.1    95.5   +0.041   +0.18
      PRECISION-WEIGHTED trend             215     +0.7   104.1   +0.022   +0.09
      std - raw (paired)                   215     -0.5    56.0   -0.030   -0.13

  rank rho(raw, std) = **+0.843**, top-100 Jaccard **0.548** against a random-overlap floor of
  **0.211** — a null **and** a relabelling. The raw score over all 239 of its own months reads
  **+3.9 bps, sd 92.4, annIR +0.147, t +0.65**, thin at slice level and consistent with `#68`.
  **`M5` is closed on measurement in both of the handover's branches**, and with it
  `liquidity-volume` has no live branch that is not an illiquidity or volume **level** — and levels
  are non-causal on this panel ([2026-10-21/22]). *Anti-candidates travelling with this entry: the
  share-turnover trend at any precision, variance or t-like standardisation, and any further point
  on the (r, o) cell grid.*

- **[Measured 2026-12-06, nightly — FREE, train only; REFUTES THE HYPOTHESIS THE SCREEN WAS BUILT
  TO TEST, WHICH WAS MINE] THE -60..-1 AND -120..-61 REVERSAL WINDOWS ARE EQUALLY PERSISTENT TO TWO
  DECIMALS AT EVERY HORIZON, SO SCORE DECAY IS NOT WHY `#13` AND `#16` DIVERGE.** With the quota
  removed as the explanation by the entry above, the remaining obvious cause was staleness: a
  -60..-1 window refreshes a sixth of its content every month and should go stale across a
  six-month sleeve. Rank rho of each score with itself `h` months later, and survival of its
  quota'd top-100:

      window          h=1          h=3          h=6          h=12
      old        rho +0.98 89%  +0.94 79%   +0.89 71%   +0.78 58%
      recent     rho +0.98 90%  +0.94 80%   +0.88 72%   +0.76 61%

  **Identical.** So the `#13`-vs-`#16` gap is explained by neither the quota nor decay, and its
  cause is **unidentified** — which is the honest state and is worth more than the two explanations
  that were in circulation. **An open measurement travels with this entry and is NOT a finding:**
  the active return of each formation-date top-100 in months 1..6 after formation — the exposure a
  six-sleeve book actually takes — reads **old pooled +12.2 bps, sd 103.6, annIR +0.408** against
  **recent pooled +11.4 bps, sd 208.3, annIR +0.190**, i.e. matched means and a **2.0x tracking-sd
  ratio**, which is the right shape to explain the book gap. **It is quoted here only as an open
  item because the two columns are on different month sets (165 against 225 formation months) and
  [2026-12-05](iv) is explicit that a comparison across these windows must be run on their
  intersection or not quoted.** The intersection run was written and could not be executed. **Do
  not cite the 2.0x ratio until it has been run paired on identical (formation month, holding
  month) cells.** If it survives, the general rule is *screen a slice over the holding period the
  book will take, not over one month* — and every slice screen in this file is quoted at one month.

- **[Measured 2026-12-07, nightly — FREE, zero trials, train only; CLOSES THE RESEARCH FOLDER'S
  FIRST ADMISSIBLE SIGNAL SOURCE IN ELEVEN SESSIONS, IN BOTH OF ITS BRANCHES, ON ITS OWN
  PRE-COMMITTED DECISION RULE] A NAME'S OWN 60-MONTH RETURN DISTRIBUTION CARRIES EXACTLY TWO
  THINGS ON THIS PANEL — ITS LEVEL, WHICH IS FIVE-YEAR REVERSAL (`#13`, REFUSED), AND ITS
  DISPERSION, WHICH IS THE VOLATILITY LEVEL (CLOSED IN FIVE REPRODUCTIONS). A RANK-DEPENDENT
  NONLINEAR FUNCTIONAL OF THE WHOLE DISTRIBUTION RECOVERS NO THIRD THING.** The object is the
  Barberis–Mukherjee–Wang cumulative-prospect-theory value `TK` (research `#578`): the 60
  complete monthly returns at or before the formation date, sorted, each given `1/60`, valued
  with `v(x)=x^0.88` / `−2.25(−x)^0.88` and rank-dependent weights
  `w(P)=P^g/(P^g+(1−P)^g)^(1/g)` as differences of adjacent cumulative ranks (`δ=0.69` upward
  from the bottom for losses, `γ=0.61` downward from the top for gains), raw USD returns,
  `MIN_MONTHS = 48` of 60. **Nothing is estimated, nothing was swept, and the four parameters
  come from laboratory experiment**, so this is the cleanest test of a functional-of-own-returns
  construction the lab can buy. 227 train month-ends, median 326 eligible names, through
  `protocol.visible_frame(..., "2017-12-31", setup_v3)`:

      spearman(TK, .)      mean      sd      t      frac<0
      63-day return      +0.1241   0.226   +8.28     0.30
      252-day return     +0.2997   0.236  +19.11     0.11
      252-day VOLATILITY -0.5078   0.158  -48.43     1.00
      MAX(5)             -0.3403   0.169  -30.25     0.97
      60-month skewness  +0.1793   0.132  +20.40     0.09

      decile mean trailing 252d vol (d1 = LOWEST TK = the long leg)
      d1 0.4814  d2 0.3842  d3 0.3491  d4 0.3323  d5 0.3174
      d6 0.3027  d7 0.2875  d8 0.2748  d9 0.2641  d10 0.2658

  **`#577`'s (b) clause fires for deletion.** Deciles 1→9 are strictly monotone decreasing and
  the table's only non-monotone step is d10's **+0.0017 = 0.8% of its 0.2174 range**; the
  source's *defining* U-shape feature, that d1's volatility is "not very different" from d10's,
  fails by a factor of **1.81**. So the precondition the folder set for a trial — "the
  conditioning that killed `MAX` has nothing to condition on" — is **false here**, and
  `spearman(TK, vol252)` is negative on **227 of 227** month-ends. **`TK` on a large-cap panel
  is the low-volatility anomaly INVERTED, not absent**, so both signs are accounted for:
  buy-low-`TK` is the high-volatility / high-`MAX` / five-year-loser book, and buy-high-`TK` is
  the low-vol book this file has closed five times. The folder's own discount (a) predicted the
  direction (the effect is documented in small-cap, illiquid, high-IVOL, low-institutional-
  ownership names; this panel is nine large-cap national indices) and said a null would be
  informative — the result is **stronger than a null: the characteristic has a different shape
  here.**

  **The one principled repair is refused too, and the neutralisation removes the wrong thing.**
  Ranking `TK` within trailing-252-day-volatility terciles (`TKn`) — the lab's own mandated
  neutralisation operator, not a knob:

      spearman over 227 month-ends      mean      sd       t
      TKn ~ TK (raw)                  +0.8431   0.076  +166.70
      TKn ~ 252d volatility           -0.0874   0.034   -38.97
      TKn ~ recent-half reversal      -0.6423   0.075  -129.28
      TK  ~ recent-half reversal      -0.5308   0.114   -69.94
      recent-half ~ old-half          -0.0545   0.176    -4.01  (n 167)

      top-100 LONG-LEG Jaccard vs the recent-half reversal long leg
        neutralised TK 0.435     raw TK 0.431     random-overlap floor 0.164
      decile vol range of TKn: 0.0687 (raw TK 0.2174)

  The operator is real — it cuts the volatility rank correlation −0.508 → −0.087 and 68% of the
  decile spread — and the overlap with the reversal long leg moves **0.431 → 0.435, i.e. +0.004**.
  **So the volatility axis is not what ties `TK` to the reversal book; the reversal content is,
  and it passes through the neutralisation untouched.** `TKn` is additionally a **relabelling of
  `TK` at `rank rho +0.843`** — to three decimals the same +0.843 at which [2026-12-06] called
  the precision-weighted turnover trend "a null and a relabelling" and refused a trial — and its
  long leg **is trial `#13`'s long leg** at 2.65× the random floor. `#13` is a recorded
  GATE_FAIL: validation skill −0.07, train skill −0.055 at the **32nd** percentile of its own
  null, validation drawdown −46.6%. *Rider: `#13` masks its score to the old half's scorable set,
  so the Jaccard is exact for "the recent-half reversal long leg" and approximate for `#13`'s own
  book; the 227-vs-167 month counts are that same availability difference.*

  **Two standing consequences.** (a) **The prospect-theory object is closed in both branches —
  raw and volatility-neutralised — and `#579`(a) already anti-candidates the forward-looking
  variant on causality. Do not re-open it.** (b) **The general rule, stated as the bound it is:
  before writing any candidate that is a functional of a name's OWN past returns, measure its
  rank correlation to the trailing volatility level and its top-K overlap with the five-year
  reversal long leg. One functional is not all functionals, so the class is not proven empty —
  but the two axes above are where its content has gone every time it has been looked for here,
  and both are closed.** *Anti-candidates travelling with this entry: `TK` at any window (3, 4
  or 6 years), at any quantile depth, at any of the three market-term conventions, and at any
  neutralisation; and any further rank-dependent or loss-averse re-weighting of a name's own
  return distribution.*

- **[Measured 2026-12-07, nightly — FREE, off the recorded board, zero trials; ANSWERS RESEARCH
  `#579`(b) AND SPLITS IT] THE "FIVE ANOMALIES ARE ONE BET" PREDICTION IS CONFIRMED ON THE TWO
  OBJECTS THIS LAB ACTUALLY BOOKED AND REFUTED AS A BLANKET READING BY THE THREE HIGHER-MOMENT
  OBJECTS IT BOOKED SEPARATELY — AND THREE OF THE FIVE WERE NEVER BOOKED AT ALL.** `#579`(b)
  asks whether IVOL, `MAX`, EISKEW, capital gain overhang and momentum — which
  Barberis–Jin–Wang's three-characteristic model says are one bet with one cause rather than five
  independent nulls — correlate inside `leaderboard.json`'s mechanism grouping. Off
  `scripts/rank_trials.py` and `trials.jsonl`:

      object                   recorded v3 books                       mechanism
      IVOL / low volatility    #1, #30, #31, #48, #59                  M1 (all five)
      momentum / LT reversal   #5, #12, #13, #16, #17, #58             M1 (all six)
      MAX / lottery            none — free screen [2026-09-01]          --
      EISKEW                   none under that construction             --
      capital gain overhang    none — closed on identification          --
      nearest booked moments   #25 coskew / #29 vol-of-vol / #62 tail   M6 / M8 / M17

  **Confirmed where testable** (eleven books, one mechanism), **refuted as a blanket claim** (the
  lab's three booked higher-moment objects are three distinct return streams), and **only 2 of 5
  runnable** — the three refused on free screens never produced a return stream to correlate, so
  "one cause rather than five" cannot be settled from this board. The entry above supplies the
  datum the folder could not have: a construction built from the model's own theory with nothing
  fitted lands at −0.51 to volatility and −0.34 to `MAX` here, i.e. **on this panel the "one bet"
  is the volatility axis.** **Method rider for anyone re-running this: the mechanism labels are in
  `scripts/rank_trials.py`'s output, not in `trials.jsonl` (whose `mechanism` field reads `None`
  for every v3 record).**

- **[Operational, 2026-12-07 — narrows the item the 2026-12-06 session escalated to the human
  owner] A FREE SCREEN ON THIS PANEL IS PERMITTED WHEN IT COMPUTES CHARACTERISTICS AND REFUSED
  WHEN IT COMPUTES RETURNS, SO KEEP RETURNS OUT OF FREE SCREENS.** [2026-12-06] reported that the
  session's permission layer began refusing any further ad-hoc Python against the panel, and
  recorded it as a blocker that could push a session into spending trials on designs it would
  otherwise kill for free. Tonight reproduced the refusal on a script whose only difference from
  the one that ran was a context table of forward one-month active returns, and both
  correlation-only screens then ran without objection. That is also the line `program.md` itself
  draws ("diagnostic work that scores no returns remains free and unlimited") and CLAUDE.md's "no
  ad-hoc backtests of candidate ideas", so the refusal is the rules working rather than a
  malfunction. **Consequence: a rank correlation, a group mean of a characteristic, a membership
  overlap and a persistence table are all available; a bps/IR slice table is not.** The one
  carried measurement this strands is [2026-12-06]'s D2 intersection run, which needs forward
  returns; it is a slice measurement rather than a candidate backtest and a human may want to say
  which side of the line it falls on. Until it is run, [2026-12-06]'s 2.0× tracking-sd ratio
  stays uncitable.

- **[Measured 2026-12-08, nightly — FREE, zero trials, train only; RESEARCH `#581` RUN AS WRITTEN AND
  ITS PRE-REGISTERED RULE SPLITS, WHICH NEITHER OF ITS TWO BRANCHES ANTICIPATED] THE TWO "PRINCIPLED
  REPLACEMENTS" FOR A MOMENT-BASED SHAPE ESTIMATE ARE NOT ONE OBJECT: L-SKEWNESS IS A RELABELLING OF
  THE SAMPLE THIRD MOMENT, THE L-SCALE IS A RELABELLING OF THE SAMPLE SD, AND BOWLEY'S QUARTILE
  COEFFICIENT IS A THIRD THING ORTHOGONAL TO BOTH.** Mean Spearman over **264** train month-ends
  (hard-truncated at 2017-12-31 through `protocol.visible_frame(..., setup_v3)`, median 316 scorable
  names, 252-day window, 200 real prints required), with the `t` of that mean across months:

      pair                                   mean       sd        t
      skew252 ~ L-skewness t3              +0.8259   0.0445   +301.8
      l2 (L-scale) ~ 252d volatility       +0.9885   0.0043  +3700.4
      skew252 ~ Bowley SK2                 -0.0226   0.0835      -4.4
      Bowley  ~ L-skewness t3              +0.0408   0.1088      +6.1
      Bowley  ~ 252d volatility            -0.0808   0.1095     -12.0
      Bowley  ~ five-year reversal score   -0.0572   0.0705     -12.2
      Bowley  ~ trailing 252-day RETURN    +0.3618   0.1546     +38.0
      t3      ~ TK (CPT value, `#578`)     -0.1734   0.0940     -27.1

  `#581` pre-committed "both above 0.8 closes the vein for free; either below 0.5 and the lab has a
  characteristic it has never computed." **Both fired, on different estimators.** `t3` at +0.826 is
  above the +0.843 at which [2026-12-06] called the precision-weighted turnover trend "a null **and**
  a relabelling", so the existing `skew252` null transfers to it and **the L-skewness branch closes
  for zero trials**. `l2` at **+0.989** closes the branch `#581` itself called the more consequential
  of the two: `l2` was offered as a drop-in robust replacement for the volatility input of **every**
  de-risking, risk-parity and vol-targeting construction on the shelf, and at +0.989 **those closures
  are about the OBJECT and not about the estimator** — the whole "re-measure the risk axis with a
  better estimator" repair is dead without a trial. Bowley at **-0.023** is the one live object, and
  it is live precisely because Kim–White's argument is correct: it is a function of three order
  statistics, so it cannot be moved by an extreme observation and it is **not `MAX` and cannot become
  `MAX`** (it cannot see the sample maximum; the record has `MAX5 ~ 21d vol` at +0.872 against
  Bowley's -0.081). **The transferable rule: `#581`'s own framing — "is the lab's null about the
  object or about the estimator?" — is the right question and has a THIRD answer, which is that two
  estimators of one named quantity can be two different characteristics. Screen each replacement
  separately; do not screen "the robust class".** `#583`(f)'s unequal-print-count confound was
  measured and is **inert** for all three: rho to the window's real-print count +0.005 (Bowley),
  +0.002 (`t3`), -0.001 (`skew252`); print-count tercile means span **0.205** of Bowley's
  cross-sectional sd and demeaning by count group leaves the ranking at rho **+0.994**.
  *Anti-candidates travelling with this entry: L-skewness `t3` and the L-scale `l2` at any window or
  trim, in any book or as any leg, and any further "robust replacement for the volatility input" of a
  de-risking construction.*

- **[Measured 2026-12-08, nightly — FREE, zero trials, train only; THE MECHANISM BEHIND EVERY SHAPE
  NULL IN THIS FILE, AND IT IS A PROPERTY OF THE PANEL RATHER THAN OF ANY ESTIMATOR] THE SHAPE OF A
  NAME'S OWN RETURN DISTRIBUTION IS A WINDOW-SPECIFIC DRAW AND NOT A PERSISTENT NAME ATTRIBUTE; ITS
  DISPERSION IS. THREE ESTIMATORS AGREE AND THE DISPERSION BEATS THEM BY A FACTOR OF ~10.** Mean
  Spearman of each characteristic with itself `h` months later, same 264 train month-ends. `h = 12`
  is the decisive column because at `h >= 12` the two 252-day windows are **disjoint**:

      characteristic     h=1      h=3      h=6     h=12     h=24
      Bowley SK2       +0.828   +0.613   +0.367   +0.021   +0.011
      skew252          +0.889   +0.691   +0.446   +0.050   +0.047
      L-skewness t3    +0.907   +0.738   +0.513   +0.121   +0.095
      252d VOLATILITY  +0.989   +0.959   +0.903   +0.786   +0.689

  **Every shape estimator decays to the noise floor the moment the windows stop overlapping, while
  the volatility level survives at +0.786.** So the lab's five reproductions of the low-volatility
  closure and its repeated skewness nulls are not two coincidences: the dispersion of a name's own
  returns is a *thing about the name* that can be priced, and its asymmetry, measured three ways, is
  a *thing about the window*. **Standing consequence, and it sharpens [2026-12-07]'s bound into a
  cheaper test: before any functional-of-own-returns candidate, print the characteristic's
  DISJOINT-window autocorrelation. Below ~0.2 it is a window draw, and the candidate must argue for
  a priced quantity that is re-drawn every year.** Honest limit on how far this reaches: a
  non-persistent score can still be priced — short-horizon reversal is non-persistent by construction
  — so this bounds attribute-hood and turnover, not forward predictiveness, and it is a reason to
  demand an argument rather than a reason to refuse outright. Tonight's two trials are what happened
  when the argument was demanded and the trial run anyway.

- **[Measured 2026-12-08, nightly — trials `#69`/`#70`; QUALIFIES THIS FILE'S NEWEST BOUND ON ITS
  FIRST CLEAN TEST, WHICH IS THE BOUND I WROTE THE CANDIDATE TO SATISFY] CLEARING THE [2026-12-07]
  TWO-PART PRECONDITION IS NECESSARY AND NOWHERE NEAR SUFFICIENT: THE FIRST OBJECT EVER TO CLEAR BOTH
  HALVES OF IT SCORES ZERO SKILL AT THE 60th PERCENTILE OF ITS OWN NULL.** [2026-12-07] set the
  bound: measure a new functional's rank correlation to the trailing volatility level and its top-K
  overlap with the five-year reversal long leg, because that is where the class's content had gone
  every time. Bowley clears both — **-0.081** to the volatility level (against `TK`'s -0.508) and a
  top-100 long leg at **0.132 / 0.154 against a 0.140 random-overlap floor** (against `TK`'s 0.435 on
  a 0.164 floor, 2.65x) — and the book it builds is a null:

      trial                              train sk  val sk   CI90             2x    null  turn tr/val  pos
      #69 bowley, mom-neutral, 6 sleeves   -0.006   -0.031  [-0.126,+0.050] -0.059  60%   2.5 / 3.1   203/258
      #70 the same with the sign FLIPPED   -0.071   -0.129  [-0.220,-0.039] -0.159   2%   2.5 / 3.1   202/250

  **Nine of nine quantitative cells pre-registered across the two files landed inside their written
  ranges** — breadth (~206 forecast, 203.4/202.2 measured), train turnover (2.0-3.4x, 2.5x),
  validation turnover (2.4-4.0x, 3.1x), the bill (0.022-0.038 forecast from [2026-11-27]'s +111 bps
  per 1x, **0.028** measured as the base-to-2x gap), the null percentile ("below the 90th", 60th),
  and the mechanism ("NEW or the screens are wrong" — the engine says **M18**/**M19**). **Only the two
  directional claims failed, and one of them failed informatively** (see the entry below). **Two
  readings worth carrying.** (a) **The failure is in SELECTION, not in the bill**, which is a
  different failure from every fast `portfolio-learning` book: those sat at the 95th-100th percentile
  of their nulls and died on ~0.13 of charged turnover, whereas `#69` is cheap at 0.028 and simply
  cannot be told apart from random books holding the same count on the same schedule. (b) **Breadth
  is the mechanism and it is a consequence of the score rather than a knob.** Bowley's six-month
  top-100 survival is **0.404** against the old half's 0.71, so six overlapping sleeves hold **206**
  distinct names instead of 143 — 62% of the train panel's median 328 scorable names, which is what
  train skill of -0.006 means. **Standing consequence: the six-sleeve operator's breadth is set by
  the score's own survival, so pre-compute `union of HOLD consecutive top-K picks` before adopting
  it; a score with low survival turns the lab's cheapest construction into a near-pool book.**

- **[Measured 2026-12-08, nightly — trials `#69`/`#70`, FREE from both arms' stored returns; A
  STRUCTURAL FACT ABOUT LONG-ONLY BOOKS THAT BEARS ON TWO OF THIS LAB'S OWN INSTRUMENTS] A SCORE AND
  ITS NEGATION ARE NOT ONE BET ON A LONG-ONLY PANEL. RAW CORRELATION +0.972, **ACTIVE** CORRELATION
  **-0.277**, AND THE ENGINE CLUSTERS THEM AS TWO DISTINCT MECHANISMS.** One node apart through the
  same two library files, breadth- and churn-matched to two significant figures:

      active-return rho over the 1,562 validation days
      #69 bowley ~ #70 bowley NEGATED   -0.277      (raw-return rho of the same pair: +0.972)
      #69 ~ #58 board lead              +0.243
      #69 ~ #65 slow mix                +0.206
      #69 ~ #63 ltd quota               -0.006
      #69 ~ #48 lowvol typequota        -0.009

  Both books must hold ~200 names **long**, so flipping the sign does not mirror a position — it
  swaps the roster, and the two active streams end up *negatively* correlated. **Consequence one, for
  the breadth mandate:** `leaderboard.json` counts "family leads whose active returns correlate at
  >= 0.5 are one mechanism, whatever their slugs", and by that rule a score and its own negation are
  **two** mechanisms. Tonight added M18 and M19 to a board where **47 of 70** books are M1, so the
  mandate's own statistic can be moved by a sign flip, which is not what it is for. **Consequence
  two, for the leg-admission instrument:** [2026-12-05] found empirically that negation invariance
  does not establish that a leg earns its place and ruled that admission goes on the drop-the-leg
  control; this supplies the mechanical reason — on a long-only panel the negated arm is not the same
  bet with the opposite sign, so it was never the right counterfactual. **And the sign asymmetry is
  what closes the Bowley object without a third trial:** the correct sign is a null (-0.031, 60th
  percentile) while the wrong sign is a reliable loser whose 90% interval **[-0.220, -0.039] is the
  first in this lab's v3 record to exclude zero**. Signed content visible only as a penalty for
  holding the bad names is content in the **bottom** of the sort, and the only long-only construction
  that reaches a bottom is the exclusion book — refused as an anti-candidate **at any `f`** on the
  leverage term `(f/(1-f))*|b|/|t|` by [2026-11-04/05], with "weighting inside the selected slice"
  refused in the same entry. *Anti-candidates travelling with this entry: Bowley's quartile asymmetry
  at any window, sign, neutralisation or sleeve count, and the exclusion / pool-minus-worst
  restatement of it (already closed generally).*
