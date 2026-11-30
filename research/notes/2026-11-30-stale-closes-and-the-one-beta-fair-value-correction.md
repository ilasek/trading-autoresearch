---
title: "Day Trading International Mutual Funds: Evidence and Policy Solutions"
authors: Goetzmann, Ivković, Rouwenhorst
year: 2001 (Yale ICF Working Paper 00-03)
venue: Journal of Financial and Quantitative Analysis 36(3), 287–309 — Tier 1 (peer-reviewed)
url: https://doi.org/10.2307/2676284 — read in full from the Yale ICF working-paper version, https://depot.som.yale.edu/icf/papers/fileuploads/2447/original/00-03.pdf
citations: 107 (Crossref `is-referenced-by-count`, DOI:10.2307/2676284, checked 2026-11-30); 158 (Semantic Scholar DOI endpoint, same DOI, checked 2026-11-30). OpenAlex not consulted (budget reserved). The two indices disagree by ~1.5×, which is this folder's usual ratio and not a reason to disbelieve either.
sample_period: 1990-01-02 to 1998-07-24 (daily NAVs); a separate daily net-flow sample 1998-02-03 to 1999-06-20
markets: 391 US-registered open-end international equity funds across eight region categories — Europe, Japan, Pacific/Asia ex-Japan, Diversified Pacific/Asia, Diversified Emerging Markets, Latin America, Foreign Stock, World Stock
tier: A
validation_overlap: false
published_post_2018: false
---

Read **in full** (93 KB of clean text from `pdftotext -layout`, 500 instances of `" the "`,
title line verified). Admitted against the [2026-11-29] primary aim's four criteria: (i) the
object is a statistic computed from **same-dated** closes in markets whose sessions do not
overlap; (ii) the structure of the distortion is stated and decomposed; (iii) the correction
needs **nothing but daily closes**; (iv) evidence is reported separately for eight region
groups.

**What is deliberately NOT recorded below.** The paper's empirical core is the profitability of
a timing rule, reported in basis points per day with t-statistics by category, plus a wealth-
transfer table. Those are period-specific performance figures and a dated institutional
narrative, and `research/README.md`'s anti-lookahead rules forbid both. Only the **measurement
structure** and the **correction** are recorded. The lab could not trade this mechanism anyway:
protocol v3 fills a row emitted on `d` at each name's first *real* close after `d`, which is
precisely the convention that removes same-close staleness trades by design.

## Mechanism

A fund's (or a portfolio's) value computed from last-observed local closes is a **mixture of
prices struck at different instants**. When the instants are spread across time zones, the
value is stale with respect to information that arrived after the earliest closes. The paper's
sharpest formulation of the structural consequence is a decomposition of where a market's move
shows up:

- Split the anchor market's own session into a pre- and post-foreign-close part. A portfolio of
  foreign names is **strongly correlated with the part of the anchor's move that happened while
  the foreign markets were open**, and **essentially uncorrelated with the part that happened
  after they closed**.
- The missing part does not vanish. It reappears in the **next** dated observation. So the
  anchor market's post-close move is more correlated with the foreign portfolio's **next-day**
  return than with its same-dated one.

That is the whole structure, and it is worth stating as an inequality because it is the testable
form: for a market that closes before the anchor,

    corr( anchor_t , foreign_{t+1} )  >  corr( anchor_t , foreign_t )

with the same-dated correlation carrying only the overlapping-session component. On their
regional groups the lagged cross-correlation runs in the **0.1–0.45** band depending on how
much of the anchor session the region's own hours overlap — smallest for regions whose sessions
overlap the anchor's most, largest for those that close well before it — while the anchor's own
autocorrelation over the same days is **an order of magnitude smaller**. The gap between those
two numbers is the diagnostic: the lagged cross-correlation is a *measurement* artifact of the
sampling instant, not predictability of the underlying assets, and the anchor's own tiny
autocorrelation is what proves it.

**Economic rationale for why it exists at all** (relevant because the lab must not confuse it
with a tradeable effect): there is no friction story needed. The foreign close is simply an
older timestamp. The paper cites the prior literature establishing that information relevant to
a market accumulates while it is shut, so the quantity that plays the role of "staleness" is
*the fraction of a global day's information flow that a given close cannot yet contain* — a
deterministic function of the session offset, not of the asset.

## Construction recipe

The correction is three symbols and the paper gives it in a form that can be dropped into a
price panel.

**Step 1 — regress the next-dated return on today's anchor information.** For series `i`,

    R_{i,t+1} = α_i + β_i Z_t + ε_t                                        (their eq. 1)

where `Z_t` is any set of instruments **observed at or before the anchor instant on date `t`**.
In their own application `Z_t` is a single number: the anchor market's same-dated close-to-close
return. They note `Z_t` can be a vector and name two further members explicitly — an index
futures return and the return on a basket of cross-listed depositary receipts — both of which
trade during the anchor session.

**Step 2 — fold the predictable part into today's price.**

    P*_{i,t} = P_{i,t} · ( 1 + α_i + β_i Z_t )                             (their eq. 2)

**Step 3 — drop the intercept.** The authors argue `α_i` is *"the portion of the expected daily
return uncorrelated with Z_t"*, is *"likely to be very close to zero, and at least an order of
magnitude smaller than β_i Z_t"*, and is *"substantially more difficult to estimate"*. Their
recommended operational form is therefore

    P*_{i,t} = P_{i,t} · ( 1 + β_i Z_t )                                   (their eq. 3)

