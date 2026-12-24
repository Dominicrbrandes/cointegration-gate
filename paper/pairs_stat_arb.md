---
title: "Cointegration and execution timing in pairs trading: walk-forward evidence from seven U.S.-listed pairs"
author: |
  | Dominic Brandes\vspace{1em}
  | Department of Electrical and Computer Engineering, San Diego State University
  | dbrandes0746@sdsu.edu
date: "This version: December 2026"
geometry: margin=1in
fontsize: 11pt
papersize: letter
linkcolor: black
urlcolor: black
citecolor: black
bibliography: references.bib
csl: chicago-author-date.csl
link-citations: true
---

## Abstract

I test seven U.S.-listed pairs for cointegration in log-price space, and on each I evaluate a z-score mean-reversion strategy using walk-forward validation and realistic transaction costs. The pairs were chosen on economic grounds before any test was run. Two of them (GOOG/\allowbreak GOOGL and V/MA) classify as cointegrated under a ≥2-of-3 rule applied to the Engle-Granger, Johansen, and Phillips-Ouliaris tests. SPY/QQQ, included as a negative control, fails all three despite a level correlation of 0.997, because its log-spread trends instead of reverting. The evidence on the dual-class pair is mixed: Phillips-Ouliaris rejects decisively, Engle-Granger does not reject, and Johansen rejects at the pre-specified lag but not at the BIC-selected one.

Across twenty walk-forward folds GOOG/GOOGL earns a composite net Sharpe of 1.38. Its hedge ratio stays within a 0.09 range and 17 of 20 folds are positive. No other pair is more than two composite standard errors from zero. GOOG/GOOGL is more than four, before the adjustments below. The composite alone does not separate the cointegrated pairs from the rest, but its makeup does: removing each pair's two best folds costs GOOG/GOOGL a fifth of its result and GLD/GDX five-sixths.

Three things limit that headline. GOOG/GOOGL is the more cost-fragile of the two cointegrated pairs: it breaks even at 15.4 bps round-trip against V/MA's 26.1, because each trade on a tight spread captures little. The composite deflates to 0.82 against the full 84-cell selection budget, and it moves between 1.15 and 1.38 depending on which leg is the dependent variable in the hedge regression. Most important, 1.38 assumes each trade fills at the closing price that generated the signal. Daily changes in the GOOG/GOOGL spread are negatively autocorrelated (-0.19), and a one-day reversal rule with no parameters and no cointegration fit earns a higher gross Sharpe than the full pipeline under that assumption. With fills at the next open the composite is 0.57, which does not survive the full selection adjustment (approximate DSR 0.28), and the breakeven falls to 9.6 bps. In an event study, the entry rule shows no detectable difference in z-score decay from a placebo that enters at any extreme z. No placebo strategy was traded. Passing a cointegration test is not enough. The pair that passes it most clearly does not show an edge that survives realistic fills, and applying the gate fold by fold does not measurably improve results.

*Keywords:* pairs trading, cointegration, statistical arbitrage, walk-forward validation, transaction costs, deflated Sharpe ratio

*JEL classification:* G11, G12, G14, C32, C58

## 1. Introduction

Pairs trading depends on one statistical assumption: some linear combination of two asset prices is stationary, so the spread between them pulls back toward a mean even though each leg wanders on its own [@gatev2006; @avellaneda2010; @krauss2017]. That property is called cointegration [@engle1987], and high correlation is easy to mistake for it. Two assets can move together almost perfectly and still have no stationary spread between them. Correlation describes how returns move together, while cointegration is a property of the price levels, and a mean-reversion trade needs the second.

This study is about that difference. I take seven U.S.-listed pairs, fix the universe and the economic rationale for each before running any test, and ask two questions of each pair. Does it cointegrate? If it does, does the resulting edge survive realistic costs? The universe includes two pairs with a known expected answer. GOOG and GOOGL are two share classes of the same company, so they should cointegrate if anything does. SPY and QQQ are two broad-equity ETFs whose prices track each other almost exactly, which makes them look like an obvious candidate by correlation. What they share is overlapping market beta, which does not give a stationary spread, so they should fail. I use these two as a positive-control candidate and a negative-control candidate: if the pipeline gets them right, its verdicts on the ambiguous pairs are easier to trust. The controls make the design checkable. They do not establish the data-generating process, and Section 4.1 shows that the positive control does not in fact classify cleanly.

The method is conservative at the points where overfitting usually enters. Cointegration is judged by agreement across three tests with different small-sample properties, so no single p-value decides it. The signal's parameters come from a small grid fixed in advance. The headline performance number comes from walk-forward validation over the full sample, which re-selects parameters on every fold and so tests the selection step along with the strategy. I state the cost assumption and then sweep it, and I report every capacity figure as a participation limit, which says nothing about profitability at that size.

The study has four findings. First, correlation is not cointegration, and the two control pairs show it directly. Second, the composite Sharpe does not tell a stable relationship apart from a result that is really two lucky regimes; the per-fold walk-forward results and the stability of the hedge ratio do. Third, passing a cointegration test is not sufficient for a tradeable edge. Among the pairs that pass the gate, the edge that remains is limited by how wide the spread is, how often it offers an entry, and how much of each reversion trading costs consume. Fourth, most of GOOG/GOOGL's backtested edge depends on filling at the signal's own closing price and largely disappears one bar later (Section 4.10). This came out of checking the headline number.

## 2. Data and universe

The universe is seven U.S.-listed pairs. I committed them to `config.yaml` before testing, along with the rationale and the expected result for each. Five are nominally tradeable candidates. One is a borderline case (GLD/\allowbreak GDX), included because it should fail in an instructive way. One is an explicit negative control (SPY/\allowbreak QQQ): both legs are broad equity beta, and their correlation rounds to 1.00, but they have no cointegrating relationship in log-price space.

The economic rationale for each pair is short. GOOG/GOOGL are claims on the same company (GOOGL carries voting rights, GOOG does not), so they should cointegrate if anything does. V/MA share the same payment-network duopoly business model and macro drivers. XOM/CVX share commodity exposure and sector shocks. KO/PEP is the classic textbook pair with common demand drivers. HD/LOW is a home-improvement duopoly tied to the same housing and consumer cycle. GLD/GDX pairs bullion against gold miners, which are levered gold exposure with a leverage that is known to drift. QQQ is a tech-tilted, higher-beta fund that overlaps heavily with SPY, so the SPY/QQQ log-spread should trend with the technology sector's relative weight and not revert.

| Pair | Category | A-priori expectation |
|---|---|---|
| GOOG / GOOGL | Dual-class shares | Strongest cointegration case |
| V / MA | Payment networks | Likely cointegrated |
| XOM / CVX | Integrated oil | Plausible, regime-dependent |
| KO / PEP | Beverages | Often fails in modern data |
| HD / LOW | Home improvement | Borderline |
| GLD / GDX | Gold vs gold miners | Loose, unstable beta |
| SPY / QQQ | Negative control | Should fail all tests |

Prices cover 2014-04-03 through 2026-05-29. The start date is set by the creation of the GOOG (Class C) shares, the binding constraint on the length of the sample. Daily adjusted close comes from yfinance, with Stooq as a fallback, and is cached to parquet with the fetch date in the filename, so re-running on a different day cannot silently change earlier results. I do not forward-fill; any internal gap drops that bar from the pair through an inner join. The training-test split is 2022-12-31, which makes the test window the trending mega-cap bull market of 2023-2025 and its continuation into 2026. A market like that is hard on mean-reversion strategies, so the out-of-sample period is a hostile one by design. The walk-forward analysis adds the more regime-balanced pre-2023 history.

The cointegration tests, the cointegrating regression, the spread, the z-score signal, and per-bar P&L are all computed in log-price space, for four reasons. Log prices put both legs in proportional-return terms. Residual variance is approximately homoscedastic, so the small-sample power of Engle-Granger and Phillips-Ouliaris is not distorted. The cointegrating β is an elasticity, which does not depend on the price scale the way a dollar ratio does. And Δ(log-spread) approximates a log return, so it can be compared directly with round-trip costs quoted in basis points. Raw price levels are used only for the raw-price plots and for scaling capacity in dollars.

The inner join is taken across all seven pairs, so every pair has the same 3,057 daily bars over 2014-04-03 to 2026-05-29 with no missing observations, well above the configured minimum of 1,500.

## 3. Methodology

### 3.1 Cointegration: a three-test decision rule with diagnostics

A pair is classified as cointegrated if and only if at least two of three static tests reject the null of no cointegration at the 5% level. I chose the three tests because their small-sample power differs:

1. Engle-Granger residual ADF [@engle1987], run with each leg on the left-hand side (LHS) in turn and taking the worse of the two p-values, with p-values from the MacKinnon response surfaces [@mackinnon1996]. EG is the most widely used test, and running both orderings removes any dependence on which leg is regressed on.
2. Johansen trace [@johansen1991] with rank $r = 0$ as the null, a constant term, and one lag of differences; critical values follow @mackinnon1999. The lag was fixed at one difference in advance and not tuned. The finite-sample trace statistic is sensitive to that choice, so Section 4.1 checks every classification at lags one through four. Johansen has more power than EG when there are several cointegrating relations, which is not the case here, but it also treats the two legs symmetrically, with no LHS choice to make.
3. Phillips-Ouliaris Z\_t [@phillips1990] with a constant and no trend, a Bartlett kernel, and automatic bandwidth. PO is the most direct test of whether the residual is stationary in its own right.

I locked the ≥ 2-of-3 rule before running any test. Because the three tests have different power profiles, the classification does not depend on the small-sample behavior of any one of them. Where the tests disagree I report it: the cointegration table carries a "marginal" note for a pair whenever one of its three p-values is within 0.02 of the 5% threshold, or its Johansen statistic is within 1 of the 5% critical value.

I also compute a rolling 126-bar Engle-Granger p-value and report it as a stability diagnostic. It plays no part in the classification. Using it in the decision rule would need a threshold on the fraction of windows that reject, which is one more free parameter, so the classification rests on the static tests alone.

All three are full-sample tests, so the classification uses the whole 2014-2026 window, including periods that later serve as walk-forward out-of-sample blocks. This does not contaminate any reported P&L. The walk-forward in §3.5 runs on all seven pairs whatever their classification, and no fold's trading depends on the gate. What the full-sample gate does affect is which pairs the discussion concentrates on, so it is a selection effect on the narrative and not on the returns. Section 4.11 re-runs the gate on each fold using only data available before that fold trades.

### 3.2 Spread construction, hedge ratio, half-life

For each pair, I fit the cointegrating vector in the standard cointegration-based pairs framework [@vidyamurthy2004]: an OLS regression of one log leg on the other plus a constant ($y_t = \alpha + \beta x_t + \varepsilon_t$), on the training window only. The fitted α and β are applied unchanged to the test window. The spread is $s_t = y_t - \alpha - \beta x_t$.

