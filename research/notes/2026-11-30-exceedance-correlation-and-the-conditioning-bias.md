---
title: "Asymmetric Correlations of Equity Portfolios"
authors: Ang, Chen
year: 2002
venue: Journal of Financial Economics 63(3), 443–494 — Tier 1 (peer-reviewed)
url: https://doi.org/10.1016/S0304-405X(02)00068-5 — read in full from the authors' Columbia Business School copy, https://business.columbia.edu/sites/default/files-efs/pubfiles/1516/corr.pdf
citations: 1205 (Crossref `is-referenced-by-count`, DOI:10.1016/S0304-405X(02)00068-5, checked 2026-11-30); 1614 (Semantic Scholar DOI endpoint, same DOI, checked 2026-11-30). OpenAlex not consulted (budget reserved).
sample_period: 1963-07-01 to 1998-12-31 (CRSP daily, aggregated to weekly for the main analysis; monthly as a robustness frequency)
markets: US equities (CRSP/COMPUSTAT), 43 value-weighted portfolios sorted on industry, size, book-to-market, momentum, past beta, co-skewness and leverage, each against the CRSP value-weighted market
tier: A
validation_overlap: false
published_post_2018: false
---

Read **in full** (181 KB of clean text from `pdftotext -layout`, 750 instances of `" the "`,
title line verified). Admitted for the [2026-11-29] aim on a different footing from the other
two sources in tonight's cluster: it is the **only** source found whose statistic is
sign-conditioned on *both* legs and which nonetheless applies and reports the effect of a
non-synchronous-trading correction. It satisfies criteria (i)–(iii) of the aim but **fails (iv)**
— it is a single-market paper. That is stated in the note and in the coverage log rather than
smoothed over.

**Vocabulary gap this fills.** The mandated pre-download grep over all 336 prior notes:
`exceedance correlation` **0**, `fair.value pric` **0**, `pseudo.clos` **0**, `Fowler` **0**,
`Lo and MacKinlay` / `Lo-MacKinlay` **0** as phrases (the Lo–MacKinlay note names them with an
en dash). Nonzero hits resolved per the standing rule: `Scholes` **8** (six are
Black–Jensen–Scholes or the Scholes substitution-demand argument; two are genuine
Scholes–Williams references, in the weight-constraints and mean-return-computation notes),
`Dimson` **5** (all the lagged-regression correction, in notes that use it rather than treat
it), `synchroni` **3**, `session.align` **1**, `stale pric` **2**, `time zone` **11**.

## Mechanism

Two distinct objects, and the paper's value here is that it keeps them apart.

**Object 1 — the statistic.** The *exceedance correlation* at level `ϑ` (due to Longin–Solnik,
given a distribution-specific treatment here) is the correlation of a pair computed on the
subsample where **both** legs exceed `ϑ` standard deviations in the same direction:

    ρ̄(ϑ) = corr( x, y | x > ϑ, y > ϑ )   for ϑ ≥ 0
    ρ̄(ϑ) = corr( x, y | x < ϑ, y < ϑ )   for ϑ ≤ 0

with `x`, `y` standardized. At `ϑ = 0` both branches are computed separately: under any
symmetric distribution they coincide in population, and their divergence in sample is the
asymmetry. This is the same family of object as a signed semibeta — a second moment restricted
to a sign-defined quadrant — reached from the correlation side rather than the covariation side.

**Object 2 — the conditioning bias, which is the paper's most transferable result and the
reason it earns a note here.** Under **bivariate normality with no asymmetry at all**,
`ρ̄(ϑ)` is not flat. It is **tent-shaped**: it rises to a peak near `ϑ = 0` and falls to zero as
`|ϑ| → ∞`, for every unconditional `ρ`, because the quadrant `(ϑ, ϑ)` is pushed into a region
where the bivariate normal is flat. The authors' statement is blunt and is the rule to carry:
*"comparing correlations conditional on high or low absolute returns cannot be done without
taking into account the conditioning bias."*

So **a raw conditional comovement number is uninterpretable on its own**. Any claim about a
sign-conditioned second moment is a claim about the *difference between the measured value and
the value a null distribution would produce at the same conditioning level*, and the two differ
systematically even when nothing asymmetric is going on. The economic content is in the residual
only.

**The economic story the paper settles.** Measured against the Gaussian null, correlations with
the market are substantially higher on the downside than the upside, the gap widens for more
extreme downside conditioning, and the effect is **not** skewness or co-skewness re-labelled —
they report that correlation asymmetry is *"fundamentally different"* from those, and the
cross-sectional pattern of asymmetry does not track the cross-sectional pattern of co-skewness.

## Construction recipe

