---
title: "Downside beta around the world — the parent of the semibeta object, tested on daily returns across 51 countries, where its premium is absent in developed markets, absent in G10 and G7, negative in all but one developed market individually, and present ONLY in the US"
authors: Atilgan, Bali, Demirtas, Gunaydin
year: 2018
venue: "The Journal of Portfolio Management 44(7), 39–54 — JPM is named in the rubric's tier-1 list. Full text read from the authors' EFMA 2017 conference version."
url: https://doi.org/10.3905/jpm.2018.1.080
citations: 23 (Crossref `is-referenced-by-count`, checked 2026-11-29) / 23 (Semantic Scholar by DOI, same date) — the two indexes agree exactly. Modest for a 2018 tier-1 article.
sample_period: "January 1988 – December 2014 for the return data; the portfolio analysis runs January 1989 – December 2014 (312 months), the first twelve months being consumed by the estimation window."
markets: "51 countries — 24 developed and 27 emerging — from Datastream, returns converted to US dollars, more than 170 million daily stock-return observations, growing to roughly 29,000 stocks by the end of the sample. Results are reported for the global pool, for the pool with US stocks removed, and separately for developed, emerging, G10, G7 and European groupings, plus country by country."
tier: "A on venue, on sample breadth (51 markets, 27 years, daily returns, firm-level rather than index-level) and on the number of independent robustness axes; the citation count is modest and no transaction costs are modelled anywhere. **The missing cost model is not a gap here, and this is worth stating as a general principle: for a NULL result, unmodelled costs can only reinforce the conclusion, because charging costs cannot turn an insignificant gross spread into a significant one.** The same asymmetry means a null in a tier-1 venue across 51 markets is close to the strongest form this folder's rubric can recognise. Multiple testing is not formally addressed, which matters less for a refutation than for a discovery."
validation_overlap: false
published_post_2018: false
read: "Full text of the authors' EFMA 2017 Athens conference version, `efmaefm.org/0EFMAMEETINGS/EFMA ANNUAL MEETINGS/2017-Athens/papers/EFMA2017_0011_fullpaper.pdf`, HTTP 200 first request (899 KB; `pdftotext -layout` → 171.1 KB of text, so `file`'s '8 page(s)' is again wrong — the 2026-10-07 page-count lesson). Checked for a quote restriction before reading: the document carries NO 'preliminary', 'do not quote' or 'do not cite' notice, so the 2026-10-07 restricted-draft rule does not bite. Title, abstract, data section, downside-beta definition, the univariate and bivariate sorts, the country-grouping section, the contemporaneous-return comparison and the conclusion were each read in place. The typeset JPM version was NOT obtained — `pm-research.com` is recorded dark in `research/README.md` — so the reference metadata is the published article and the content is the conference version."
anti_lookahead_note: "The paper reports mean-return and alpha spreads with t-statistics over its 1989–2014 window. NO such magnitude is recorded here. What is recorded is the construction, and the pattern of SIGNS and SIGNIFICANCE across country groupings and robustness axes — the form `research/README.md` explicitly permits ('effect present in most decades and most developed markets studied'). The one count recorded (negative in all but one of 24 developed markets, significant in a majority at the 10% level) is a breadth-of-sign statement, not a performance figure. The sample ends in 2014, so it does not touch the lab's 2018–2023 validation split. Nothing in this note is post-2023."
---

## Access

Three channels, one hit, and the hit was not the obvious one.