I fit both LHS orderings and keep the one whose Engle-Granger residual ADF statistic is more negative, meaning the orientation with the more convincingly stationary residual. (Selecting on OLS AIC would be invalid here. The two orderings have different dependent variables, so their likelihoods are densities over different random variables and are not on a common scale.) This rule replaced an AIC criterion on 2026-07-24, after results had been seen, because AIC is not comparable across the two orderings. Under the accounting used at the time, the change moved GOOG/GOOGL from 1.28 to 1.29. The orientation is chosen using every bar available before the evaluation window opens: the full training window in the single split, and an expanding window that ends at each fold's out-of-sample boundary in the walk-forward. Neither uses future information. α and β, by contrast, are fit on a 504-day trailing window, and the difference is deliberate. The hedge ratio should follow structural drift, so it uses a recent window. The orientation is a binary choice that should not flip on recent noise, so it uses all available history. The expanding window matters because the two orderings are often nearly tied. On GOOG/GOOGL the median gap across fold training windows is 0.008 of ADF t-statistic. Selecting on the 504-day trailing window alone would let noise flip the orientation mid-run, which redefines the spread and forces an unwind at each flip. Section 4.8 reports what this sensitivity is worth in Sharpe terms. It is not negligible, which is why the criterion is specified so precisely.

The half-life follows the Ornstein-Uhlenbeck convention: fit $\Delta s_t = a + b\,s_{t-1} + \varepsilon_t$ on the training spread and set $\mathrm{HL} = -\ln 2 / \ln(1 + b)$. I report the raw half-life together with a value clipped to $[2, 252]$ trading days, which is the one later stages use. The clip keeps a pathological negative coefficient or a near-zero $b$ from passing through the signal and P&L modules as a numerical inf. Any pair whose clipped half-life hits the ceiling carries a \texttt{clipped\_\allowbreak at\_\allowbreak ceiling} annotation in the results that follow.

### 3.3 Signal: a pre-specified 12-cell grid

Entries and exits are decided by a rolling z-score state machine. The z-score is $z_t = (s_t - \mu_{t-1}) / \allowbreak\sigma_{t-1}$, where the rolling moments $\mu_{t-1}$ and $\sigma_{t-1}$ are computed through bar $t-1$ (\texttt{spread.\allowbreak shift(1).\allowbreak rolling(lookback)} in the code), so the rolling window cannot look ahead. The state machine goes flat → ±1 → flat: it enters long-spread when $z_t < -z_{\text{entry}}$ and short-spread when $z_t > +z_{\text{entry}}$, exits when $z$ crosses zero, and stops out when $|z_t| > z_{\text{stop}}$.

Re-entry after a hard stop is unrestricted, which affects turnover. After a stop-out the machine returns to flat and checks the entry condition again on the next bar. The z-score usually still exceeds $z_{\text{entry}}$ at that point, since the stop fires at $|z| > 3.5$ and entry triggers at 1.5, so the position is re-established immediately. One large excursion can therefore produce several entry-and-stop cycles, each paying a round trip. A different design would require a zero-crossing before re-arming. This one does not, so the reported trade counts and cost drag include whatever re-entry churn the sample produced, and I did not add a re-arm parameter after the fact.

The parameter grid has twelve cells: $z_{\text{entry}} \in \{1.5, 2.0, 2.5\}$, $z_{\text{stop}} = 3.5$, and a lookback of 15, 20, 30, or 40 bars (`entry_z`, `stop_z`, and `lookback` in `config.yaml`). The cell is selected by net training Sharpe at the 3 bps baseline cost. The grid is small on purpose. Large sweeps are where backtest overfitting enters [@bailey2014pseudo]. With the selection budget fixed at 7 pairs × 12 cells = 84 candidate configurations for the whole study, the multiple-testing exposure can be accounted for with a deflated-Sharpe correction [@bailey2014deflated].

### 3.4 Backtest convention and round-trip cost accounting

P&L is computed in log-return space because the analysis frame is in log-prices:

\begin{equation}
\pi_t = \text{position}_{t-1} \cdot (s_t - s_{t-1})
\end{equation}

The `shift(1)` on position means the decision made at the close of bar t-1 earns bar t's return, so a position never earns a return from before its signal. Round-trip costs are charged on $|\Delta \text{position}_t|$. A long-to-flat or flat-to-long change of 1 pays half the round trip in bps, and a long-to-short change of 2 pays the full round trip. Costs in basis points (1e-4) are subtracted from gross P&L in log-return space; the units match because Δ(log-spread) ≈ log-return. All Sharpe ratios in this paper are computed on daily net P&L unless labeled gross. The headline figures are annualized by √252, the convention in the pairs-trading literature. That factor assumes serially uncorrelated returns, which a mean-reversion strategy has no particular reason to satisfy, since it holds positions across multi-day reversion windows. Section 4.3 comes back to this. The small-sample caveats on Sharpe estimation apply most strongly to the per-fold figures, each computed on a 126-bar window.

Costs are charged per pair, not per leg. The 3 bps round-trip baseline is an institutional assumption: roughly half the spread on each leg of a mega-cap U.S.-listed name, plus commission at prime-brokerage rates, for an order that is small relative to displayed size. The charge the code applies is all-in across both legs of the pair. A flat-to-long move pays 1.5 bps in total and a long-to-short move pays 3 bps in total. Neither is scaled by the hedge ratio, so a reader should not multiply by $(1 + |\beta|)$ to recover the position's gross notional. A reader who prefers to apply the same buildup per leg can take the 6 bps row of Table 4 as the baseline. The cost sweep is there so that readers can apply their own cost assumption.

On execution timing, a position decided at the close of bar t-1 is assumed to fill at that same close, the price that generated the signal. This is the standard convention in vectorized backtests, and it is optimistic, because the closing price is not known until it is set. The effect of the assumption can be measured. Re-running the locked pipeline with fills moved one bar later gives a composite of 0.567 at the next open and 0.483 at the next close, against 1.375 as built. Almost all of that 0.892 decline comes from the overnight gap: 0.808 is lost between the same close and the next open, and only 0.084 more between the next open and the next close.

This assumption matters more than any other choice in the paper. Most of the decline happens between the signal close and the next open. That pattern is consistent with closing-price noise (Section 4.10). Daily data cannot separate that from a real short-lived reversal, or show what price a closing-auction order would get. I therefore treat the same-close composite as an upper bound and report the next-open figure next to it. Under next-open fills GOOG/GOOGL's breakeven cost falls from 15.43 bps to 9.63 bps.

No constant is fit on the test window. α and β are fit on the training window only, the σ in the z-score is a trailing rolling estimate at each bar, and the $(z_{\text{entry}}, \text{lookback})$ cell is selected on training Sharpe, so each pair's test window is used exactly once.

### 3.5 Walk-forward (refit-both) over the full history

The walk-forward runs over the 2014-2026 sample with a 504-day training block and a 126-day out-of-sample (OOS) block, stepping 126 days at a time. At each fold boundary both the cointegrating vector (α, β) and the $(z_{\text{entry}}, \text{lookback})$ cell are refit on the trailing 504-day window and applied to the next 126-day OOS window. This gives twenty folds. Scored dates run from 2016-04-05 to 2026-04-13. The last 33 bars do not fill a complete OOS block and are not traded.

I refit both the cointegrating vector and the signal cell at every fold. What walk-forward adds to a single train-test split is that it repeats the parameter selection on each fold, every time against a fresh out-of-sample block. The OOS blocks are disjoint, so the per-fold OOS Sharpes are close to independent draws. The training windows are not: at 504 days stepping by 126, consecutive windows overlap by 378 days, so the cells selected on consecutive folds are serially dependent. The stability of the modal cell reported in §4.3 is therefore evidence that the selection surface changes slowly, and should not be read as twenty independent votes. If the edge is real, most folds pick a similar cell and the composite Sharpe holds up. If the result is overfit, each fold picks a different "best" cell and the composite collapses. Fixing the cell at its stage-3 training-window value would remove the selection step from the procedure that is meant to test it. It would also introduce mild look-ahead into the pre-2023 folds, because the stage-3 cell was chosen with knowledge of the entire 2014-2022 window, so trading it across those years is not out of sample.

Within each fold the rolling z-score is computed on the training and OOS bars together, so the OOS block starts with rolling statistics already warmed up on the end of the training window. The position state machine runs on the OOS bars alone, so the position resets to flat at every fold boundary. This is consistent with refitting both: any position held under the old fit is unwound, and re-entry happens under the new spread definition.

Refitting at each fold also determines how the composite P&L has to be assembled. Gross P&L is differenced within each fold, on that fold's own spread series, and the pieces are then concatenated. It is never differenced across a fold boundary. The spread on each side of a boundary is defined under a different (α, β), so the difference between them is a change of model and says nothing about a move in the market. The first OOS bar of each fold has no predecessor inside its own fold and the book starts flat, so that bar contributes no gross P&L. Costs are charged on the concatenated position series, so the unwind at a boundary is a real charge: where one position closes and the opposite one opens, the strategy pays a full round trip. If the next fold opens in the same direction on its first bar, the concatenated series shows no change and no cost is charged. Charging a full unwind and re-entry there moves no composite by more than 0.002. An earlier internal version of the code differenced the concatenated spread across fold boundaries, which books the change in (α, β) at each refit as P&L. That inflated the composites of pairs with unstable hedge ratios (KO/PEP read +0.54 instead of -0.02). I corrected it before the paper was first posted, and `CHANGELOG.md` has the details.

The cost-sweep module includes a reproducibility check. It re-derives the per-fold positions from the saved walk-forward JSON and verifies that the composite net Sharpe at the 3 bps baseline matches the stage-4 output to within 1e-6 for all seven pairs. Any mismatch stops the run.

### 3.6 Cost sweep, capacity, signal-decay

For the cost sweep I hold the locked stage-4 cells fixed and re-evaluate the composite OOS net Sharpe at round-trip costs of 0, 2, 4, 6, 8, 10, 12, 15, 20, 25, 30 basis points. The breakeven is the round-trip cost at which the composite net Sharpe crosses zero, found by bisection on the [0, 60] bps interval.

Holding the cells fixed while the cost varies shows how sensitive the pipeline as built is to a wrong cost assumption, which is the question I want answered. Re-selecting the cells at each cost level would re-optimize against the variable being tested. The curve would be smoother and more flattering, and it would answer a different question: what the best pipeline is at each cost.

Capacity is reported as a participation ceiling: the AUM at which the average per-trade leg notional reaches a 1%-of-ADV participation limit on the smaller of the two legs. In the unit-spread book convention used throughout, holding `position = +1` is long $1 of leg `y` and short $|β| of leg `x` in dollar notional. The hard cap is therefore:

\begin{equation}
K_\text{max} = \min\!\left( 0.01 \cdot \text{ADV}_y,\; \frac{0.01 \cdot \text{ADV}_x}{|\beta|} \right)
\end{equation}

ADV is the 20-day mean of (unadjusted close × volume) ending 2026-06-05, one week after the price window, so the ceiling reflects current liquidity and not historical liquidity. I use the median canonical β across walk-forward folds so that the capacity number does not depend on β drift from fold to fold.