**The statistic.** Standardize both series. Fix a grid of exceedance levels; theirs is
`θ = [−1.5, −1.0, −0.5, 0.0, 0.0, +0.5, +1.0, +1.5]` with the zero repeated so that the
down-quadrant and up-quadrant versions at `ϑ = 0` are both present. For each level, select
`{(x,y) : x > ϑ and y > ϑ}` (upside) or `{(x,y) : x < ϑ and y < ϑ}` (downside) and take the
subsample correlation.

**The test statistic.** Let `ρ̄(θ)` be the vector of sample exceedance correlations and
`ρ̆(θ, φ)` the vector a candidate null distribution `ξ(φ)` implies at the same levels. Then

    H = [ Σ_i w(ϑ_i) · ( ρ̆(ϑ_i, φ) − ρ̄(ϑ_i) )² ]^{1/2}  =  [ (ρ̄ − ρ̆)' Ω^{-1} (ρ̄ − ρ̆) ]^{1/2}

with `Ω` diagonal holding `w(ϑ_i)^{-1}` and `Σ_i w(ϑ_i) = 1`. `H` is in correlation units: an
`H` of 0.116 means the data's exceedance correlations sit on average 11.6 percentage points away
from what the null implies. Split the grid to get `H⁻` (negative levels) and `H⁺` (positive
levels); the identity `H² = (H⁺)² + (H⁻)²` holds, so `H` is a non-linear average of the two
sides and the **two sides are separately reportable**, which is the comparison that carries the
asymmetry.

**Three construction choices they make and defend, each of which the lab would face.**

1. **Weights.** They consider three: inverse null-variance, proportional to the number of
   observations in each exceedance subsample, and equal. Equal weighting always produces the
   largest `H`, because the sparsest and noisiest cells are at `|ϑ| = 1.0, 1.5` and that is
   exactly where data and null diverge most — so **equal weighting loads the statistic onto its
   least reliable cells.** They settle on weights **proportional to the cell count**, and the
   conclusions are reported robust to the choice. The efficient GMM-style weighting is derived
   and then deliberately *not* used.
2. **For a null with closed-form exceedance correlations, use it.** Under bivariate normality
   `ρ̆(θ, φ)` has a closed form (their Appendix B), so the null side needs no simulation; other
   nulls (GARCH, jump, regime-switching) are evaluated by their implied `ρ̆` too.
3. **Sort portfolios cross-sectionally rather than conditioning harder.** Tail cells are thin by
   construction, so to study *what* drives asymmetry they keep the full time series and vary the
   **cross-sectional sort** instead of the conditioning level. This is the move that makes a
   tail statistic estimable at all, and it is directly reusable.

## Robustness evidence (qualitative only)

- Tier 1, ~1,200–1,600 citations, authors with the defining track record on this statistic.
- The rejection of the Gaussian null holds **at daily, weekly and monthly frequencies** and for
  every one of the three weighting choices (shown on the size-sorted portfolios), and at weekly
  frequency the overall `H` rejects for **all 43** portfolios. The two sides are very unequal:
  every `H⁻` rejects at the 1% level, while only **nine of 43** `H⁺` statistics reject at 5%, and
  the average downside discrepancy is roughly **four times** the average upside one.
- **The non-synchronous-trading treatment, which is why this note is in tonight's cluster.**
  They address it four ways and report the direction of each:
  - **Frequency choice as the fix.** They work at weekly frequency as *"the best trade-off to
    avoid the market microstructure biases at daily frequencies"*, and use the agreement between
    weekly and monthly *unconditional* correlations with the market as the diagnostic that the
    sampling instant is not driving the estimates.
  - **Value weighting**, explicitly to avoid loading the estimate on small illiquid names.
  - **Monthly portfolio rebalancing**, to damp bid-ask bounce.
  - **A corrected conditioning variable.** When they re-run the beta sort using
    **Scholes–Williams (1977)** betas instead of OLS betas, they report *"slightly lower H
    statistics, but the qualitative results were unchanged."* **Direction: correcting for
    non-synchronicity makes the measured asymmetry smaller, by a little.** That is the one
    directional statement this folder now holds about what a non-synchronicity correction does
    to a sign-conditioned comovement statistic, and its sign is the intuitive one.
- **The single most important result for tonight's question, and it is a by-product of theirs.**
  Their Empirical Fact 2: *"The magnitude of the correlation asymmetries is unrelated to the
  horizon"* — flat across daily, weekly and monthly sampling, with no discernible pattern. Put
  that next to Lo–MacKinlay's time-aggregation proposition, already in this folder: a
  non-synchronicity-induced moment distortion is **bounded in `q` while the signal term grows
  linearly in `q`**, so the contamination share falls like `1/q`. **A statistic whose magnitude
  is flat in the sampling horizon cannot be mostly a sampling-instant artifact.** Horizon
  invariance is therefore a free, assumption-light falsification test — and the authors'
  own result is that their statistic passes it.
- **Single market.** US only, and the paper's own cross-sectional findings include that
  asymmetry rises as size falls, which is the direction a staleness artifact would also predict;
  the four treatments above are what separate the two, and they are checks rather than a
  structural model. A multi-market replication of the horizon-invariance result is not in hand.

## Implementability here

**A diagnostic and two reading rules. No candidate.**

**1. The horizon-invariance screen — the cheapest thing in tonight's cluster and the one to run
first.** For the signed-covariation object of `#543`–`#546`: recompute the concordant/discordant
split, and the `β^N − β^P` cross-sectional spread, at `q = 1, 5, 10, 21` day sampling on the
train split, and read the **trend**, not the level. Lo–MacKinlay's `1/q` rate says a
session-offset artifact must decay at a known speed; Ang–Chen's Fact 2 says a real asymmetry
need not decay at all. **Flat in `q` ⇒ `#546`(c) is largely discharged without building a
synchronized panel. Falling like `1/q` ⇒ the object is the session geometry and the candidate
should not be written.** This is strictly cheaper than the synchronization measurement owed by
`notes/2026-11-30-synchronizing-daily-closes-across-time-zones.md`, subsumes part of it, and
should precede it. It is a groupby, scores no returns, and reads no holdout.

**2. Reading rule: a sign-conditioned second moment must be read against its own null, and the
null is not flat.** This is the same quantifier error the folder has caught twice before —
`#325`'s anytime-valid MCS and `#333`'s `sup_n FDX` — in a new place. `#543`'s affinity screen
compares `β` with each of the four semibetas and `β^N − β^P` against realized `ρ`; **every one
of those comparisons needs the value a no-asymmetry null would produce at the same conditioning
level**, because the Gaussian benchmark for a both-legs-conditioned correlation is tent-shaped
in the conditioning depth and is *not* the unconditional `ρ`. Without that, a measured
down-versus-up gap is partly the conditioning bias. The closed form exists (their Appendix B)
and a within-date permutation null — the lab's standing placebo, which has killed at least two
imported statistics — is the cheaper substitute.

**3. Reading rule: equal weighting across conditioning levels loads a tail statistic onto its
thinnest cells.** If the lab builds any multi-threshold conditional statistic, weight by cell
count, not equally. The authors measure the difference and it runs in the direction that
flatters the finding.

**4. What *not* to do with this.** Do not import the cross-sectional facts (asymmetry rises as
size falls, falls as beta rises, is unrelated to leverage) as candidate signals. They are
single-market, measured on 1960s–1990s CRSP portfolios, and the folder's own
`2026-11-29-downside-beta-around-the-world-and-the-us-exception.md` records a multi-market
refutation of the parent downside-risk premium with the US called an exception — so a US-only
cross-sectional pattern in a *downside* comovement statistic is exactly the shape of claim that
multi-market evidence has already dented. The statistic and the conditioning-bias machinery
transport; the cross-sectional facts do not.

## Related

- `notes/2026-11-29-realized-semibetas-signed-covariation-in-the-cross-section.md` — the signed
  covariation object. This is the correlation-side relative of that statistic, with the
  conditioning-bias null the semibeta literature does not supply.
- `notes/2026-11-29-downside-beta-around-the-world-and-the-us-exception.md` — the multi-market
  tension this note's single-market cross-sectional facts must be read against.
- `notes/2026-09-08-nonsynchronous-trading-econometrics.md` — Lo–MacKinlay's `1/q` aggregation
  rate, the other half of the horizon-invariance screen in point 1.
- `notes/2026-11-30-synchronizing-daily-closes-across-time-zones.md` and
  `notes/2026-11-30-stale-closes-and-the-one-beta-fair-value-correction.md` — the two
  corrections, both of which act on an *unconditional* second moment; this note is the only one
  of the three whose statistic is sign-conditioned on both legs.
- `notes/2026-11-26-correlation-is-not-the-dependence-and-the-tail-where-it-vanishes.md` — the
  Gaussian copula's zero upper-tail dependence for every `ρ < 1`. That is the limit form of the
  tent shape recorded here: the Gaussian null's conditional correlation falls to zero in the
  tail, which is precisely why a raw deep-tail conditional correlation looks impressive against
  no benchmark.
- `notes/2026-09-17-coskewness-and-the-third-moment-estimation-window.md` — the object this
  paper separates its statistic from.