- **`research.sabanciuniv.edu` — HTTP 401, twice.** OpenAlex lists this institutional repository
  (the first author's) as holding the PDF of the companion *JIMF* article under two different
  eprint ids; both `…/id/eprint/41622/1/global_downside_risk_and_equity_returns.pdf` and
  `…/37505/1/…` return **401 with a 381-byte HTML body**. The repository record is public and the
  bitstream is staff-only. **This is a new refusal mode for this folder: a 401, not a 403 bot
  challenge and not a 200-with-an-HTML-shell.** Record the host as access-controlled rather than
  bot-hostile, and note that OpenAlex listing a `pdf_url` is not evidence the file is fetchable.
- **SSRN** is listed by OpenAlex as the green location; `research/README.md` records SSRN as
  Cloudflare-closed and it was not tried.
- **`efmaefm.org` — HTTP 200, a genuine 899 KB PDF, first request.** The European Financial
  Management Association posts the **full papers of its annual-meeting programme** at
  `efmaefm.org/0EFMAMEETINGS/EFMA ANNUAL MEETINGS/<year>-<city>/papers/EFMA<year>_<id>_fullpaper.pdf`.
  **Nominate this as a standing channel.** It is a conference-proceedings archive of the kind this
  folder has not yet used, it is unauthenticated, and a finance paper that later lands in a closed
  journal often passed through an EFMA programme first. The practical route in is a web search
  scoped to the host; the numeric `<id>` is not derivable.

## Mechanism

No new mechanism — this is a **refutation note**, and its subject is the object that
`2026-11-29-realized-semibetas-signed-covariation-in-the-cross-section.md` is a four-way refinement
of.

The theory being tested is the downside-CAPM: if investors dislike a loss more than they like a
gain of the same size (Roy; Markowitz; Bawa–Lindenberg; Hogan–Warren; and in the behavioural
register, loss aversion), then the relevant risk is comovement with the market *conditional on the
market being down*, and that comovement should carry a **positive** premium. Ang–Chen–Xing (2006)
report that it does, in the US.

The authors' contribution is to test the firm-level cross-sectional version of that prediction
outside the US — which, as they note, almost no prior international work had done, because the
international downside-risk literature works on **aggregate market** returns rather than on the
cross-section of individual stocks. Their conclusion is stated as an overturning, not a
qualification: *"we overturn the heavily cited finding on the relation between downside beta and
equity returns."*

## Construction recipe

Implementable here exactly as written, from daily closes alone. It is also the template a semibeta
candidate would reuse, since the semibetas differ only in which signed products are summed.

1. **Returns.** Daily total returns per stock, **converted to US dollars** so that returns are
   comparable across countries. (This lab's panel is already USD-adjusted daily closes, so this step
   is free.) Excess returns are formed against the one-month US T-bill rate.
2. **Market factor.** The **local market index of the stock's own country** in the baseline; a
   locally-constructed value-weighted aggregate return is used in robustness. Note the convention:
   *local*, not global.
3. **Estimation window.** A rolling **250 trading days**. Downside beta is the sensitivity of the
   stock's excess return to the market's excess return **computed over the subset of days on which
   the market's excess return fell below its own trailing 250-day mean** — i.e. the conditioning
   threshold is the market's own trailing average, not zero. Robustness uses alternative left-tail
   cut-offs.
4. **Data-quality filters.** At least **200 non-missing** return observations in the trailing year
   for a name to get a beta. Depository receipts, REITs and similar are excluded; one primary
   exchange per country; extreme Datastream returns are winsorised; a zero-return-day screen is
   used as the liquidity control.
5. **The liquidity proxy, and why it is the one to copy internationally.** Volume data is "scarcely
   available in the international setting", so illiquidity is proxied by the **proportion of
   zero-return days** in the month (after Lesmond-style reasoning, and following Lee). Its sample
   mean is roughly a quarter to a third of days, which the authors flag as showing how much the
   control matters. **For this lab this is directly useful**: v3's cost tiers come off trailing
   median dollar volume, and `aux["volume"]` is NaN on foreign holidays — a zero-return-day count is
   a NaN-robust complement that needs only closes.
6. **Sort.** Monthly rebalance into **value-weighted quintiles** on downside beta; the dependent
   variable is the **one-month-ahead** return. Alphas are taken against global market, size, value
   and momentum factors built per Fama–French (2012) on 23 countries, and again on a self-built
   extension covering all 51.
7. **Also run contemporaneously.** A 12-month contemporaneous version aligns the return measurement
   window with the beta estimation window, for comparability with Ang–Chen–Xing, whose result is
   contemporaneous.

## Robustness evidence (qualitative only)

Signs and significance only; no magnitudes.

- **Univariate quintile sorts on the global pool:** no significant spread in mean return or in
  alpha, against either factor set.
- **Bivariate conditional double-sorts** on a range of firm characteristics: no significant premium
  to high downside beta in any of them.
- **Firm-level cross-sectional regressions** with the standard market beta, upside beta, size,
  book-to-market, momentum, idiosyncratic volatility, the zero-return-day illiquidity proxy,
  skewness, coskewness and three funding-liquidity betas: the downside-beta coefficient is
  insignificant.
- **Removing the US** leaves the conclusion unchanged.
- **Removing illiquid names** (dropping a stock-month when more than 80% of its days are
  zero-return) leaves the conclusion unchanged, and the spread is if anything **negative** —
  i.e. this is *not* a null manufactured by illiquid junk, which is the usual way an international
  result dies.
- **Removing highly volatile names** and using alternative left-tail cut-offs: unchanged.
- **Country groupings:** insignificant in **developed** markets, in **emerging** markets, in
  **G10** and in **G7**. The developed-market and G7 results are the ones that bind on this lab,
  because this panel *is* nine developed large-cap indices.
- **Country by country:** the alpha spread is **negative in all but one of the 24 developed
  markets**, and significantly negative in a majority of them at the 10% level. A similar
  predominance of negative signs holds among the 27 emerging markets.
- **The one place the effect lives.** In the **contemporaneous** 12-month specification the
  US subsample shows a significantly positive downside-beta/return relation, consistent with
  Ang–Chen–Xing; the global pool does not, and the global pool **with the US removed** does not.
  The authors' reading: *"the significant link between downside beta and contemporaneous returns in
  the U.S. is an exception."*
- **Decay / publication-bias framing.** This is a geographic out-of-sample failure rather than a
  post-publication decay (the sample starts well before Ang–Chen–Xing was published), so
  McLean–Pontiff is the wrong lens; the right one is the folder's standing rule that a single-market
  finding is one market.

## Implementability here

**This note's job is to price the companion candidate, not to generate one.** Three consequences,
in order of force.

1. **It supplies the multi-market dimension the semibeta cluster otherwise lacks — with the wrong
   sign.** The [2026-11-28] aim required evidence across more than one market. The semibeta paper
   is US-only; the only semibeta replications are three single-country studies that do not agree
   with each other; and the **parent object, tested properly across 51 markets on daily data at the
   firm level, fails — including in developed markets, G10 and G7 specifically.** A session must
   state this in the hypothesis rather than around it: *the construction's nearest multi-market
   evidence is a refutation of its coarsened form.*
2. **But it does not refute the semibetas, and the reason is precise rather than rhetorical.** The
   semibeta paper's own nesting test shows the four signed components **subsume** downside beta, and
   that a joint test of zero semibeta premiums (leaving up/downside beta) is rejected while the
   reverse is not. If that is right, then downside beta is a *bad average* of two components with
   opposite premiums, and averaging them is a mechanism for destroying the effect. **An
   international null on the average is therefore exactly what the semibeta story predicts you
   would find.** That is a coherent reading — and it is also unfalsifiable from this pair of papers
   alone, which is why the next line matters.
3. **Hence the one thing that would settle it, and it is a trial this lab can run rather than a
   source it needs to find.** The two papers make *different* predictions on this panel, from the
   same daily bars and the same 250-day or 21-day machinery:
   - If the semibeta story holds, `β^N` prices positively and `β^M⁻` negatively on a
     nine-developed-market panel, while **downside beta** — the sum — prices at zero, reproducing
     this note's developed-market and G7 nulls.
   - If the downside-risk premium is a US artefact full stop, all three price at zero here.
   - If the semibeta spread *does* price but **downside beta also prices** on this panel, something
     is wrong with the panel rather than with either paper, since this note says downside beta does
     not price in developed markets.
   **That three-way pattern is a pre-registerable prediction with a built-in refusal branch, and it
   costs one candidate rather than three** — the downside beta is the sum of the semibetas, so a
   single `generate_weights` can compute all three and a scout-track trial can report the ordering
   without touching the champion comparison. This is the cheapest honest way into tonight's vein.
4. **A construction detail worth lifting whatever happens to the signal.** The conditioning
   threshold is the market's **own trailing mean**, not zero. On a USD-converted global panel with a
   positive drift, conditioning on "market below zero" and conditioning on "market below its
   trailing mean" select noticeably different day sets, and the second is the one with 27 years of
   51-market evidence behind its *construction* even though its signal failed. The same choice
   applies to the semibetas, where the split is at **zero** by definition — so the two literatures
   do not use the same threshold, and a candidate should say which it uses and why.

## Related

- `2026-11-29-realized-semibetas-signed-covariation-in-the-cross-section.md` — the refinement whose
  parent this is; its nesting test is point 2 above.
- `2026-11-29-realized-semicovariances-and-the-coarse-sampling-drift-bias.md` — the measurement
  theory, and the two free screens that come before any of this.
- `2026-09-17-downside-beta-and-the-volatility-confound.md` — the folder's filed note on the US
  finding this one overturns.
- `2026-08-28-international-momentum-country-neutral.md`,
  `2026-11-02-country-index-momentum-and-the-currency-component.md` — the folder's other
  multi-market firm-level tests, and the standing lesson that a US result is one market.
- `2026-09-04-global-liquidity-proxy-horserace.md`,
  `2026-11-06-illiquidity-premium-and-where-the-size-screen-sits.md` — where the
  proportion-of-zero-return-days proxy in step 5 belongs.
- `SUMMARY.md`, "What the sample itself does to a measured result" and "Where the panel's columns
  come from" — the sections this note's developed-market/G7 nulls should be read against.