Every capacity number in this paper is a participation ceiling. Above the reported AUM the average trade exceeds the 1%-ADV participation limit on the binding leg. That describes the strategy's footprint in the market. It does not say whether the edge persists at that size, and I keep the two claims separate throughout.

The signal-decay analysis follows the event-study approach [@mackinlay1997]. A rule entry is a state-machine transition from flat to non-flat on the concatenated walk-forward OOS position series, not within each fold separately. (A fold boundary where one position closes and the opposite one opens therefore adds turnover but no entry; see Appendix C.) A placebo entry is any bar where $|z|$ exceeds the fold's selected $z_{\text{entry}}$, whatever the state. For each event I collect the sign-aligned z-score over a window of [-10, +60] trading days. The alignment flips the sign so that all entries point the same way, and if the spread mean-reverts the path after entry should head toward zero. The mean curve across events is shown with a 95% percentile confidence interval from a stationary block bootstrap [@politis1994], the dependent-data extension of Efron's [-@efron1979] resampling procedure (B = 2000 resamples, geometric mean block length 10 events). I overlay a closed-form Ornstein-Uhlenbeck baseline, $\mathbb{E}[z(t) \mid z(0)] = z(0) \cdot e^{-t \ln 2 / \mathrm{HL}}$, computed from each event's fold-specific training-window half-life and actual entry z-score, as a reference for what a clean mean-reverter would do.

A criterion fixed in advance governs the rule-versus-placebo comparison. I write "the rule beats placebo" only if the bootstrap CI bands for the rule and the placebo are disjoint over a contiguous post-entry interval of at least five trading days. If the bands overlap, I write "indistinguishable at this sample size" and report the longest interval of separation. Section 4.6 gives the reasoning.

Rule entries are by construction a subset of the extreme-z placebo population, so I also run the same criterion against a disjoint placebo: the extreme-z bars that are not rule entries. That comparison has no sample overlap, but the gap between the mean curves is still the nested gap rescaled, so it is not separate evidence (Section 4.6).

## 4. Results

### 4.1 Cointegration classification: correlation is not cointegration

Two of the seven pairs classify as cointegrated under the locked ≥ 2-of-3 rule: GOOG/GOOGL and V/MA. Table 1 gives the three static tests and the rolling-EG diagnostic.

\begin{center}
\begin{minipage}{\linewidth}
\centering
\textbf{Table 1.} Cointegration classification, full sample 2014-2026.

\vspace{0.4em}
{\footnotesize
\setlength{\tabcolsep}{3pt}
\begin{tabular}{lrrrlclr}
\toprule
Pair & EG p & Johansen trace & PO p & Tests passing & Decision & Marginal & Rolling EG \% \\
\midrule
GOOG / GOOGL & 0.277 & 16.98 & 0.003 & 2 (Joh, PO) & cointegrated & none & 24.4\% \\
V / MA       & 0.043 & 15.05 & 0.039 & 2 (EG, PO)  & cointegrated & EG, PO, Joh &  5.3\% \\
XOM / CVX    & 0.785 &  5.39 & 0.757 & 0           & not cointegrated      & none &  4.6\% \\
KO / PEP     & 0.940 &  5.49 & 0.954 & 0           & not cointegrated      & none &  3.1\% \\
HD / LOW     & 0.218 & 13.15 & 0.169 & 0           & not cointegrated      & none &  2.6\% \\
GLD / GDX    & 0.090 & 15.47 & 0.064 & 0           & not cointegrated      & PO, Joh &  6.2\% \\
SPY / QQQ    & 0.425 &  8.39 & 0.246 & 0           & not cointegrated (NC) & none &  7.6\% \\
\bottomrule
\end{tabular}
}
\end{minipage}
\end{center}

*EG p is the worse of the two LHS orderings. The Johansen trace 5% critical value is 15.49 for all pairs. The Marginal column applies the §3.1 rule mechanically: a test is flagged when its p-value sits within 0.02 of the 5% threshold, or when the Johansen statistic sits within 1 of its critical value. Rolling EG % is the fraction of rolling 126-bar windows in which EG rejects at 5%, a stability diagnostic, not a classification input.*

The Marginal column matters most on the V/MA row. That pair clears the ≥ 2-of-3 gate with all three tests borderline at once: EG is 0.007 from the threshold, PO is 0.011 from it, and Johansen is 0.44 below its critical value. The Decision column alone does not show this.

Three results in the table need comment.

First, SPY/QQQ, the negative control, passes any correlation screen and fails cointegration cleanly. The Pearson correlation is 0.93 for daily log returns and 0.997 for levels, so a correlation-based screen would flag this pair as a candidate. None of the three cointegration tests rejects the null at 5%. The EG p-value is 0.425, and the rolling-EG fraction is 7.6%, in line with the other non-cointegrated pairs and far below the dual-class pair's 24.4%. The log-spread visibly trends, and the reason is structural. QQQ is a tech-tilted, higher-beta fund that overlaps heavily with SPY, and the difference in leverage drifts with the technology sector's weight in the broad market, so a constant β is unlikely to give a stationary spread. A pair with a correlation of nearly 1 fails all three tests on the same data and with the same code that detects cointegration in the dual-class pair.

Second, GOOG/GOOGL fails Engle-Granger but passes Johansen and Phillips-Ouliaris. This looks like a case of EG's well-documented low power in finite samples, and it is the strongest argument in the paper for using three tests. A single-LHS EG run on the dual-class pair would have classified the positive-control candidate as not cointegrated, which is the false negative the decision rule is designed to avoid. That inference needs care, though, because the obvious version of it is circular. GOOG/GOOGL is not required to cointegrate. The two classes carry different voting rights and the premium can drift, which is my own explanation for the EG failure below. So the EG non-rejection is evidence about EG's finite-sample power only if one assumes the relationship is there, and a control is supposed to test that assumption, not supply it. The two more powerful tests do reject: PO at p = 0.003, and the Johansen trace at 16.98 against a 5% critical value of 15.49, a clear pass at 1.49 above the threshold. The rolling-EG diagnostic at 24.4% shows that the pair rejects EG often, just not on the full-sample static run. That is consistent with a cointegrated relationship whose full-sample t-statistic happens to fall short of the critical value. The likely economic cause of the full-sample miss is the GOOGL voting premium. It drifted over multi-year stretches of the sample (down over 2017-2019, up over roughly 2023-2026) instead of oscillating around a fixed level, and Alphabet's buyback program is one plausible driver of that drift. A slow trend in a very tight spread can make the full-sample ADF statistic less negative even when shorter windows reject, which is the pattern the rolling diagnostic shows.

This verdict has one weak point. The Johansen rejection for GOOG/GOOGL holds only at the pre-specified single lag. At two, three, and four lagged differences the trace statistic falls to 14.3, 12.6, and 11.9, all below the 15.49 critical value, and both BIC and HQIC select two lags on this pair. At the selected lag GOOG/GOOGL would pass only Phillips-Ouliaris (p = 0.003), one test short of the ≥ 2-of-3 rule. The reported classification therefore rests on two votes, the locked lag-1 Johansen pass and the decisive PO rejection. The 24.4% rolling-EG fraction is a diagnostic and is not part of the decision. This is the one place in the study where the dual-class verdict depends on the lag. No other pair's classification changes across lags one through four, so the problem is limited to this one Johansen statistic and does not affect the gate as a whole.

Third, GLD/GDX and V/MA are the marginal cases, in opposite directions. V/MA passes EG at p = 0.043 and PO at p = 0.039, both marginal, while its Johansen trace of 15.05 is just below the 15.49 critical value (a marginal fail). The pair clears the ≥ 2-of-3 gate, but only barely. GLD/GDX is the reverse: EG at p = 0.090 (fail), Johansen trace at 15.47 against 15.49 (marginal fail), and PO at p = 0.064 (marginal fail). None of the three tests rejects at the locked 5% level, so GLD/GDX does not classify as cointegrated. Its single-split backtest later in the paper ranks first, but this ranking does not hold up in the walk-forward, where two folds carry most of the composite (Section 4.3). A high Sharpe does not validate a result.

Four of the candidate pairs fail (XOM/CVX, KO/PEP, HD/LOW, GLD/GDX). For these names an obvious economic link does not produce a cointegrated log-spread on this window. KO/PEP is the standard example in introductory pairs-trading texts, and its Engle-Granger and Phillips-Ouliaris p-values are 0.94 and 0.95. It is not a tradable pair in 2014-2026.

### 4.2 Single-split (in-sample / 2023-2026 OOS) backtest

\begin{center}
\begin{minipage}{\linewidth}
\centering
\textbf{Table 2.} Single-split backtest, all seven pairs. Sharpes are net of the 3 bps baseline round-trip cost.

\vspace{0.4em}
{\footnotesize
\setlength{\tabcolsep}{4pt}
\begin{tabular}{lrrrrrrrrr}
\toprule
y \(\sim\) x & \(\beta\) & HL (days) & \(z_{\text{entry}}\) & LB & Entries (tr) & Entries (te) & Train S & Test S & Test AnnRet \\
\midrule
GOOGL\textasciitilde GOOG & 0.976 &  25.7         & 1.5 & 20 & 168 & 66 & 1.38 & \phantom{$-$}0.40 & \phantom{$-$}+0.7\% \\
V\textasciitilde MA       & 0.844 &  60.7         & 1.5 & 20 & 155 & 61 & 0.69 & \phantom{$-$}0.57 & \phantom{$-$}+4.7\% \\
XOM\textasciitilde CVX    & 0.647 & 252 (clipped) & 2.5 & 15 & 109 & 36 & 0.48 & \phantom{$-$}0.14          & \phantom{$-$}+1.4\% \\
PEP\textasciitilde KO     & 1.259 &  45.1         & 1.5 & 30 & 109 & 39 & 0.44 & $-$0.51                    & $-$7.5\%            \\
HD\textasciitilde LOW     & 0.953 & 122.1         & 2.5 & 15 &  99 & 36 & 0.44 & $-$0.60                    & $-$5.0\%            \\
GDX\textasciitilde GLD    & 1.468 &  55.1         & 1.5 & 15 & 157 & 66 & 0.25 & \phantom{$-$}0.98 & +17.1\% \\
QQQ\textasciitilde SPY    & 1.454 & 122.3         & 2.0 & 15 & 144 & 52 & 0.36 & $-$0.34                    & $-$1.9\%            \\
\bottomrule
\end{tabular}
}
\end{minipage}
\end{center}

*The LHS ordering is the one selected by the §3.2 criterion on the training window, which is why four rows read in the reverse direction from the pair label. XOM/CVX's half-life is clipped to the 252-day ceiling from a raw OU fit of 408.7 days; the clip is masking a spread that does not revert on this window, not a marginally slow one. The entry columns count trade entries, not observations: the underlying windows hold 2,203 and 854 daily bars for every pair. β is the raw regression coefficient under the retained orientation, so it is not directly comparable to the canonical β under the opposite orientation quoted in §4.8, where 1/1.0241 ≈ 0.976.*

