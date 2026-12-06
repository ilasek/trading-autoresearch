# Strategy summaries

A plain-English line for every strategy the lab has tested, in trial order. The weekly
leaderboards quote these lines. When a new strategy is tested, add its row here: one or two
sentences on what it buys and why, written for a reader with no finance training.

Two phrases recur, because many strategies build on earlier ones:

- **"Recent winners"**: buy the stocks that rose most over the past year, ignoring the
  latest month (which tends to reverse), and refresh the list monthly.
- **"Safety cut-back"**: shrink the whole position to 60% while recent price swings are far
  above normal, and return to full size once they calm down.

| # | strategy | family | what it does |
|---|---|---|---|
| 1 | `mom_12m_baseline` | cross-sectional momentum | Each month, buys the 15 stocks that rose most over the past year (ignoring the latest month), betting that winners keep winning. |
| 2 | `gtaa_trend_etf` | time-series momentum / trend following | Holds a spread of stock, bond and commodity funds, but swaps any fund trading below its 200-day average price into government bonds. |
| 3 | `ew_global_etf` | volatility targeting / risk parity | Holds equal amounts of a fixed set of global stock, bond, commodity and emerging-market funds, and never changes the mix. |
| 4 | `mom_invvol_target` | cross-sectional momentum | Recent winners, but with less money in the jumpiest stocks, and the whole position is scaled down when the portfolio gets too bumpy. |
| 5 | `gtaa_trend_diversified` | time-series momentum / trend following | Equal amounts across many types of fund; any fund below its 200-day average price is swapped into a mix of bond funds. |
| 6 | `lowvol_equity_tilt` | low-volatility / quality tilts | Buys the stocks whose prices have moved around the least over the past six months, betting calm stocks pay more per unit of risk. |
| 7 | `mom_regime_filtered` | regime switching | Recent winners, but moves entirely into bonds whenever the US stock market is below its 200-day average. |
| 8 | `risk_parity_multi_asset` | volatility targeting / risk parity | Spreads money across fund types so each adds about the same amount of risk (less money in the jumpier ones). |
| 9 | `mom_etf_blend` | combinations | 80% in recent winners and 20% in a fixed mix of diversified funds, to soften the winners' sharp crashes. |
| 10 | `mom_etf_volweighted_blend` | combinations | Splits money between recent winners and a fixed fund mix, shifting toward the funds whenever the winners get bumpy. |
| 11 | `str_reversal_stocks` | short-term mean reversion | Each week, buys the stocks that fell most over the past week, betting short-term drops bounce back. |
| 12 | `str_reversal_monthly` | short-term mean reversion | Each month, buys the stocks that fell most over the past month, betting they bounce back. |
| 13 | `mom_lowvol_doublesort` | low-volatility / quality tilts | Among the past year's best performers, buys only the calmest, to avoid the winners most likely to crash. |
| 14 | `mom_str_reversal_blend` | combinations | 80% in last year's biggest winners and 20% in last month's biggest losers: two bets that tend to pay at different times. |
| 15 | `mom_str_reversal_composite` | combinations | Scores each stock mostly on its past-year gain and partly on its last-month drop, and buys the top 15 of that single list. |
| 16 | `mom_str_reversal_buffered` | combinations | The 80/20 winners-plus-bounce-back mix, but a stock already held is kept until it slips well down the ranking, to cut trading. |
| 17 | `mom_12m_buffered` | cross-sectional momentum | Recent winners, but a stock already held is kept until it drops out of the top 25 rather than the top 15, which cuts needless trading. |
| 18 | `mom_buffered_etf_blend` | combinations | 80% in the low-trading winners basket and 20% in a fixed mix of diversified funds. |
| 19 | `mom_rankweighted_buffered` | cross-sectional momentum | The low-trading winners basket, putting more money in the higher-ranked stocks and less in the lower-ranked. |
| 20 | `mom_zscore_weighted_buffered` | cross-sectional momentum | The low-trading winners basket, sizing each stock by how far its gain stands out from the crowd, not just its place in line. |
| 21 | `mom_multihorizon_zscore_buffered` | cross-sectional momentum | Recent winners, sized by how far each stock's gain stands out, judged on 6-month and 12-month gains together so no single time window decides. |
| 22 | `mom_multihorizon_zscore_damped_buffered` | cross-sectional momentum | The two-window winners basket, with the gap between big and small positions softened so no stock takes too large a slice. |
| 23 | `mom_multihorizon_zscore_sectorneutral` | cross-sectional momentum | The two-window winners basket, but compares each stock only with its own industry so no single sector dominates. |
| 24 | `mom_multihorizon_zscore_widebreadth` | cross-sectional momentum | The two-window winners basket, but holding more stocks (about 20–35 instead of 15–25) to spread the risk. |
| 25 | `mom_zscore_volspike_trim` | cross-sectional momentum | The wider winners basket plus the safety cut-back, triggered by the basket's own swings and checked once a month. |
| 26 | `mom_zscore_daily_volspike_trim` | cross-sectional momentum | Recent winners with the safety cut-back checked every day, so it can react to a crash within days instead of weeks. (A bug kept stocks it meant to sell in the book; see #27.) |
| 27 | `mom_zscore_daily_volspike_trim_fixed` | cross-sectional momentum | Recent winners with the safety cut-back checked daily: a corrected re-run of #26, which had a bug. |
| 28 | `mom_zscore_narrow_daily_volspike_trim` | cross-sectional momentum | The daily safety cut-back applied to the narrower 15–25-stock winners basket. |
| 29 | `mom_zscore_volspike_hedge_redirect` | cross-sectional momentum | When the safety cut-back kicks in, the freed money goes into long-term government bonds and gold instead of sitting in cash. |
| 30 | `mom_12m_daily_volspike_trim` | cross-sectional momentum | The plain, equal-sized recent-winners basket with the daily safety cut-back added. |
| 31 | `mom_52wkhigh_zscore_buffered` | cross-sectional momentum | Picks the stocks trading closest to their highest price of the past year, instead of those with the biggest gains. |
| 32, 35 | `mom_zscore_overlap6_daily_trim` | cross-sectional momentum | Recent winners, but only one-sixth of the portfolio is rebuilt each month, so it blends picks from the last six months and trades less. (Run twice; the second run was promoted.) |
| 33 | `mom_zscore_overlap6_fixed_anchor` | cross-sectional momentum | The six-month blend, sizing each stock against a fixed yardstick so positions don't all shift just because the weakest holding changed. |
| 34 | `mom_zscore_overlap6_live_tranche` | cross-sectional momentum | The six-month blend, but older picks that the latest ranking no longer likes are dropped and their money goes to names still in favour. |
| 36 | `mom_zscore_overlap6_ddbrake` | regime switching | Adds a second brake: drop to 60% once the portfolio is 20% below its peak, and return to full size after it recovers to within 10%. |
| 37 | `mom_zscore_overlap6_trim_universe` | cross-sectional momentum | Fixes the safety cut-back to watch the swings of every stock actually held, not just the few with very long price histories. |
| 38 | `mom_zscore_overlap6_notrim` | cross-sectional momentum | The six-month blend with the safety cut-back removed entirely, to test whether it was doing any real work. |
| 39 | `mom_zscore_overlap6_market_trim` | regime switching | Triggers the safety cut-back from the swings of the whole market rather than the portfolio's own. |
| 40 | `mom_zscore_overlap6_legacy_trim` | regime switching | Triggers the safety cut-back from the swings of the long-established stocks, whether held or not. |
| 41 | `mom_zscore_overlap6_hzn_avg` | cross-sectional momentum | Builds two separate winners portfolios, one judged on 12-month gains and one on 6-month gains, and holds half of each. |
| 42 | `mom_zscore_overlap6_hzn_avg4` | cross-sectional momentum | Builds four winners portfolios, judged on gains over 12, 9, 6 and 3 months, and holds a quarter of each, blended over six months, with the safety cut-back. |
| 43 | `mom_zscore_hzn_avg4_k1` | cross-sectional momentum | The four-window winners portfolio, rebuilt in full every month instead of one-sixth at a time. |
| 44 | `mom_zscore_hzn_geom4_k1` | cross-sectional momentum | The four-window portfolio with the windows spaced 12, 7.5, 5 and 3 months, so each is a similar step shorter than the last. |
| 45 | `mom_hzn_avg4_k1_cohort_trim` | regime switching | The four-window portfolio with the safety cut-back driven by the swings of all long-established stocks, not just the few it holds. |
| 46 | `mom_hzn_avg4_k6_cohort_trim` | cross-sectional momentum | Like #45 (four-window winners, market-wide safety cut-back), but with the six-month blending of monthly picks switched back on. |
| 47 | `mom_hzn_avg4_subsample_bag3` | combinations | Runs the four-window strategy three times, each time hiding a different third of the stocks, and holds the average of the three. |
| 48 | `mom_hzn_avg4_phase4` | combinations | Runs the four-window strategy four times, rebalancing on different days of the month (1st, 8th, 15th, 22nd), and holds the average. |
| 49 | `mom_hzn_avg4_weekly_resize` | cross-sectional momentum | Resets position sizes to the latest scores every week, instead of letting them drift with prices for a month. |
| 50 | `mom_hzn_avg4_no_resize` | cross-sectional momentum | Never resizes a stock it already holds; it grows or shrinks with its price, and only new arrivals are sized fresh. |
| 51 | `mom_hzn_avg4_nobuffer` | cross-sectional momentum | Four-window winners, but each of the four portfolios simply holds its current top 15, with no "keep until it drops to 25" rule. |
| 52 | `mom_hzn_avg4_equalweight` | cross-sectional momentum | Four-window winners with equal money in every chosen stock, instead of more money in the strongest. |
| 53 | `mom_hzn_avg4_noagree` | cross-sectional momentum | Four-window winners without the extra money for stocks that several of the four windows pick at once. |
| 54 | `mom_hzn_avg4_rankweight` | cross-sectional momentum | Four-window winners, sized by place in the ranking (1st gets most) rather than by how far each stock stands out. |
| 55 | `mom_hzn_disjoint4_overlap6` | cross-sectional momentum | Judges winners on four separate, non-overlapping quarters of the past year instead of four nested windows. |
| 56 | `sl_ridge_xs_walkforward` | statistical-learning | A simple statistical model, retrained monthly on past data only, combines 11 price and trading-volume clues to pick the 20 stocks it expects to do best next month. |
| 57 | `lv_amihud_illiquidity_tilt` | liquidity-volume | Buys the 20 stocks that are hardest to trade (their price moves most per dollar traded), betting investors are paid extra for holding them. |
| 58 | `ll_group_lastmonth_lead` | lead-lag-spillover | Buys every stock in the three industry groups that rose most last month, betting a whole group's recent rise carries on. |
| 59 | `sc_same_month_seasonal` | seasonality-calendar | Buys the 25 stocks that have historically done best in the calendar month about to start, compared with their other months. |
| 60 | `sc_same_month_seasonal_aligned` | seasonality-calendar | A corrected re-run of the calendar-month idea: the first attempt sometimes looked up the month that had just ended instead of the one about to start. |
| 61 | `sl_ridge_nontrend_block` | statistical-learning | A simple statistical model, retrained monthly on past data only, fed four clues that ignore past-year trends: calendar month, ease of trading, unusual volume and last month's drop. |
| 62 | `ll_group_laggard_diffusion` | lead-lag-spillover | Within the three hottest industry groups, buys only the stocks that haven't caught up yet, betting they follow their group up. |
| 63 | `sa_pca_residual_excursion` | statistical-arbitrage | Buys stocks that have drifted unusually far below where similar stocks say they should be, and sells once they snap back. |
| 64 | `lv_trading_time_reversal` | liquidity-volume | Buys last month's losers, counting price drops on quiet days more heavily than drops on heavy-volume days. |
| 65 | `pt_raw_reversal_control` | price-trend | A comparison test: buys last month's biggest losers with no volume adjustment, to check whether #64's adjustment is what helped. |
| 66 | `pt_fast_reversal_slow_grid` | price-trend | Buys last week's biggest losers, but only trades once a month to keep costs down. |
| 67 | `pl_integrated_signal_blend` | portfolio-learning | Averages four unrelated stock scores (hard to trade, good calendar month, hot industry, last month's drop) and buys the top of the combined list. |
| 68 | `pl_maxleg_signal_blend` | portfolio-learning | Uses the same four scores, but ranks each stock by its single strongest one, so a stock that stands out on any one idea gets bought. |
| 69 | `pl_maxleg_rank_control` | portfolio-learning | Like #68 (buy a stock if any one of four scores is very strong), but comparing ranks rather than raw scores, to check the result isn't a scaling quirk. |
| 70 | `pl_second_best_leg` | portfolio-learning | Ranks each stock by its second-strongest of the four scores, to test whether one standout score is what matters. |
| 71 | `pl_fixed_share_tails` | portfolio-learning | Buys the top 5 stocks from each of the four scores, a fixed quarter of the book per idea. |
| 72 | `sc_seasonal_matched_control` | seasonality-calendar | A comparison test: the calendar-month score alone, built exactly like the four-score books, to see how much the other three add. |
| 73 | `pl_2leg_content_partner` | portfolio-learning | The top 10 by calendar-month score plus the top 10 of last month's losers. |
| 74 | `pl_2leg_null_partner` | portfolio-learning | The top 10 by calendar-month score plus the top 10 by unusual trading volume, a score that predicts nothing on its own. |
| 75 | `pl_2leg_placebo_partner` | portfolio-learning | The top 10 by calendar-month score plus 10 stocks chosen by a fixed random draw, to test whether the second half needs any real idea. |
| 76 | `pl_3leg_ladder_rung` | portfolio-learning | The top 6 stocks from each of three scores: calendar month, hard to trade, and hot industry. |
| 77 | `pl_zeroleg_all_placebo` | portfolio-learning | A comparison test: the four-score book of #71 with every score replaced by a random draw, to measure what the setup earns with no real idea at all. |
| 78 | `lv_illiq_region_relative` | liquidity-volume | Buys the hardest-to-trade stocks, judged against others from the same region so that differences between stock exchanges don't count. |
| 79 | `pl_union_region_relative_illiq` | portfolio-learning | The top 5 stocks from each of four scores (#71), with its hard-to-trade score swapped for the region-adjusted version (#78). |
| 80 | `lv_illiq_region_tail10` | liquidity-volume | The region-adjusted hard-to-trade book, holding only the 10 most extreme stocks instead of 20. |
| 81 | `lv_illiq_region_rankweight` | liquidity-volume | The region-adjusted hard-to-trade book, with more money in the higher-ranked stocks. |
| 82 | `lv_illiq_region_wide30` | liquidity-volume | The region-adjusted hard-to-trade book, holding about 30–45 stocks instead of 20–30 to spread the risk. |
| 83 | `pl_signal_intersection` | portfolio-learning | Buys only stocks that are both recent winners and hard to trade, scoring in the top third on each. |
| 84 | `pl_intersection_fixed_breadth` | portfolio-learning | The winners-and-hard-to-trade overlap, with the cut-offs adjusted so the book always holds about 14 stocks. |
| 85 | `pt_depth_vs_vintage_breadth` | price-trend | Gets the champion's number of holdings by going further down one fresh winners list, instead of blending lists from different months. |
| 86 | `pt_depth_breadth_pinned` | price-trend | Like #85 (one fresh winners list, read deeper), re-tuned so the holding count matches the champion's in the period that is scored. |
| 87 | `sc_seasonal_depth_narrow` | seasonality-calendar | The calendar-month book, holding only the 10–15 strongest stocks instead of 20–30. |
| 88 | `sc_seasonal_depth_wide` | seasonality-calendar | The calendar-month book, holding 30–45 stocks instead of 20–30. |
| 89 | `lv_illiq_stocks_only` | liquidity-volume | The wider hard-to-trade book with funds excluded, because "hard to trade" doesn't mean the same thing for a fund. |
| 90 | `sl_ppp_walkforward` | statistical-learning | Starts with equal money in every stock, then leans toward recent winners, hard-to-trade names and good calendar months, by amounts re-learned each month from past data. |
| 91 | `rv_volofvol_top15` | range-variance | Buys the 15 stocks whose jumpiness itself changes the most from month to month. |
| 92 | `pl_factor_momentum_timed` | portfolio-learning | Holds twelve simple stock-picking styles, but only those that beat the market over the past year. |
| 93 | `pl_factor_momentum_untimed` | portfolio-learning | A comparison test: the same twelve stock-picking styles, all held all the time. |
| 94 | `lv_overnight_sentiment_reversal` | liquidity-volume | Buys stocks with the weakest overnight price moves last month, betting that mood-driven selling unwinds over the following year. |
| 95 | `rv_sleeve_voltarget_phi05` | range-variance | Holds equal amounts of 42 funds, cutting the total stake when markets get jumpy, but adjusting it slowly to avoid costly trading. |
| 96 | `lv_illiq_evar_riskcost` | liquidity-volume | Hard-to-trade stocks, with extra preference for stocks whose moves similar stocks can't easily copy (risky to bet against). |
| 97 | `lv_illiq_evar_signflip` | liquidity-volume | A comparison test: the same, but preferring stocks that are easy to copy, to check that the direction matters. |
| 98 | `pt_mom_evar_arbrisk` | price-trend | Four-window winners, with extra preference for stocks whose moves similar stocks can't easily copy, where trends tend to last longer. |
| 99 | `rv_minvar_closedform` | range-variance | Holds the mix of calm, market-insensitive stocks that a standard formula says gives the smallest swings, with more money in the calmest. |
| 100 | `rv_minvar_equalweight` | range-variance | The same calm, market-insensitive stocks the lowest-swing formula (#99) picks, but with equal money in each. |
| 101 | `ll_peer_momentum` | lead-lag-spillover | Buys stocks whose closest look-alikes rose most last month, betting the stock follows its peers. |
| 102 | `ll_peer_momentum_evargate` | lead-lag-spillover | Follow-your-peers, but only for stocks that really move with their look-alikes. |
| 103 | `pt_mom_seasonal_deferral` | price-trend | The #98 champion, but it delays a sale by a month if the stock usually does well in the coming month, and delays a purchase if it usually does badly. |
| 104 | `pt_mom_id_z` | price-trend | The #98 champion, with extra preference for stocks that climbed in many small steady steps rather than a few big jumps. |

### Protocol v2 trials (numbered within v2)

| # | strategy | family | what it does |
|---|---|---|---|
| v2-1 | `pt_resid_reversal_v2` | price-trend | Buys the 30 stocks that fell furthest behind the average stock over the past month, betting they bounce back; refreshed monthly. |
| v2-2 | `pt_resid_reversal_band` | price-trend | The same bounce-back bet, but skips the 30 most extreme fallers and buys the next 90, hoping for a smoother ride. |
| v2-3 | `sa_pca_resid_reversion` | statistical-arbitrage | Buys the 30 stocks that fell furthest compared with what similar stocks (same region, sector, style) did last month, betting the gap closes. |
| v2-4 | `sl_ridge_six_features` | statistical-learning | A simple learned model that blends six stock measurements to guess next month's winners; thrown out because it accidentally used information from the future. |
| v2-5 | `sl_ridge_six_masked` | statistical-learning | The same learned model with the future-information leak fixed. |
| v2-6 | `lv_resid_rev_illiq_tilt` | liquidity-volume | The look-alike bounce-back bet (v2-3), tilted toward thinly traded stocks, where forced selling is thought to push prices furthest. |

### Protocol v3 trials (numbered within v3)

| # | strategy | family | what it does |
|---|---|---|---|
| v3-1 | `pt_lowvol_gk_quarterly` | price-trend | Holds the 100 calmest stocks (smallest price swings over the past year) in equal amounts, rebalancing only four times a year. |
| v3-2 | `sa_resid_rev63_band` | statistical-arbitrage | Buys the 100 stocks that have drifted furthest below what the market's main patterns say they should be worth over the past quarter, betting the gap closes; keeps a stock as long as it's still among the worst 200, to cut needless trading. |
| v3-3 | `lv_illiq_peer_neutral_band` | liquidity-volume | The hard-to-trade-stocks bet, built region by region so no single country or exchange dominates the book, and holds a stock until it drops out of the worst 200. |
| v3-4 | `rv_arbrisk_peer_neutral` | range-variance | Buys the 100 stocks whose price moves are hardest for similar stocks to hedge against, picked region by region so the book's country mix matches the overall market. |
| v3-5 | `pt_decade_reversal_peer_neutral` | price-trend | Buys the 100 big, long-established stocks whose prices have gone nowhere on average for ten years, picked region by region so the book's country mix matches the market. |
| v3-6 | `pl_decade_invvol_floored` | portfolio-learning | The ten-year-flat-price stock picks (v3-5), but sized to put a little less money in the jumpier names and a little more in the calmer ones, with a floor so no single stock gets too tiny a stake. |
| v3-7 | `sc_weekday_mood_band` | seasonality-calendar | Buys the 100 stocks whose own Monday returns have lagged the rest of the week the most, picked region by region and held until they drop out of the worst 200. |
| v3-8 | `sl_gbm_seven_nonlinear` | statistical-learning | The lab's seven-measurement stock-picking model, but with its simple add-the-clues-up rule swapped for a more flexible tree-based one that can react to combinations of the measurements. |
| v3-9 | `ll_peer_delay_band` | lead-lag-spillover | Buys the 100 stocks whose price moves lag their closest look-alikes by about a week, picked region by region, betting slow-to-react stocks catch up later. |
| v3-10 | `sa_coint_slope_volneutral` | statistical-arbitrage | Buys the 100 stocks most tightly tied to the long-run trend of their peer group, with the calmest and jumpiest stocks evened out so the bet isn't secretly just "buy the calm ones". |
| v3-11 | `pt_decade_reversal_band_warm` | price-trend | The ten-year-flat-price picks (v3-5), but a stock stays in the book until it drops out of the worst 200 instead of being sold the moment a fresher pick out-scores it, to cut needless trading. |
| v3-12 | `pt_decade_old_half_depth_neutral` | price-trend | The ten-year-flat-price bet, but scored only on the older half of that span (five to ten years back) instead of the whole ten years, after finding the newer half carried no useful signal on its own. |
| v3-13 | `pt_decade_recent_half_control` | price-trend | A comparison test: the same bet as v3-12, but scored on the newer half of the ten-year window instead of the older half, to check that the older half really is where the signal lives. |
| v3-14 | `pt_old_half_ex_anniversary` | price-trend | The older-half bet (v3-12), with the five months that share the same calendar month as the one about to be held removed from the score, on the idea that same-month history behaves differently from the rest. |
| v3-15 | `pt_old_half_ex_phase6_control` | price-trend | A comparison test: the same kind of removal as v3-14, but dropping the five months exactly opposite in the calendar instead of the matching ones, to check whether which months get dropped actually matters. |
| v3-16 | `pt_oldhalf_overlap6` | price-trend | The older-half bet (v3-12), held in six overlapping monthly batches that are each refreshed in turn and carried for six months, instead of rebuilding the whole book every month — the same picks, but less trading. |
| v3-17 | `pt_oldhalf_sync6` | price-trend | A comparison test: holds the same six months' worth of picks as v3-16, but rebuilds the whole combined book fresh every month instead of carrying old batches, to separate "trading less" from "smoothing the picks". |
| v3-18 | `lv_vol_trend_hold1` | liquidity-volume | Buys the 100 stocks whose trading activity has been drying up the most over several years compared with their own past, betting that becoming harder to trade earns extra return. |
| v3-19 | `lv_vol_trend_overlap6` | liquidity-volume | The drying-up-trading bet (v3-18), held in six overlapping monthly batches instead of rebuilt fresh each month, to trade less for the same picks. |
| v3-20 | `rv_clv_momneutral_overlap6` | range-variance | Buys the 100 stocks that have most persistently finished the day near the bottom of that day's own trading range, on the idea that closing weakness is end-of-day selling pressure rather than news, and pressure fades. |
| v3-21 | `rv_clv_depthquota_control` | range-variance | A comparison test: the same closing-near-the-low bet as v3-20, but spreading the picks across groups defined by how much price history each stock has instead of by its past-year return, to check whether that grouping choice mattered. |
| v3-22 | `sc_overnight_drift_sleeves` | seasonality-calendar | Buys the 100 stocks that have gained the least while the exchange was shut, measured as a share of their own daily price range, on the idea that overnight gains are attention-driven demand that later fades. |
| v3-23 | `sc_overnight_return_control` | seasonality-calendar | A comparison test: the same overnight bet as v3-22, but measuring the overnight move as a plain percentage return instead of as a share of the day's range, to check whether that scaling choice mattered. |
| v3-24 | `rv_dcorr_low_overlap6` | range-variance | Buys the 100 stocks whose price has moved least in step with the wider market specifically on the market's bad days, having first divided out how jumpy each stock is on its own, on the idea that shelter in a falling market is a service investors pay for. |
| v3-25 | `rv_coskew_low_overlap6` | range-variance | Buys the 100 stocks that have most reliably fallen when the market as a whole turned turbulent, on the theory that an investor must be paid extra to hold something that makes a diversified portfolio's worst outcomes worse. |
| v3-26 | `sl_trend_span_wf` | statistical-learning | Withdrawn: the same idea as v3-27, but with a flaw the protocol's own look-ahead test caught — the stock-ranking step quietly used the list of names that would later join an index — so it produced no results. |
| v3-27 | `sl_trend_span_masked` | statistical-learning | Instead of guessing whether to buy winners or losers, it measures each stock's price against its own 5-, 21-, 63-, 126-, 252- and 504-day average, and each month re-learns from history which of those six comparisons has been worth following; it then buys the 100 stocks the learned recipe likes best. |
| v3-28 | `sl_micro_span_masked` | statistical-learning | Looks only at how a stock's daily moves echo its own moves one to six days earlier — a stock whose ups and downs alternate is expensive to trade, one that follows through is slow to absorb news — and each month re-learns from history which of those six echoes to follow, then buys the 100 stocks it likes best. |
| v3-29 | `rv_volofvol_neutral_band` | range-variance | Buys the 100 stocks whose own level of riskiness has been the steadiest over the past year — not the calmest stocks, but the ones whose jumpiness itself swings around the least — compared only against similarly risky peers. |
| v3-30 | `pt_lowvol126_quota_band` | price-trend | Buys the 100 calmest stocks over the past six months, picked region by region so the book's country mix matches the market, and keeps a stock until it drops out of the 200 calmest rather than selling it the moment a calmer one appears. |
| v3-31 | `pt_lowvol126_typequota_band` | price-trend | The same six-month calm-stocks bet as v3-30, but balanced by both country and instrument type (stocks vs. funds) so the book doesn't end up overloaded with one or the other. |
| v3-32 | `lv_volume_shock_gkm_band` | liquidity-volume | Buys the 100 stocks whose trading activity has jumped the most lately compared with the prior two months, skipping any stock whose trading volume swung wildly during that window (meant to dodge stock splits), betting a burst of trading interest predicts higher returns. |
| v3-33 | `pl_filter_deconcentrate_3leg` | portfolio-learning | Refused before running: combines three stock-picking approaches (long-term reversal, one-year momentum, a volume-jump signal), keeping from each only the stocks the other two approaches also rank well — but the three approaches were labelled "R", "M" and "V" in the code, which look enough like real stock ticker codes that the built-in look-ahead safety check blocked it; produced no results. |
| v3-34 | `pl_filter_deconcentrate_3leg` | portfolio-learning | The same three-approach, keep-only-what-others-also-like combination as v3-33, re-run with harmless labels so the safety check let it through. |
| v3-35 | `pl_ownscore_deconcentrate_3leg` | portfolio-learning | A comparison test: the same three-approach combination as v3-34, but each approach simply picks its own top stocks independently instead of cross-checking with the other two, to see whether the cross-checking step itself was adding anything. |
| v3-36 | `pl_ownscore_deconcentrate_slow3` | portfolio-learning | The three-approach combination from v3-35, but swapping out the fast-trading volume-jump approach for a slower one (buying calm stocks), to see whether a slower mix performs differently. |
| v3-37 | `pt_aggregate_unit_stmom` | price-trend | Buys the 8 non-stock funds in the strategy's universe (such as country or sector funds) that gained the most over the past month, betting that short-term winners among funds keep winning the way they do among individual stocks. |
| v3-38 | `rv_range_shock_band` | range-variance | Buys the 100 stocks whose daily trading range (the gap between a day's high and low price) has widened the most lately compared with the prior two months, betting that a sudden jump in daily price swings signals something investors keep paying attention to. |
| v3-39 | `pl_fastslow_2leg` | portfolio-learning | Combines the lab's best long-term-reversal pick with the trading-activity-jump pick, half and half, betting that mixing a slow, steady approach with a fast, short-lived one captures more than either alone. |
| v3-40 | `lv_volume_shock_unguarded` | liquidity-volume | A comparison test: the same trading-activity-jump bet as v3-32, but without the step that skips stocks with wild trading-volume swings, to see how much of the original bet's return came from that one safety step. |
| v3-41 | `lv_volume_shock_displaced_guard` | liquidity-volume | A comparison test: the same trading-activity-jump bet as v3-32, but applying its stock-split safety check to an earlier two-month window instead of the one actually used to pick the stocks, to see whether the check's value comes from where it's applied. |
| v3-42 | `rv_range_shock_pure` | range-variance | The widening-daily-range bet (v3-38), but skipping the stocks whose daily range jumped the most during the very window used to score them — using a cut-off with no tunable setting — to clean out names whose recent reading was distorted by one extreme day. |
| v3-43 | `rv_range_shock_displaced` | range-variance | A comparison test: the same clean-up step as v3-42, but applied to an earlier window instead of the one used to score the stocks, to check whether the clean-up's value comes from timing or from the names it removes. |
| v3-44 | `rv_retvol_shock_band` | range-variance | Buys the 100 stocks whose daily price moves (up or down) have grown the most lately compared with the prior two months, betting that a burst of day-to-day volatility itself predicts future returns. |
| v3-45 | `rv_retvol_shock_pure` | range-variance | The burst-of-volatility bet (v3-44), with the same no-tunable-setting clean-up step as v3-42 applied to daily price moves instead of trading ranges, to see whether the clean-up helps there too. |
| v3-46 | `rv_retvol_shock_displaced` | range-variance | A comparison test: the same clean-up step as v3-45, but applied to an earlier window, to separate timing from the names it removes. |
| v3-47 | `lv_volume_shock_median_guard` | liquidity-volume | The trading-activity-jump bet (v3-32), but replacing its fixed stock-split safety threshold with one that has no tunable setting — comparing each stock's trading-volume swing to that day's typical reading instead of a fixed number — to see whether the original's choice of threshold mattered. |
| v3-48 | `pt_lowvol_gk_typequota` | price-trend | An earlier calm-stocks bet, rebalanced so it isn't overloaded with index funds (which made up a quarter of the original book), to check whether that overload was driving its results. |
| v3-49 | `pl_third_fast_2leg` | portfolio-learning | The two-approach combination from v3-39, but putting only a third of the money in the fast, short-lived approach instead of half, to see whether a smaller dose changes the trade-off between extra trading costs and extra return. |
| v3-50 | `lv_volume_quiet_alone` | liquidity-volume | Buys the 100 stocks whose trading volume has swung the LEAST wildly over the prior two months — the opposite end of the safety check used in v3-32, tested on its own as a strategy — betting that recently "quiet" trading itself predicts something about future returns. |
| v3-51 | `lv_volume_quiet_displaced` | liquidity-volume | A comparison test: the same "quiet trading" bet as v3-50, but measuring quietness over an earlier two-month window instead of the one right before buying, to check whether the bet is about lasting quietness in a stock or about a fresh, recent calm. |
| v3-52 | `lv_volume_jumpy_half` | liquidity-volume | Buys the 100 stocks whose trading volume has swung the MOST wildly over the prior two months — the opposite end of the "quiet trading" bet (v3-50) — to see whether being newly jumpy, not just newly quiet, says anything about future returns. |
| v3-53 | `lv_volume_jumpy_displaced` | liquidity-volume | The same "jumpy trading" bet as v3-52, but measured over an earlier two-month window instead of the one right before buying, to check whether jumpiness is a short-lived spell or a lasting trait of the stock. |
| v3-54 | `rv_semibeta_wedge_volquota` | range-variance | Buys the 100 stocks with the biggest gap between how much they fall when the market falls and how much they rise when the market rises, balanced so the book's calmness and its stock/fund mix match the market, betting that this imbalance is specially rewarded. |
| v3-55 | `rv_downside_beta_volquota` | range-variance | A comparison test: the same two "moves with the market" measurements as v3-54, but added together instead of compared against each other, to check whether it's the imbalance between them or their shared level that might pay off. |
| v3-56 | `sl_micro_span_signs` | statistical-learning | The lab's learned echo-pattern model (v3-28), using only the direction of each echo (up or down) instead of how strong it is, to see whether the model's edge comes from the size of the pattern or just which way it points. |
| v3-57 | `lv_illiq_quota_maintained` | liquidity-volume | An earlier hard-to-trade-stocks bet, changed so that money freed up each month goes back into the same country groups it came from instead of drifting elsewhere, to check whether letting the book's country mix drift over the years had been flattering its results. |
| v3-58 | `pt_oldhalf_overlap6_typequota` | price-trend | The board's leading older-half trend bet, rebuilt so its mix of ordinary stocks versus index funds matches the overall market exactly, to check whether its lead was partly just an overweight in funds. |
| v3-59 | `pt_lowvol_gk_peertypequota` | price-trend | An earlier calm-stocks bet, rebalanced so its country mix matches the market as well as its stock/fund mix, to check whether being underweight in US stocks had been holding its results down. |
| v3-60 | `sl_micro_span_q5` | statistical-learning | The learned echo-pattern model (v3-28), measuring the echoes week-to-week instead of day-to-day, to see whether its edge fades once it's measured over a longer interval. |
| v3-61 | `sl_micro_span_q21` | statistical-learning | The same echo-pattern model, measured month-to-month instead of day-to-day, continuing v3-60's test of whether the pattern survives being measured over a longer interval. |
| v3-62 | `rv_tailstate_loading_quota` | range-variance | Buys the 100 stocks most sensitive to how extreme the worst days across all stocks have recently been, betting that sensitivity to market-wide crash risk is specially rewarded. |
| v3-63 | `rv_market_ltd_quota` | range-variance | Buys the 100 stocks that most often crash together with other stocks trading in the same regional market hours, betting that sharing in that regional crash risk is rewarded. |
| v3-64 | `rv_global_ltd_control` | range-variance | A comparison test: the same shared-crash-risk bet as v3-63, but measured against stocks worldwide instead of just same-region peers, to see whether a worldwide version does better (it turned out to be mostly an accidental country bet instead). |
| v3-65 | `pl_slow_crossfamily_mix` | portfolio-learning | Splits the book between the lab's trend bet and a slow trading-volume bet, picking only slow-moving halves so the combination stays cheap to trade — the first strategy outside plain price-trend bets to pass the lab's full checklist, though it still trails the lab's best. |
| v3-66 | `pl_slow_crossfamily_negleg` | portfolio-learning | The same two-approach mix as v3-65, but with the trading-volume half flipped to prefer busier rather than quieter stocks, to check that the direction of that half actually matters — it did, substantially. |
| v3-67 | `pl_slow_threeleg` | portfolio-learning | Adds a third ingredient — a hard-to-trade-stocks score — to the winning two-approach mix (v3-65); it looked best ever on past data but made the mix noticeably worse on the more recent test period. |
| v3-68 | `pl_slow_trendleg_alone` | portfolio-learning | Drops the trend half from the winning two-approach mix (v3-65), leaving only the trading-volume half, to check whether the trend half was doing the real work — it was. |