**What the correction is designed to achieve, and the test that it did.** The stated objective
is orthogonality: *"If the price of a portfolio reflects all information that is value-relevant,
short-term portfolio returns should be approximately unpredictable."* The reported effect of
applying it is that the lagged cross-correlation with the anchor **collapses to approximately
zero across every region category** (from the 0.12–0.42 band down to roughly 0.00–0.02), while
leaving average returns essentially unchanged and **slightly raising** the series' standard
deviation. The authors also apply it to a statistic conditioned on the **sign** of the anchor's
move and report that the sign-conditioned quantity goes to approximately zero as well.

Two properties of this recipe that matter for reuse:

- **It only requires `Z_t` to be observable at the anchor close**, so it never looks forward
  past the instant it synchronizes to. `β_i` must still be estimated on past data.
- **It is the one-regressor special case of a matrix transform.** Compare
  `notes/2026-11-30-synchronizing-daily-closes-across-time-zones.md`: that transform is
  `X^s_t = X_t + A(X_t − X_{t-1})`, whose leading term for a non-anchor market is
  `A_{j,anchor}(X_{t,anchor} − X_{t-1,anchor})`. This recipe keeps the `+β_i Z_t` half and
  **omits the `−β_i Z_{t-1}` half**, i.e. it does not subtract the previous anchor move that
  today's stale close already absorbed. For a series whose `β` is small the omission is
  second-order; for a highly offset market it double-counts. **Prefer the differenced form.**

## Robustness evidence (qualitative only)

- Tier-1 venue; three authors with long records in international equity markets; ~110–160
  citations depending on index.
- **Multi-region, eight groups, with the ordering of the effect lining up with session
  geometry** — regions whose trading hours overlap the anchor's least show the largest stale
  component, those that overlap most show the smallest. This ordering, not any single
  magnitude, is the robust claim and it is the one that transfers.
- Measured at the **portfolio** level on 391 separate series, with the distribution across
  individual series reported, not just category means; the sign of the effect is the same for
  every one of the 391.
- **Decay is irrelevant to the mechanism but fatal to the trade.** The stale-close *measurement*
  property is an arithmetic consequence of timestamps and cannot decay. The *exploitability* of
  it is a different claim entirely, is institutionally contingent, and this folder records
  nothing about it.
- **Limitation for the lab's purposes.** The unit of observation is a fund NAV, i.e. a
  value-weighted basket, not an individual listed name. Lo–MacKinlay's portfolio result (see
  Related) is the warning that basket-level and single-name staleness statistics differ in
  *sign*, not just in size, so do not transport a magnitude measured on baskets to a single
  name. The *structure* transports; the number does not.
- **It says nothing about a signed or conditional second moment.** The sign-conditioned object
  it kills is a mean, conditioned on the anchor's sign — not a covariance, a beta or a
  correlation conditioned on both legs' signs. The aim's harder clause is unmet here too.

## Implementability here

**Nothing to trade. One instrument and one caution.**

**1. The instrument `#546`(c) needs, in its cheapest form.** To test whether the signed
covariation split survives session offsets: build a session-aligned price panel by
`P*_{i,t} = P_{i,t}(1 + β_i Z_t)` with `Z_t` an **ETF market proxy's** same-dated return (ETF
ids are explicitly allowed by the protocol guard and `SPY` is named in `program.md` as an
admissible market proxy), `β_i` estimated on a **trailing** window of the one-step-ahead
regression above, then recompute the four signed semibeta components on `P*` and compare the
concordant/discordant shares to those on raw closes, **split by region**. This is an argsort and
a rolling OLS: no trial, no returns scored, no holdout read.

**2. Which direction a failure points.** If the concordant/discordant split is materially
different on `P*` than on `P`, then `#543`/`#544`'s screens are measuring the session geometry
of this nine-index panel and the signed object is partly an artifact. If the split barely moves,
`#546`(c) is discharged and the semibeta candidate can be written. Either answer is worth having
before a trial, which is why this belongs in the owed-measurement queue rather than in a
candidate.

**3. The caution, which is about the lab's own convention and is reassuring.** Protocol v3
already states that row `d` holds the US close ~15 hours after Tokyo's close of date `d`, and
fills at the next *real* close. The correction above uses only row `d`'s anchor return to adjust
row `d`'s foreign price, and the foreign fill happens at the foreign market's next close — so
the whole construction is causal under v3. The mechanism this paper documents is therefore
**unavailable as an edge here and available as a measurement**, which is the right way round.

**4. What not to do.** Do not use the uncorrected lagged cross-correlation between a region and
a market proxy as evidence of a lead-lag *mechanism*. `learnings.md` 2026-09-16 already rejected
the calendar route and records that the surviving West→JP/HK pairs are filled by the engine's
execution lag; this paper is the structural reason those pairs exist at all, and `#493`/`#494`'s
conditioning screen should treat a region's stale-close `β_i` as the **null** against which any
claimed spillover is measured, not as the signal.

## Related

- `notes/2026-11-30-synchronizing-daily-closes-across-time-zones.md` — the matrix form of this
  correction, with the differencing term this one omits, and the multi-index evidence on how
  much the same-dated correlation is attenuated.
- `notes/2026-09-08-nonsynchronous-trading-econometrics.md` — Lo–MacKinlay's closed-form second
  moments. Their Proposition 2.2 is why a basket-level staleness number must not be reused at
  single-name level: diversification flips the induced autocorrelation from negative to positive
  and makes it equal to the non-trading probability itself.
- `notes/2026-10-04-us-leads-the-world-country-lead-lag.md` — the country-level lead-lag object
  whose measurement baseline this note supplies.
- `notes/2026-11-30-exceedance-correlation-and-the-conditioning-bias.md` — the signed
  conditional statistic, and the horizon diagnostic that separates a session artifact from a
  real asymmetry.
- `notes/2026-09-18-overnight-intraday-return-decomposition.md` — the within-session analogue of
  the same timestamp argument.