The single-split OOS window (2023-01-03 to 2026-05-29, 854 bars) is the hardest test the universe gets. It covers the trending mega-cap bull market of 2023-2025 and its continuation into 2026, conditions that work against mean reversion. Four pairs have a positive net OOS Sharpe: GLD/GDX at 0.98, V/MA at 0.57, GOOG/GOOGL at 0.40, and XOM/CVX at 0.14. The other three are KO/PEP at -0.51 and HD/LOW at -0.60, two of the pairs that failed the gate, and the SPY/QQQ control at -0.34.

Two features of Table 2 are taken up again in the walk-forward section. First, on the single-split test alone GLD/GDX would rank as the strongest tradeable pair in the universe by a wide margin, with a 0.98 net OOS Sharpe on a +17.1% annualized return, more than double GOOG/GOOGL's Sharpe. Section 4.3 shows that this ranking does not hold up in the walk-forward, where two folds carry most of the composite. Second, GOOG/GOOGL's OOS Sharpe of 0.40 is modest and well below its training Sharpe of 1.38. The walk-forward over the full history gives a fuller picture.

### 4.3 Walk-forward (refit-both): stable relationship vs regime luck

Each pair is run through twenty walk-forward folds over the full 2014-2026 history, refitting both the hedge ratio and the cell at each fold. The composite net Sharpe is the natural summary, but the shape of the per-fold distribution and the stability of β across folds are what distinguish a stable relationship from regime luck. (One qualification, developed in §4.7: on one pair the β range and the β ratio disagree, and where they do the ratio is the one to read.) A β that is stable across folds is independent evidence that the cointegrating relationship is structural, and a β that drifts suggests the composite Sharpe is an average over different regimes. For GOOG/GOOGL this check is weaker than it looks, because two share classes of one company should trade at a ratio near 1 whatever the regression does.

\begin{center}
\begin{minipage}{\linewidth}
\centering
\textbf{Table 3.} Walk-forward (refit-both), twenty folds per pair, 2014-2026.

\vspace{0.4em}
{\footnotesize
\setlength{\tabcolsep}{4pt}
\begin{tabular}{lcrrrrrrrr}
\toprule
Pair & Coint & \(S_\text{net}\) & AnnRet & \% folds + & S std & \(\beta\)-rng & LHS sw. & BE (bps) & Cap (\$M) \\
\midrule
GOOG / GOOGL   & Yes & \phantom{$-$}1.38 & \phantom{$-$}+2.4\% & 85\% & 1.50 & 0.09  & 2 & 15.4 & 84.2 \\
V / MA         & Yes & \phantom{$-$}0.37 & \phantom{$-$}+2.6\% & 65\% & 1.45 & 0.85  & 1 & 26.1 & 20.7 \\
XOM / CVX      & No  & $-$0.12           & $-$1.5\%            & 45\% & 1.23 & 3.67  & 5 &  0.0 & 14.8 \\
KO / PEP       & No  & $-$0.02           & $-$0.2\%            & 50\% & 1.09 & 14.85 & 6 &  1.0 & 12.1 \\
HD / LOW       & No  & $-$0.33           & $-$4.1\%            & 50\% & 1.20 & 1.28  & 1 &  0.0 & 6.8 \\
GLD / GDX      & No  & \phantom{$-$}0.35 & \phantom{$-$}+5.2\% & 65\% & 1.60 & 0.82  & 1 & 50.9 & 25.0 \\
SPY / QQQ (NC) & No  & $-$0.14           & $-$0.9\%            & 60\% & 1.57 & 0.47  & 5 &  0.0 & 363.7 \\
\bottomrule
\end{tabular}
}
\end{minipage}
\end{center}

*$S_\text{net}$ is the composite out-of-sample net Sharpe; S std is the standard deviation of the twenty per-fold Sharpes; β-rng is the max-minus-min canonical hedge ratio across folds; BE is the breakeven round-trip cost. AnnRet is the annualized net return on the composite OOS series at 3 bps. LHS sw. counts how many times the §3.2 orientation criterion switched across the twenty folds. A breakeven of 0.0 means the composite is already at or below zero at zero cost. Cap is the 1%-ADV participation ceiling in millions of dollars, a participation ceiling, not a profitability ceiling (see §4.5). Composite P&L is differenced within each fold (§3.5).*

The dispersion column needs a benchmark. A Sharpe estimated on a 126-bar window and annualized by √252 has a standard error of approximately √(252/126) ≈ 1.41 under the null of no edge. Every per-fold std in Table 3 is between 1.09 and 1.60, so on its own that column cannot be told apart from noise for any of the seven pairs. I report it for completeness. The evidence in Table 3 that does discriminate is the β-range column, together with the shape of the per-fold distribution in Figure 1. The same benchmark applies to the composite. With 2,520 concatenated OOS bars the null standard error is √(252/2520) ≈ 0.32, so only GOOG/GOOGL's 1.38 is more than two standard errors from zero (at next-open fills it is 0.57; Section 4.10 discusses its significance).

Daily net P&L on the GOOG/GOOGL composite is negatively autocorrelated ($\rho_1$ = -0.161). Section 4.10 shows that this is consistent with noise in closing prices, so I do not apply an autocorrelation adjustment to the Sharpe. The naive √252 figure is used throughout.

Figures 1 and 2 compare GOOG/GOOGL with GLD/GDX, the pair whose strong single-split result the walk-forward is meant to examine.

![Per-fold out-of-sample net Sharpe across the twenty walk-forward folds. Filled bars are positive folds, open bars are negative; the dashed line marks the composite net Sharpe. Panel A: GOOG/GOOGL is positive in 17 of 20 folds with no single carrier; the negative folds are the COVID crash (fold 7) and the recent trending regime (folds 16 and 18). Panel B: GLD/GDX's composite is carried by two folds (fold 9 at +4.28, fold 14 at +3.54); the rest of the distribution is centered roughly on zero with a single severe negative (fold 4 at -2.99).](../figures/stage5/per_fold_sharpe_panel.png){ width=100% }

![Per-fold canonical hedge ratio β. Identical y-axis on both panels; the shaded band spans each panel's min-max range and the dotted line marks β = 1. Panel A: GOOG/GOOGL's β sits in a 0.09-wide band around 1.0 across the full twelve-year history; the hedge ratio stays close to 1, as expected for two share classes of one company. Panel B: GLD/GDX's β drifts from 0.24 to 1.06 across folds, a more than fourfold swing reflecting the regime-dependent leverage of the miners-to-bullion relationship; the composite Sharpe is therefore a mean over fundamentally different relationships.](../figures/stage5/per_fold_beta_panel.png){ width=100% }

GOOG/GOOGL has the highest composite net Sharpe (1.38) and the tightest β-range (0.09) in the universe. Seventeen of its 20 folds are positive, and no single fold carries the result. The three negative folds are the COVID crash (fold 7, S = -1.19) and the recent trending regime (folds 16 and 18). Without the two largest positive folds (5 at +4.30, 11 at +3.43) the composite over the remaining 18 folds is 1.08, so the result loses roughly a fifth of its size when its two best folds are removed. The selected cell is (1.5, 15) on 45% of folds, and the other selections cluster in the short-lookback / extreme-entry region; they neither pin to one cell nor scatter across the grid. The stage-3 training-window selection of (1.5, 20) is inside that cluster.

Sharpe alone is a poor summary of a strategy with a stop, so I also report the composite's distribution and drawdown. On GOOG/GOOGL's 2,520 daily net observations the maximum drawdown is 2.75 percentage points, the worst single day loses 0.94 and the best gains 0.82, and the distribution is close to symmetric (skew +0.22) with fat tails (kurtosis 13.7). The near-symmetry is worth checking because a mean-reversion rule with a hard stop can produce a high Sharpe from many small gains and rare large losses, which would show up as strongly negative skew. Neither cointegrated pair shows it. V/MA's worst drawdown is 13.0 points and its skew is -0.35, which is mild. The annualized volatility of the GOOG/GOOGL composite is 1.8%, so the 2.75-point drawdown is about 1.5 times annual volatility.

GLD/GDX is the counterexample. Its composite net Sharpe is 0.35, but the per-fold results show where that number comes from. Fold 9 (2020-10 to 2021-04) has an OOS Sharpe of +4.28 and fold 14 (2023-04 to 2023-10) has an OOS Sharpe of +3.54. GLD fell about 9% in each of the two windows. Together those folds carry almost the whole composite: without them it falls to 0.06, against GOOG/GOOGL's 1.08 under the same treatment. GOOG/GOOGL keeps four-fifths of its composite when its two best folds are removed, and GLD/GDX keeps a sixth. This is the sharpest contrast in the cross-section. The per-fold OOS Sharpe std is 1.60, close to GOOG/GOOGL's 1.50, but the distribution behind it is different: two large positives against seven negative folds, where GOOG/GOOGL has positives spread across most folds. The β-range is 0.82, with the canonical hedge ratio drifting between 0.24 and 1.06 across the twenty folds. The relationship between miners and bullion depends on the regime. In a simple model with fixed extraction costs, a miner's profit becomes less sensitive to the gold price as gold rises above costs, and more sensitive as that margin narrows. The cointegration tests caught this in Section 4.1 by failing GLD/GDX on the full sample.

The walk-forward composite is well above the single-split test result for GOOG/GOOGL (1.38 against 0.40), below it for V/MA (0.37 against 0.57), and well below it for GLD/GDX (0.35 against 0.98).

The remaining non-cointegrated pairs are at or below zero. KO/PEP has a composite of -0.02. Its canonical hedge ratio ranges over 14.85, from -10.88 to +3.98, and its orientation criterion switched six times in twenty folds. This is what a regression produces when there is no stable cointegrating vector to estimate and the fit follows noise. XOM/CVX (five switches, β-range 3.67) at -0.12 and SPY/QQQ (five switches) at -0.14 are in the same category. HD/LOW, with one switch, is simply negative at -0.33.

The negative control behaves as it should. SPY/QQQ's composite is -0.14, well within one standard error (0.32) of zero, and it stays within about one standard error of zero under every orientation convention in §4.8, as expected for a pair with no cointegrating relationship.

### 4.4 Cost sweep and breakeven

![Cost-fragility under fixed stage-4 cells. The cells are held at their walk-forward train-window selection; only the round-trip cost varies in the P&L re-computation, so the curve answers "how fragile is the as-built pipeline to a wrong cost assumption" rather than "what is the optimal pipeline at this cost." Dotted verticals mark each pair's breakeven cost (15.4 and 26.1 bps); the light vertical marks the 3 bps baseline assumption.](../figures/stage5/cost_sweep__cointegrated.png){ width=85% }

\begin{center}
\begin{minipage}{\linewidth}
\centering
\textbf{Table 4.} Composite walk-forward net Sharpe as a function of the assumed round-trip cost, cells held at their as-built stage-4 selection.

\vspace{0.4em}
{\footnotesize
\setlength{\tabcolsep}{6pt}
\begin{tabular}{lrr}
\toprule
Cost (bps) & GOOG/GOOGL \(S_\text{net}\) & V/MA \(S_\text{net}\) \\
\midrule
0          & \phantom{$-$}1.69 & \phantom{$-$}0.41 \\
2          & \phantom{$-$}1.48 & \phantom{$-$}0.38 \\
4          & \phantom{$-$}1.27 & \phantom{$-$}0.35 \\
6          & \phantom{$-$}1.05 & \phantom{$-$}0.32 \\
8          & \phantom{$-$}0.83 & \phantom{$-$}0.29 \\
10         & \phantom{$-$}0.61 & \phantom{$-$}0.26 \\
12         & \phantom{$-$}0.38 & \phantom{$-$}0.22 \\
15         & \phantom{$-$}0.05 & \phantom{$-$}0.18 \\
20         & $-$0.51           & \phantom{$-$}0.10 \\
25         & $-$1.04           & \phantom{$-$}0.02 \\
30         & $-$1.56           & $-$0.06 \\
\midrule
Breakeven  & 15.4 bps & 26.1 bps \\
\bottomrule
\end{tabular}
}
\end{minipage}
\end{center}

The two cointegrated pairs differ sharply in how they respond to costs. GOOG/\allowbreak GOOGL has 4.1× the gross Sharpe of V/MA (1.69 vs 0.41) but only 0.59 of its cost tolerance: it loses about 0.108 of Sharpe per basis point of round-trip cost, against 0.016 for V/MA. The reason is the width of the spread. GOOG/GOOGL trades a very tight one (the σ of its log-spread on the training residuals is roughly 0.003), so each round trip captures a small log return and a fixed cost in basis points takes a large share of it. V/MA's spread is wider and its log return per trade is larger, so the same cost is a smaller fraction of each trade.

The breakevens can be checked by arithmetic. Realized gross capture averages 15.43 bps per round trip for GOOG/GOOGL and 26.14 bps for V/MA, over 197 and 111 round trips respectively in the composite OOS series. These equal the two breakeven figures, as they must: the breakeven cost is by construction the round-trip charge that uses up the whole of the average round-trip capture. Under next-open fills the breakevens are 9.6 bps for GOOG/GOOGL and 17.3 bps for V/MA (Section 4.10).

Appendix C reconciles the trade counts and gives the share of round trips that are immediate re-entries after a stop.

A back-of-envelope estimate from a 1.5σ entry on a log-spread σ of 0.003 gives roughly 45 bps per trade if every trade reverted fully to the mean. That overstates GOOG/GOOGL's realized capture by a factor of three, for three reasons: trades exit on a zero-crossing of a rolling mean that may have moved since entry, some are stopped out at $|z| > 3.5$ and re-entered immediately (§3.3), and fold boundaries force unwinds.

GOOG/GOOGL, the strongest cointegration case in the universe, is therefore the more cost-fragile of the two cointegrated pairs. Strong statistical evidence of mean reversion does not imply an edge that survives realistic costs. Here the two pull in opposite directions: the tighter the relationship, the smaller the mispricing available on each trade.

### 4.5 Capacity

Three numbers bound the economics of GOOG/GOOGL under the same-close convention: an $84.2M participation ceiling at 1% of ADV on the binding leg (GOOG), a 15.4 bps breakeven, and a +2.4% annualized net return at 3 bps.

- Liquidity is not the constraint. Combined daily dollar volume across GOOG and GOOGL is about $20B, and one leg at the ceiling is 0.41% of that, or about 0.8% counting both legs.
- The per-dollar edge is thin. At the ceiling, 2.4% is about $2.1M of expected P&L per year. Under next-open fills (Section 4.10) the return is 1.3%, about $1.1M.
- The result is fragile to costs and fills. Moving from 3 to 8 bps costs 40% of the composite (1.38 to 0.83). Moving the fill to the next open costs 59% (1.38 to 0.57).

The capacity figure is a participation ceiling, not a profitability claim. Above it the average trade exceeds 1% of ADV on the binding leg. It says nothing about whether the edge persists at that size.

### 4.6 Signal-decay event study: the rule does not beat extreme-z placebo

Pooled across GOOG/GOOGL and V/MA, the walk-forward produces 307 rule entries (196 from GOOG/\allowbreak GOOGL, 111 from V/MA) and 911 placebo events over the same OOS windows (523 from GOOG/\allowbreak GOOGL, 388 from V/MA). The placebo population is every OOS bar where $|z|$ exceeds the fold's selected $z_{\text{entry}}$, whatever the state. Of the three plausible placebos (sign-randomized, pair-permuted, extreme-z-without-rule) this is the most stringent, because it isolates what the state machine and exit logic add beyond the entry signal itself. One consequence of the design is that rule entries are a subset of the placebo population, so the two samples overlap and their mean curves are mechanically correlated. The overlap biases the comparison toward similarity. I therefore run the same test against a disjoint placebo, the 604 extreme-z bars that are not rule entries, which removes the overlap.

![Pooled signal-decay event study, GOOG/GOOGL + V/MA. Aligned z-score (sign-flipped so all entries point up; 0 = mean-reverted) over a [-10, +60] trading-day window around entry. The solid line is the rule mean with its 95% CI as the shaded band; the dashed line is the placebo mean with its 95% CI as the hatched band (both CIs from a stationary-block bootstrap, B = 2000, mean block length 10 events). The dotted curve is the closed-form OU baseline from each event's fold-specific training-window half-life (the 504-bar fold fit, not the pair-level fit in Table 2), the "clean mean-reverter" reference. The rule and placebo bands overlap throughout the post-entry window.](../figures/stage5/event_study__pooled.png){ width=85% }

The rule's mean path after entry cannot be distinguished statistically from the placebo's. The 95% CI bands overlap throughout the [0, +60] post-entry window, and the longest contiguous run of separation is zero days. The largest absolute gap between the two mean curves is 0.179 in aligned-z units, against a mean entry magnitude of 2.61, which is well within the per-event variation the bootstrap captures. The pattern in the gap (the rule slightly more reverted at t+5 and t+10, slightly less at t+20) has a mechanical explanation. The placebo population includes consecutive bars deep into the same z excursion, which tilts it toward bars where reversion has already started, while the rule enters on the first extreme bar of each excursion. At this sample size the pattern cannot be separated from noise.

The disjoint placebo addresses the overlap directly. Restricting the comparison population to the 604 extreme-z bars that are not rule entries removes the nesting, and the pre-specified criterion gives the same verdict: the longest contiguous CI-band separation is zero days and the maximum gap between mean curves is 0.270 aligned-z units. The 0.270 is not separate evidence. The rule entries are part of the full placebo population, so it is just the nested gap rescaled: 0.179 × 911/604 = 0.270.

The entry rule shows no detectable difference in z-score decay from the placebo on these pairs. No placebo strategy was traded, so this is not a comparison of P&L. Both the rule and the placebo revert quickly after entry: half of the entry z-score is gone in 3 to 4 days. That is much faster than the OU baseline, because conditioning on an extreme z selects states that are about to revert. The reversion comes from the spread, and the rule's timing does not add to it.

Applied to the single-pair GOOG/GOOGL panel, the same criterion reaches the same verdict: 196 rule entries vs 523 placebo events, longest CI-band separation again zero days, maximum mean-curve gap 0.181 aligned-z units. GOOG/GOOGL supplies 196 of the 307 pooled rule entries, so the pooled curve is largely this pair's curve.

### 4.7 Cross-section synthesis

Table 3 has the columns the argument depends on (classification, walk-forward composite, per-fold dispersion, β-range) and the two that bound the practical economics (breakeven cost and participation ceiling). The two diagnostics that carry the analysis are the β-range and the shape of the per-fold distribution in Figure 1. The per-fold Sharpe std is reported with them, but as §4.3 shows, every pair's value is within noise of the 1.41 null, so it discriminates nothing on its own. Pair by pair:

- GOOG/GOOGL, with a β-range of 0.09 and 85% of folds positive, is the stable case. Its hedge ratio is stable, positive folds are spread across the sample, and no single fold carries the composite. Seventeen of 20 folds are positive while the per-fold std is 1.50, so the variation from fold to fold is in size more than in direction. The shape of the distribution shows this; the dispersion statistic alone could not. The limiting factors are cost and fill (Sections 4.4 and 4.10).
- V/MA, with a β-range of 0.85 and 65% of folds positive, is the marginal cointegrated case, and it is marginal on all three gate tests at once (§4.1). Its hedge ratio drifts more, which is why the walk-forward composite (0.37) is below the single-split test (0.57): refitting cannot fully follow the drift in real time. In exchange it tolerates cost better. Its breakeven is 26.1 bps, roughly 1.7 times GOOG/GOOGL's, because its wider spread yields more capture per round trip.
- GLD/GDX, with a β-range of 0.82 and 65% of folds positive, is the regime-luck case. Its composite of 0.35 cannot be distinguished from V/MA's 0.37, since the standard error is 0.32.

  Two diagnostics do tell these two pairs apart. The first is leave-two-out. Without folds 9 and 14, GLD/\allowbreak GDX's composite falls from 0.35 to 0.06, a loss of five-sixths. Without folds 19 and 4, V/MA's falls from 0.37 to 0.14, a loss of three-fifths. Without its two best folds, GOOG/GOOGL's falls from 1.38 to 1.08, a loss of a fifth. On this measure the two marginal pairs are clearly different: GLD/GDX's composite comes from two regimes, while V/MA has a thin edge spread across many folds. The second diagnostic is the β ratio. The β range points the wrong way here, since GLD/GDX's 0.82 is slightly tighter than V/MA's 0.85. But β is a scale-free elasticity, and GLD/GDX's runs from 0.236 to 1.057, a 4.5-fold swing, against 0.745 to 1.594, or 2.1-fold, for V/MA. A range 0.8 wide around 1.0 means something different from a range 0.8 wide around 0.5, so where range and ratio disagree the ratio is the one to read. Table 3 reports the range because it is the simpler statistic and because the two agree for the pairs that matter most. This is the one row where they do not.

  The other per-fold statistics do not separate them. Both pairs are positive in exactly 13 of 20 folds, and both per-fold standard deviations are inside the 1.41 null band. The column that decides the question is the one fixed before any P&L existed: GLD/GDX rejects on none of the three cointegration tests and V/MA on two. The gate makes the call first, and the after-the-fact diagnostics agree with it.
- KO/PEP, with a β-range of 14.85 and six LHS switches, shows the same problem more starkly. Its composite is -0.02 on a hedge ratio that ranges from -10.88 to +3.98 across folds. Those β values do not describe a stable relationship, and the composite is consistent with that.
- The remaining non-cointegrated pairs are XOM/CVX at -0.12, HD/LOW at -0.33, and the SPY/QQQ control at -0.14. None is as much as 1.1 composite standard errors from zero, and none could be defended as a tradeable edge at any cost level the analysis covers.

Taken together, the results say that the full-sample gate separates the two control pairs, but I find no measurable trading benefit from it (Section 4.11). For the pairs that pass it, the edge is limited by three things: the size of the spread (how much each trade can capture), the frequency of entries (how often that happens), and cost fragility (how much of the capture survives execution). GOOG/GOOGL is the highest-confidence cointegration case in the universe and the more cost-fragile of the two cointegrated pairs. V/MA is the marginal case and the more cost-tolerant of the two.

### 4.8 How much of the headline is a specification choice?

The cointegrating regression has to put one leg on the left-hand side, and for a nearly symmetric pair the data barely identifies which. This section reports how much that choice moves the result. On the headline pair it moves it more than a choice this arbitrary should.

On GOOG/GOOGL the two orderings are economically the same spread. Their Engle-Granger residual ADF statistics differ by a median of 0.008 across the twenty fold training windows. Their per-fold hedge ratios agree to within 0.0064 at the widest fold. On the 2014-2022 training window the orientation-invariant total-least-squares estimate is 1.024, against OLS values of 1.0237 and 1.0241, a gap of 0.0004. No economic argument could tell the two spreads apart. Even so, the composite net Sharpe depends on which one is retained: 1.154 against 1.375, a difference of 0.22.

The cause has nothing to do with cointegration. The per-fold selection of $(z_{\text{entry}}, \text{lookback})$ is a discrete argmax over a twelve-cell grid, and the training-Sharpe surface has near-ties. A perturbation of the spread on the order of $10^{-3}$ is enough to change which cell wins. It does so in three of the twenty folds, and one of those three (fold 10) moves 1.88 of OOS Sharpe on its own, from -0.78 under cell (1.5, 40) to +1.10 under cell (2.5, 15). The other seventeen folds are essentially unchanged. A discrete selection step on top of a continuous surface behaves this way whenever the surface is flat near its maximum, and a twelve-cell grid over a noisy objective is flat near its maximum most of the time.

Table 5 applies the same treatment across the universe.

\begin{center}
\begin{minipage}{\linewidth}
\centering
\textbf{Table 5.} Sensitivity of the walk-forward composite to the LHS orientation convention.

\vspace{0.4em}
{\footnotesize
\setlength{\tabcolsep}{6pt}
\begin{tabular}{lrccrr}
\toprule
Pair & \(S\) as built & \(S\) range & breakeven range (bps) & LHS switches & median ADF gap \\
\midrule
GOOG / GOOGL   & \phantom{$-$}1.38 & 1.15 to 1.38    & 14.3 to 15.6 & 2 & 0.008 \\
V / MA         & \phantom{$-$}0.37 & 0.13 to 0.37    & 11.1 to 26.1 & 1 & 0.117 \\
XOM / CVX      & $-$0.12           & $-$0.12 to 0.05 &  0.0 to 11.8 & 5 & 0.439 \\
KO / PEP       & $-$0.02           & $-$0.21 to 0.12 &  0.0 to 14.3 & 6 & 0.308 \\
HD / LOW       & $-$0.33           & $-$0.33 to 0.11 &  0.0 to 15.4 & 1 & 0.292 \\
GLD / GDX      & \phantom{$-$}0.35 & 0.20 to 0.35    & 26.7 to 50.9 & 1 & 0.308 \\
SPY / QQQ (NC) & $-$0.14           & $-$0.18 to $-$0.14 &  0.0 to 0.0 & 5 & 0.165 \\
\bottomrule
\end{tabular}
}
\end{minipage}
\end{center}

*Range spans the composite under each LHS ordering held fixed for all twenty folds, together with the as-built expanding-window rule of §3.2: three conventions in all. Median ADF gap is the median absolute difference between the two orderings' Engle-Granger residual ADF statistics across fold training windows, a measure of how weakly the data identifies the orientation. Band widths quoted in the text are computed from the unrounded composites, so they may differ by 0.01 from the difference of the rounded endpoints shown here.*

Two things follow. First, the headline result is robust in direction but imprecise. GOOG/GOOGL is positive and has clearly the largest composite in the universe under every convention, but quoting 1.38 to two decimals implies a precision the procedure does not have. Under same-close fills the composite is better read as 1.2 to 1.4. Second, the cost-fragility finding is more robust than the Sharpe. GOOG/GOOGL's breakeven moves only between 14.3 and 15.6 bps across orientation conventions (it falls to 9.6 bps under next-open fills), so the conclusion that the pair is cost-fragile does not depend on the specification, even though its exact Sharpe does.

The orientation is not the largest sensitivity. Fill timing moves the composite from 1.38 to 0.57 (Section 4.10). The walk-forward block sizes matter too. Holding everything else fixed, seven train/\allowbreak OOS choices from 252/\allowbreak 126 to 756/\allowbreak 126 give composites between 0.70 and 1.38. All are positive, and the pre-specified 504/126 is tied for the highest (\texttt{results/\allowbreak window\_\allowbreak sensitivity.\allowbreak csv}).

The orientation sensitivity is a limitation of grid-based parameter selection under walk-forward in general and is not specific to this implementation. Any procedure that re-selects a discrete parameter cell on every fold has it. Reporting the band is the minimum. A smoother selection rule, such as cell averaging or shrinkage toward a prior cell, would reduce the sensitivity, and it is the first change a production version of this pipeline should make.

### 4.9 Robustness: the same pipeline on opening prices

The execution-timing check in §3.4 changes where a trade fills but leaves the fit, the z-score, and the signal on closing prices. A stronger check is to move the entire pipeline to a different price. I therefore rebuilt stages 3 through 5 end to end on opening prices, with the cointegrating fit, spread, rolling z-score, entry and exit rule, and P&L all computed open-to-open. The 12-cell grid, the 504/126/126 blocks, the expanding-window orientation rule, the 3 bps cost, and the within-fold differencing of §3.5 are exactly as specified. Opening prices are reconstructed as the cached adjusted close times the same-day open-to-close ratio. That ratio is invariant to the vendor's backward adjustment, so the price snapshot behind every other number in this paper is unchanged.

The table has one limit on its scope. I did not re-derive the cointegration gate on opening prices; the classification is the close-based one from §4.1, carried over. The table therefore shows the close-based classification applied to open-based trading, and it is not a self-contained open-based study.

\begin{center}
\begin{minipage}{\linewidth}
\centering
\textbf{Table 6.} Walk-forward composite net Sharpe and breakeven cost, close-based (as reported) against a pipeline rebuilt entirely on opening prices.

\vspace{0.4em}
{\footnotesize
\setlength{\tabcolsep}{6pt}
\begin{tabular}{lcrrrr}
\toprule
Pair & Coint & \(S\) close & \(S\) open & BE close & BE open \\
\midrule
GOOG / GOOGL   & Yes & \phantom{$-$}1.38 & \phantom{$-$}1.88 & 15.4 & 26.3 \\
V / MA         & Yes & \phantom{$-$}0.37 & \phantom{$-$}0.69 & 26.1 & 45.1 \\
XOM / CVX      & No  & $-$0.12           & $-$0.31           &  0.0 &  0.0 \\
KO / PEP       & No  & $-$0.02           & $-$0.20           &  1.0 &  0.0 \\
HD / LOW       & No  & $-$0.33           & $-$0.23           &  0.0 &  0.0 \\
GLD / GDX      & No  & \phantom{$-$}0.35 & \phantom{$-$}0.13 & 50.9 & 21.8 \\
SPY / QQQ (NC) & No  & $-$0.14           & $-$0.00           &  0.0 &  2.8 \\
\bottomrule
\end{tabular}
}
\end{minipage}
\end{center}

*Coint is the close-based classification of §4.1, not re-derived on opens. Both columns use the within-fold differencing of §3.5.*

The ranking survives the change of price. The two cointegrated pairs stay on top, with GOOG/\allowbreak GOOGL at 1.88 and V/MA at 0.69, and both breakevens increase by a factor of about 1.7. The non-cointegrated pairs move in both directions and stay near zero: GLD/GDX falls from 0.35 to 0.13, but HD/LOW rises from -0.33 to -0.23 and SPY/QQQ from -0.14 to essentially zero. Movement in both directions around zero is what pairs with no relationship should show, and I report the whole column for that reason. Featuring only GLD/GDX's decline would be a selective reading of a column that is mostly noise.

I do not adopt the open-based numbers, for two reasons. The more important one is that the close-based convention was specified in advance. Switching to whichever price gives the larger number after seeing both is exactly the researcher degree of freedom that §4.8 and the deflated-Sharpe analysis in §5 are there to account for. The second is that the open is the noisier price. Microstructure bounce at the open induces negative serial correlation, and a mean-reversion rule books that as profit it could not capture at scale. The entry counts are consistent with this reading: composite rule entries (§4.6) rise from 196 to 207 on GOOG/GOOGL and from 111 to 139 on V/MA, on an underlying relationship that has not changed. I offer it as the likely explanation and have not demonstrated it. Section 4.10 finds the same negative autocorrelation in closing prices at smaller size: the autocorrelation of daily spread changes is -0.30 at the open and -0.19 at the close. The higher open-based numbers are therefore more likely extra noise than extra edge, and I report them only as a check on the ranking.

### 4.10 What the same-close number measures

The headline composite assumes each trade fills at the same closing price that produced the signal. Section 3.4 shows the composite falls from 1.38 to 0.57 when the fill moves to the next open. This section checks whether that gap is an edge that is hard to capture or noise in the closing price.

I ran two simple rules on the log price ratio of GOOGL to GOOG with the hedge ratio fixed at 1, so there is no regression, no refit and no walk-forward. The first is the paper's own z-score rule at its most common cell (entry 1.5, lookback 15). The second has no parameters: each day, bet against whatever the ratio did that day. Table 7 also shows the walk-forward with the ratio fixed at 1 and the cell re-selected on every fold.

\begin{center}
\begin{minipage}{\linewidth}
\centering
\textbf{Table 7.} GOOG/GOOGL net Sharpe at 3 bps on the 2,520 walk-forward OOS bars, by fill convention. Every row after the first uses a hedge ratio fixed at 1 and no regression.

\vspace{0.4em}
{\footnotesize
\setlength{\tabcolsep}{6pt}
\begin{tabular}{lrrr}
\toprule
Rule & Same close & Next open & Next close \\
\midrule
Walk-forward pipeline (as built)                    & 1.38 & 0.57 & 0.48 \\
Ratio fixed at 1, cell re-selected per fold          & 1.46 & 0.58 & 0.44 \\
Same z-score rule, cell (1.5, 15), ratio fixed at 1 & 1.57 & 0.69 & 0.45 \\
One-day reversal, ratio fixed at 1 (gross)          & 2.57 & 0.97 & 0.49 \\
\bottomrule
\end{tabular}
}
\end{minipage}
\end{center}

*The one-day reversal rule changes position almost every day, so its gross Sharpe is shown; net of 3 bps it is 0.99, -0.31 and -1.11.*

Filled at the same close, the simple z-score rule beats the full pipeline (1.57 against 1.38) and the reversal rule beats it before costs. The 1.57 is flattered by hindsight, though. I picked (1.5, 15) because it is the most common cell across all folds, and it also turns out to be the best of the 12 at a fixed ratio at the same close and the next open, where the medians are 1.02 and 0.49. Both rules lose most of their Sharpe one bar later. The one-day reversal rule earns a gross Sharpe of 2.57 at the same close, more than the pipeline's 1.69 gross, without using anything about cointegration. The reason is that daily changes in the ratio are negatively autocorrelated: -0.19 at the close and -0.30 at the open. A move in the closing price tends to partly reverse by the next print. A backtest that trades at the signal close books that reversal as profit, but an order placed after seeing the close would not get that price. Consistent with this, about half (51.9%) of the gross P&L on the first day a GOOG/GOOGL position is held arrives between the close and the next open. That pattern is consistent with closing-price noise, but daily data cannot separate it from a real short-lived reversal. V/MA shows the same pattern at smaller size: autocorrelation of -0.07, and the one-day reversal rule earns 0.84 gross at the same close and -0.09 at the next open. It earns 0.60 at the next close, though, which does not fit the noise reading cleanly. V/MA's own composite falls from 0.37 to 0.21 at the next open, with a breakeven of 17.3 bps.

So I read 1.38 as an upper bound. The figure closer to tradeable is the next-open one: 0.57 at 3 bps, with a breakeven of 9.6 bps. The simple t-statistic is 1.8. Next-open P&L is negatively autocorrelated (-0.25), and a Newey-West t-statistic with 8 lags is 2.6. Separately, 0.57 is below the 0.75 Sharpe expected from the best of 84 trials with no edge, so the approximate DSR is 0.28 (Table 8). Against this pair's own 12 cells it is 0.88. The evidence for a next-open edge depends on how selection is counted. Daily data cannot say how much of the difference an order in the closing auction could recover. That needs intraday prices.

Fitting the hedge ratio shows little benefit for this pair. With the ratio fixed at 1 and the cell re-selected on every fold, the next-open Sharpe is 0.58, against 0.57 for the full pipeline. Two share classes of one company should trade at a ratio near 1 in any case.

### 4.11 Does the gate help when applied fold by fold?

The gate in Section 4.1 uses the full sample, so nobody could have applied it at the time. Here I re-run the same ≥ 2-of-3 rule on each fold using only data available before that fold trades, and pairs that fail are not traded in that fold. I do this once on the trailing 504 bars and once on an expanding window of all earlier bars. The table combines the seven pairs, each scaled to equal volatility. Few pair-folds pass: 19 of 140 on the trailing window and 31 of 140 on the expanding one. GOOG/\allowbreak GOOGL itself passes 10 of 20 folds (trailing) and 13 of 20 (expanding). A few folds sit very close to a test cutoff, so the exact counts are sensitive to small changes in the test settings. The gated and ungated results are too close to separate, and the difference does not have a consistent sign. I added this check after the main results were known, and it has little power, so it does not show that the gate is useless either.

\begin{center}
\begin{minipage}{\linewidth}
\centering
{\footnotesize
\setlength{\tabcolsep}{6pt}
\begin{tabular}{lrrrrr}
\toprule
 & & \multicolumn{2}{c}{Same close} & \multicolumn{2}{c}{Next open} \\
Gate window & Folds passing & No gate & Gated & No gate & Gated \\
\midrule
Trailing 504 bars & 19 of 140 & 0.48 & 0.58 & 0.18 & 0.17 \\
Expanding         & 31 of 140 & 0.48 & 0.46 & 0.18 & 0.13 \\
\bottomrule
\end{tabular}
}
\end{minipage}
\end{center}

*Net Sharpe at 3 bps, seven pairs at equal volatility, 2,520 walk-forward OOS bars.*

## 5. Limitations

This section lists the limits on what the results establish.

**Single asset class, single sample.** The seven pairs are U.S.-listed instruments on a 2014-2026 sample. Four of the fourteen legs are ETFs (SPY, QQQ, GLD, GDX), so the universe is not purely equity. The finding that correlation is not cointegration is well supported on this universe by the two control pairs (GOOG/GOOGL and SPY/QQQ). The economic conclusions about cost fragility, capacity, and breakeven are conditional on the cost structure and liquidity of this market segment in this decade. A pre-decimalization sample, a different asset class, or a less liquid part of the same market would give different breakeven and capacity numbers.

**Few walk-forward folds.** Twenty folds is the most the 2014-2026 sample supports under the configured 504/126 block sizes. The per-fold Sharpe distributions and the per-fold std figures, including the dispersion column of Table 3, are all based on that small number.

**The event-study bootstrap resamples events, not calendar time.** Blocks are drawn over consecutive events, not over spans of calendar time. Entries cluster: several can fall within one spread excursion, with heavily overlapping [-10, +60] windows, while others are months apart. A fixed block length in events therefore covers a variable and sometimes small amount of calendar-time dependence. Post-entry windows also overlap substantially, so the effective sample size is well below the nominal 307 rule entries. Both effects make the reported confidence bands narrower, if anything, than a fully rigorous treatment would produce. That does not weaken the indistinguishability finding, because wider bands would only increase the overlap the null result already reports.

**Prices are backward-adjusted, which is not what a trader saw at the time.** The series are yfinance adjusted close, and a backward-adjusted series is restated at every distribution: $\log(\text{adj}) = \log(\text{raw}) + \log(F)$, where the cumulative factor $F$ is a backward step function that changes whenever a dividend is paid. The historical levels in the snapshot are therefore not the levels that were observable on those dates, which is the standard objection to any yfinance backtest. The effect on a spread is smaller than on a single series, because the factor enters the spread as $\log(F_y) - \beta \log(F_x)$ and cancels when the two legs pay identical distributions. GOOG and GOOGL pay the same dividend on the same dates, so for the headline pair the factors are almost equal (they never differ by more than 0.6 bps) and what remains is $(1 - \beta)\log(F)$, with β within 0.05 of 1 across all twenty folds. Alphabet also paid no dividend at all before 2024. The exposure is therefore negligible for the pair that carries the paper's main claims. It is largest for GLD/GDX, where GDX pays distributions and GLD does not, so nothing cancels. That pair fails the cointegration gate and no claim in this study rests on it. A production version would use unadjusted prices with an explicit ledger of dividends and corporate actions instead of the vendor's restatements.

**Cost is treated as constant.** The cost sweep varies the round-trip rate but holds it constant over time within each evaluation. Real costs vary with time of day, order size, and volatility. The model also leaves out short-borrow fees and financing costs on the short leg. For the general-collateral mega-caps in this universe borrow is negligible, but the omission would matter in a hard-to-borrow universe. The breakeven number is the right order of magnitude for an average cost level. It is not a forecast of the cost at a specific venue or for a specific order type.

**The 1%-ADV cap is not a market impact model.** Section 4.5 explains what the capacity figure does and does not claim. The limitation here is that the participation limit is a static cap. A more rigorous treatment would model temporary and permanent impact separately and solve for the AUM at which marginal impact equals marginal alpha. That would depend on calibrating impact coefficients, which is itself stylized. The participation cap is less precise but easier to defend.

**The universe was fixed before testing, but it was chosen from a finite set of obvious candidates.** This is the standard researcher-degrees-of-freedom concern. Three things mitigate it. The universe is documented in `config.yaml` with an audit trail. Both control pairs are present and behave broadly as expected. And no pair was added, removed, or relabeled during the study. The selection budget is explicit: 7 pairs × 12 cells = 84 cells. Deflating GOOG/GOOGL's composite walk-forward net Sharpe against this full budget, using the deflated Sharpe ratio of @bailey2014deflated, gives DSR = 0.82. The trial variance is estimated from 84 walk-forward composites, one per (pair, cell), each computed with that cell held fixed across all twenty folds. I use composites because the statistic being deflated is the walk-forward composite, so the trials are walk-forward composites too, although each holds its cell fixed (see the limitation below). At 0.82 the composite is below the conventional 0.95 bar. Against the whole-study budget it is better read as suggestive than as established, and it clears 0.95 (DSR = 1.00) only when the budget is limited to the twelve cells that actually competed for this pair. The two weaknesses also compound. Deflating at the floor of the Section 4.8 specification band (a candidate Sharpe of 1.15 instead of 1.38, with the trial distribution rebuilt under the same pinned orientation) gives DSR = 0.69 against the full budget and 0.97 against the per-pair budget. Selection risk and specification risk are therefore not independent discounts on the same result. Applying both at once leaves the whole-study figure below 0.7 and the per-pair figure only narrowly above 0.95. Table 8 reports six variants, four for the same-close composite and two for the next-open one. Each DSR is approximate, and 84 and 12 are nominal trial counts. The next-open composite of 0.57 deflates to 0.28 against the full budget and 0.88 against the per-pair one (Section 4.10).

\begin{center}
\begin{minipage}{\linewidth}
\centering
\textbf{Table 8.} Deflated Sharpe ratio for GOOG/GOOGL's same-close and next-open composites. \(T\) = 2,520 daily observations. The as-built same-close candidate has skew \(+0.22\) and raw kurtosis 13.71; the next-open candidate has skew \(+0.19\) and raw kurtosis 9.55. \(\sqrt{V}\) and \(SR_0\) are annualized by \(\sqrt{252}\).

\vspace{0.4em}
{\footnotesize
\setlength{\tabcolsep}{6pt}
\begin{tabular}{llrrr}
\toprule
Trial distribution & \(K\) & \(\sqrt{V}\) (ann) & \(SR_0\) (ann) & DSR \\
\midrule
\multicolumn{5}{l}{\emph{Candidate: as-built composite, annualized Sharpe 1.38}} \\
84 walk-forward composites (reported)         & 84 & 0.44 & 1.08 & 0.82 \\
12 walk-forward composites, this pair only    & 12 & 0.31 & 0.51 & 1.00 \\
\midrule
\multicolumn{5}{l}{\emph{Candidate: band floor of Section 4.8, annualized Sharpe 1.15}} \\
84 walk-forward composites, pinned orientation & 84 & 0.40 & 1.00 & 0.69 \\
12 walk-forward composites, this pair only     & 12 & 0.32 & 0.53 & 0.97 \\
\midrule
\multicolumn{5}{l}{\emph{Candidate: next-open composite, annualized Sharpe 0.57}} \\
84 walk-forward composites, next-open fills    & 84 & 0.30 & 0.75 & 0.28 \\
12 walk-forward composites, this pair only     & 12 & 0.12 & 0.20 & 0.88 \\
\bottomrule
\end{tabular}
}
\end{minipage}
\end{center}

*Within each block both rows use walk-forward composites as the trial distribution and differ only in the size of the selection budget.*

The same correction settles the rest of the cross-section. Against the same 84-cell budget every other pair deflates to essentially zero: V/MA, the second cointegrated pair, to 0.012, GLD/\allowbreak GDX to 0.010, and the remaining four to below 0.001. Under same-close fills GOOG/\allowbreak GOOGL is the only pair that is not deflated to zero.

**The signal-decay event study is pooled across two pairs.** Pooling raises the entry count to a level where the bootstrap CIs are informative, but it hides any pair-specific pattern in the decay. Pooling affects bootstrap power only. The conclusion on rule versus placebo does not depend on it, since the single-pair GOOG/GOOGL panel reaches the same verdict.

**Five extensions are left open.** Each would be a study in its own right, and I list them here without attempting them.

- *The size of the ≥ 2-of-3 rule is not calibrated.* The three tests run on the same two series and are therefore highly dependent, so the joint rejection rate under the null is not the product of three marginal rates and is not known here. Establishing it would take a simulation study on data generated to match these pairs' second moments.
- *The DSR trial distribution is not a distribution of the candidate's own estimator.* The 84 trials each hold one cell fixed across all twenty folds, whereas the candidate re-selects a cell on every fold. Those are not the same statistic, so the deflation in Table 8 is approximate, and the direction of the error is unknown.
- *Overlapping confidence bands are not a formal test of curve equality.* The criterion in Section 4.6 (bands that fail to overlap over five contiguous days) is a pre-specified decision rule and not a hypothesis test with a calibrated size. The formal version would bootstrap the difference between the two mean curves directly. Separately, the event study compares the decay of the z-score, which is not the net P&L of an executable placebo strategy.
- *The individual legs are assumed, not tested, to have unit roots.* Cointegration presumes both legs are I(1). That is very likely for log prices of these fourteen instruments, but it is not tested here, so the classification rests on an unverified premise.
- *Fill timing is bounded, not measured.* Section 4.10 gives a same-close upper bound and a next-open figure. Where a closing-auction order would land between them needs intraday data.

## 6. Conclusion

The full-sample gate classified the two control pairs broadly as expected. Of seven economically motivated pairs, two passed (GOOG/GOOGL and V/MA), and the two controls behaved broadly as expected. The dual-class pair passed even though it fails the most commonly cited test, and the broad-equity control was rejected despite a level correlation of 0.997. Every pair the gate failed either looked implausible from the start or, in the case of GLD/GDX, produced a strong-looking single-split backtest whose ranking does not hold up in the walk-forward, where two folds carry most of the composite. Whether a result holds up depends on whether the underlying relationship is stable across regimes, which a Sharpe ratio does not show and the per-fold hedge ratio does: it stays within a 0.09 range for GOOG/GOOGL and drifts more than fourfold for GLD/GDX. For two share classes of one company, though, a ratio near 1 is expected in any case.

What survives the gate is thin, and thinner than the headline suggests. GOOG/GOOGL earns a 1.38 composite net Sharpe across twenty folds if trades fill at the signal close, and breaks even at 15.4 bps. With fills at the next open it earns 0.57 and breaks even at 9.6 bps. Most of the decline happens between the signal close and the next open. That pattern is consistent with closing-price noise, and a parameter-free reversal rule shows it too (Section 4.10). Daily data cannot separate that from a real short-lived reversal, or show what price a closing-auction order would get. On this evidence I cannot claim a tradeable edge for the pair.

Four qualifiers go with these headline numbers, all developed above. The evidence for classifying the dual-class pair as cointegrated is mixed: one strong rejection from Phillips-Ouliaris, one non-rejection from Engle-Granger, and a Johansen result that holds at the pre-specified lag and fails at the BIC-selected one. The composite deflates to 0.82 against the full 84-cell budget and clears the 0.95 bar only on the narrower per-pair budget (1.00). It is sensitive to specification, ranging from 1.15 to 1.38 depending on which leg is on the left-hand side of a regression where the data cannot tell the two orderings apart. Applying that together with the selection budget, by deflating at the bottom of the band against a trial distribution rebuilt under the same convention, leaves 0.69 on the full budget and 0.97 on the per-pair one. And it depends on the fill, as above: 0.57 at the next open and 0.48 at the next close.

The study also has a null result. The entry rule, tested against a placebo that enters at any extreme z, shows no detectable difference in z-score decay from the placebo. No placebo strategy was traded. The reversion comes from the spread itself, and the rule's timing logic does not improve on it.

A production version would extend the study in the directions the limitations point to: a point-in-time universe drawn from index constituents as of each trade date, in place of a fixed list chosen with hindsight; separate temporary and permanent impact models in place of the participation cap; a smoother parameter-selection rule in place of the per-fold discrete argmax examined in §4.8; and intraday data, so that the assumed fill can be replaced with an observed one. Section 4.10 identifies the fill as the largest single source of specification uncertainty in the study. None of these should change the central finding: passing a cointegration gate makes a pair a candidate, and costs and fills decide whether it can be traded.

## Version note

v1.2, December 2026. Changes the title. Adds Section 4.11, which applies the cointegration gate fold by fold, and adds a fixed-ratio row to Table 7 and two next-open rows to Table 8. Corrects the description of the fill-timing gap, the next-open significance, the cost rankings, the orientation-rule history, and several smaller errors of wording and labeling. No existing table value changed. This version supersedes v1.1.

v1.1, November 2026. Adds Section 4.10 on closing-price noise and reads the same-close composite as an upper bound. Corrects several descriptive errors. Shortens Sections 4.5 to 4.8 and the appendices, and removes a section describing an internal accounting bug that was fixed before the paper was first posted. No configured value and no previously reported table value changed. The July 2026 version is superseded.

## Disclosure

**Use of AI assistance.** I used large language model assistance (Anthropic's Claude and OpenAI's ChatGPT) in producing this work: implementing and reviewing Python for the pipeline, editorial revision of the manu`\-`{=latex}script, and adversarial review of the analysis, which surfaced several errors that are corrected in the text. The main design choices were fixed by me before any test was run and are recorded in `config.yaml`: the universe, the ≥ 2-of-3 decision rule, the 12-cell parameter grid, the walk-forward design, and the cost and capacity conventions. One was changed later, the orientation rule in Section 3.2. The checks in Sections 4.8 to 4.11 were added after the main results were known. Every number reported here is produced by the committed code from the data snapshot described in Appendix A and is reproducible by the procedure in Appendix A. Responsibility for the content, including any remaining errors, is mine.

**Funding and competing interests.** This research received no external funding. I hold no position in any security named in this study and have no financial interest in the results.

## References

::: {#refs}
:::

---

## Appendix A: Reproducibility

### Data availability

The code is at <https://github.com/Dominicrbrandes/cointegration-gate>, tagged `v1.2-paper` on the `main` branch. The price data is not included, because Yahoo Finance's terms do not allow redistributing it. The scripts download it on first run. Yahoo restates adjusted prices after later dividends and splits, and a fresh download also runs to the current date, so its numbers will differ from the ones here.

The numbers in this paper come from cached parquet files with three fetch stamps: prices `2026-05-30`, volumes `2026-06-05`, and opens `2026-07-27`.

```
data/raw/<ticker>__<fetch_date>.parquet       14 files
data/volumes/<ticker>__<fetch_date>.parquet   14 files
data/raw_open/<ticker>__<fetch_date>.parquet  14 files
```

All randomness is seeded from `project.master_seed = 42` in `config.yaml`; the stationary block bootstrap uses a `seed_offset = 1` (so its effective seed is 43).

### Code availability

To rebuild every result and figure from source:

```bash
# data, cointegration, spread, walk-forward, costs, figures
python scripts/run_stages_1_2.py
python scripts/run_stage_3.py
python scripts/run_stage_4.py
python scripts/run_stage_5.py
python scripts/make_paper_figures.py

# deflated Sharpe (Sec 5): as built, then at the band floor
python scripts/compute_dsr.py
python scripts/compute_dsr.py --orientation first

# robustness (Sec 4.1 lag, Sec 4.8 LHS orientation)
python scripts/robustness_johansen_lag.py
python scripts/robustness_orientation.py

# execution and open-based rebuild (Sec 3.4, 4.9, 4.10)
python scripts/fetch_open_ratio.py
python scripts/execution_conventions.py
python scripts/gap_session_decomposition.py
python scripts/open_based_pipeline.py

# closing-price noise and window sensitivity (Sec 4.8, 4.10)
python scripts/closing_print_noise.py
python scripts/window_sensitivity.py

# v1.2 checks (Sec 3.5, 4.10, 4.11, 5)
python scripts/review_checks.py
```

With the original data files in place, `fetch_open_ratio.py` is the only script that needs the network; the three that follow it, `closing_print_noise.py` and `review_checks.py` depend on its output. The remaining stages run entirely from those files.

Each script writes serialized results to `results/` and figures to `figures/`.

`run_stage_5.py` asserts that the walk-forward composites recomputed from saved per-fold results match stage 4 to 1e-6, and `load_config` asserts a fingerprint of the methodology-bearing config values. Any change to a locked value is recorded in `CHANGELOG.md`.

### Computational environment

The versions that matter are Python 3.13.3, `pandas` 2.3.3, `numpy` 2.4.6, `statsmodels` 0.14.6, and `scipy` 1.17.1. The cointegration tests and the OU fits are the components most likely to drift across `statsmodels` releases, so that is the pin to respect when reproducing the results. The Phillips-Ouliaris results use arch 7.2.0. Version 9.0.0 chooses the bandwidth differently, which changes some p-values but not which pairs pass in Table 1. The PDF is built from the markdown source by `scripts/render_paper.py` (pandoc and xelatex).

## Appendix B: Per-fold walk-forward details

The pipeline writes per-fold tables for all seven pairs to \texttt{results/\allowbreak stage4\_\allowbreak walkforward/\allowbreak <pair>\_\_\allowbreak folds.\allowbreak csv}, and the results directory is not committed. Each row records the fold's training window, OOS window, refit cointegrating vector (α, β, residual σ, canonical β), training-window OU half-life, selected (entry_z, lookback), training-net Sharpe, OOS gross/net Sharpe, OOS annualized return, OOS entry count, and OOS bar count. The summary JSON at \texttt{results/\allowbreak stage4\_\allowbreak walkforward.\allowbreak json} mirrors this content in nested form. The single-split detail tables for stage 3 live at \texttt{results/\allowbreak stage3\_\allowbreak singlesplit.\allowbreak csv} and \texttt{results/\allowbreak stage3\_\allowbreak param\_\allowbreak surfaces/\allowbreak <pair>.\allowbreak csv} (the full 12-cell grid surface per pair).

## Appendix C: Trade-count reconciliation and re-entry churn

| Count | GOOG/GOOGL | V/MA |
|---|---|---|
| Per-fold entries | 198 | 112 |
| Composite rule entries | 196 | 111 |
| Composite round trips | 197 | 111 |

*Per-fold entries* are counted inside each fold's own state series. *Composite rule entries* are flat-to-non-flat transitions on the concatenated out-of-sample series, the convention stated in §3.6. *Composite round trips* count turnover on the same concatenated series.

Immediate re-entry after a hard stop (§3.3) accounts for 13 of GOOG/GOOGL's 197 round trips (6.6%) and 18 of V/MA's 111 (16.2%).
