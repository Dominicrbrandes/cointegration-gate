"""Checks behind the v1.2 edits. Nothing here changes an existing result.

  1. ratio1   GOOG/GOOGL walk-forward with the hedge ratio fixed at 1 and the
              signal cell re-selected on every fold (no regression).
  2. dsr      Deflated Sharpe of the next-open composite, with all 84 trials
              rebuilt at next-open fills, plus a Newey-West t-statistic.
  3. gate     The 2-of-3 gate re-run on each fold using only data available
              before that fold trades, and results with and without it.
  4. seams    Effect of charging a full unwind and re-entry at every fold
              boundary that carries a position.
  5. cells    All 12 cells at a hedge ratio fixed at 1 (the Table 7 convention).
  6. facts    Small numbers quoted in the text: volume window, share of volume,
              dividend adjustment gap, training-window betas.

Reads the committed data snapshot and results/stage4_walkforward/*__folds.csv
(run stages 1-4 first). Writes results/review_checks_*.csv.

Usage:  python scripts/review_checks.py
"""
from __future__ import annotations

import sys
from itertools import product
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import kurtosis, norm, skew

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

from closing_print_noise import load_open_frame  # noqa: E402
from src.cointegration import (  # noqa: E402
    engle_granger_both, johansen_test, phillips_ouliaris_test)
from src.config_io import load_config  # noqa: E402
from src.data import load_universe  # noqa: E402
from src.signals import generate_positions, rolling_zscore  # noqa: E402

TRAIN, TEST, STOP = 504, 126, 3.5
CELLS = list(product((1.5, 2.0, 2.5), (15, 20, 30, 40)))
HALF = 3.0 / 2 / 1e4                      # half of the 3 bps round trip
FILLS = ("same_close", "next_open", "next_close")


def sr(x) -> float:
    return float(np.mean(x) / np.std(x, ddof=1) * 252 ** 0.5)


def load_folds(pairs):
    """Saved stage-4 fold tables and the fold count they share.

    Stops unless every pair has the same number of folds and the same OOS dates,
    and those dates match the cached prices.
    """
    folds = {p: pd.read_csv(ROOT / f"results/stage4_walkforward/{p}__folds.csv") for p in pairs}
    counts = {p: len(f) for p, f in folds.items()}
    if len(set(counts.values())) != 1 or min(counts.values()) == 0:
        raise ValueError(f"stage-4 fold counts differ or are zero: {counts}")
    n_folds = next(iter(counts.values()))
    first = next(iter(pairs))
    for p, f in folds.items():
        dates = f[["oos_start", "oos_end"]]
        if not dates.equals(folds[first][["oos_start", "oos_end"]]):
            raise ValueError(f"stage-4 OOS dates differ between {first} and {p}")
        idx = pairs[p].df.index
        if len(idx) < TRAIN + n_folds * TEST:
            raise ValueError(f"{p}: too few price bars for {n_folds} folds; re-run stage 4")
        for k, (start, end) in enumerate(dates.itertuples(index=False)):
            a = TRAIN + k * TEST
            if (start, end) != (str(idx[a].date()), str(idx[a + TEST - 1].date())):
                raise ValueError(f"{p} fold {k}: OOS dates do not match the prices; re-run stage 4")
    return folds, n_folds


def fold_pnl(close, open_, k, entry, lookback):
    """OOS positions and gross P&L for fold k, differenced inside the fold."""
    a = k * TEST
    z = rolling_zscore(close.iloc[a:a + TRAIN + TEST], lookback).iloc[TRAIN:]
    pos = generate_positions(z, entry, STOP).astype(float)
    te = slice(a + TRAIN, a + TRAIN + TEST)
    dc, do = close.iloc[te].diff(), open_.iloc[te].diff()
    return pos, ((pos.shift(1) * dc).fillna(0), (pos.shift(2) * do).fillna(0),
                 (pos.shift(2) * dc).fillna(0))


def composite(parts):
    pos = pd.concat([p for p, _ in parts])
    cost = pos.diff().abs().fillna(pos.abs()) * HALF
    return {f: pd.concat([g[j] for _, g in parts]) - cost for j, f in enumerate(FILLS)}


def pipeline(pair, opens, folds, cell=None):
    """The paper's own fits; cell=None uses each fold's selected cell."""
    parts = []
    for k, r in enumerate(folds.itertuples()):
        c = pair.df[r.y_var] - r.alpha - r.beta * pair.df[r.x_var]
        o = opens[r.y_var] - r.alpha - r.beta * opens[r.x_var]
        e, lb = cell or (r.entry_z, int(r.lookback))
        parts.append(fold_pnl(c, o, k, e, lb))
    return parts


def ratio_one(pair, opens, long_leg, short_leg, n_folds):
    c = pair.df[long_leg] - pair.df[short_leg]
    o = opens[long_leg] - opens[short_leg]
    parts = []
    for k in range(n_folds):
        tr = c.iloc[k * TEST:k * TEST + TRAIN]
        scores = []
        for e, lb in CELLS:
            q = generate_positions(rolling_zscore(tr, lb), e, STOP).astype(float)
            scores.append(sr((q.shift(1) * tr.diff()
                              - q.diff().abs().fillna(0) * HALF).dropna()))
        parts.append(fold_pnl(c, o, k, *CELLS[int(np.argmax(scores))]))
    return composite(parts)


def newey_west_t(x, lags=8):
    """Bartlett weights. 8 lags is 4*(T/100)^(2/9) for T = 2,520."""
    e = np.asarray(x - x.mean())
    n = len(e)
    v = e @ e / n + sum(2 * (1 - k / (lags + 1)) * (e[k:] @ e[:-k]) / n
                        for k in range(1, lags + 1))
    return float(x.mean() / (v / n) ** 0.5)


def dsr(x, trials):
    g, a, k = 0.5772156649, 252 ** 0.5, len(trials)
    s, sd = sr(x) / a, np.std(trials, ddof=1) / a
    s0 = sd * ((1 - g) * norm.ppf(1 - 1 / k) + g * norm.ppf(1 - 1 / (k * np.e)))
    den = (1 - skew(x) * s + (kurtosis(x, fisher=False) - 1) / 4 * s * s) ** 0.5
    return s0 * a, float(norm.cdf((s - s0) * (len(x) - 1) ** 0.5 / den))


def gate_passes(df, legs):
    p1, _, p2, _ = engle_granger_both(df, legs)
    trace, cv, _, _ = johansen_test(df, 0, 1)
    _, pp = phillips_ouliaris_test(df, legs)
    return int(max(p1, p2) < .05) + int(trace > cv) + int(pp < .05) >= 2


def main():
    cfg = load_config()
    pairs = load_universe(cfg, refresh=False)
    folds, n_folds = load_folds(pairs)
    opens = {p: load_open_frame(pairs[p], cfg) for p in pairs}
    out = ROOT / "results"
    parts = {p: pipeline(pairs[p], opens[p], folds[p]) for p in pairs}
    comp = {p: composite(parts[p]) for p in pairs}
    g = "GOOG_GOOGL"

    print("harness check, GOOG/GOOGL as built:",
          {f: round(sr(comp[g][f]), 4) for f in FILLS}, "(paper 1.375 / 0.567 / 0.483)")

    r1 = ratio_one(pairs[g], opens[g], "GOOGL", "GOOG", n_folds)
    pd.Series({f: sr(r1[f]) for f in FILLS}, name="net_sharpe").to_csv(out / "review_checks_ratio1.csv")
    print("\n1. ratio fixed at 1, cell re-selected per fold:", {f: round(sr(r1[f]), 2) for f in FILLS})

    rows = []
    trial = {(p, c): composite(pipeline(pairs[p], opens[p], folds[p], c)) for p in pairs for c in CELLS}
    for f in ("same_close", "next_open"):
        allt = [sr(v[f]) for v in trial.values()]
        own = [sr(v[f]) for (p, _), v in trial.items() if p == g]
        x = comp[g][f]
        for lab, t in (("84", allt), ("12", own)):
            s0, d = dsr(x, t)
            rows.append(dict(fill=f, K=lab, sharpe=sr(x), t_simple=sr(x) / (252 / len(x)) ** 0.5,
                             t_newey_west_8=newey_west_t(x), acf1=x.autocorr(1),
                             skew=skew(x), kurt=kurtosis(x, fisher=False), sqrtV=np.std(t, ddof=1), SR0=s0, DSR=d))
    t2 = pd.DataFrame(rows)
    t2.to_csv(out / "review_checks_dsr.csv", index=False)
    print("\n2. deflated Sharpe\n", t2.round(3).to_string(index=False))
    lags = {n: round(newey_west_t(comp[g]["next_open"], n), 2) for n in (1, 2, 5, 8, 10, 20, 40)}
    print("   next-open Newey-West t by number of lags:", lags)

    rows = []
    vol = {p: {f: comp[p][f] / comp[p][f].std() for f in FILLS} for p in pairs}
    for mode in ("trailing_504", "expanding"):
        ok = {p: [gate_passes(pairs[p].df.iloc[(k * TEST if mode == "trailing_504" else 0):
                                               k * TEST + TRAIN][list(pairs[p].legs)], list(pairs[p].legs))
                  for k in range(n_folds)] for p in pairs}
        for f in ("same_close", "next_open"):
            w = {p: np.repeat(ok[p], TEST).astype(float) for p in pairs}
            rows.append(dict(window=mode, fill=f, passes=sum(map(sum, ok.values())), goog_passes=sum(ok[g]),
                             no_gate=sr(sum(vol[p][f].values for p in pairs)),
                             gated=sr(sum(vol[p][f].values * w[p] for p in pairs)),
                             rejected=sr(sum(vol[p][f].values * (1 - w[p]) for p in pairs))))
        print("\n   passes per pair,", mode, {p: sum(v) for p, v in ok.items()})
    t3 = pd.DataFrame(rows)
    t3.to_csv(out / "review_checks_gate.csv", index=False)
    print("3. point-in-time gate, seven pairs at equal volatility\n", t3.round(2).to_string(index=False))

    rows = []
    for p in pairs:
        pos = [q for q, _ in parts[p]]
        extra = pd.Series(0.0, index=comp[p]["same_close"].index)
        for k in range(1, n_folds):
            a, b = pos[k - 1].iloc[-1], pos[k].iloc[0]
            extra.loc[pos[k].index[0]] = (abs(a) + abs(b) - abs(b - a)) * HALF
        x = comp[p]["same_close"]
        rows.append(dict(pair=p, as_built=sr(x), full_unwind=sr(x - extra), seams_affected=int((extra > 0).sum())))
    t4 = pd.DataFrame(rows)
    t4.to_csv(out / "review_checks_seams.csv", index=False)
    print("\n4. full unwind at every fold boundary\n", t4.round(4).to_string(index=False))

    c = pairs[g].df["GOOGL"] - pairs[g].df["GOOG"]
    o = opens[g]["GOOGL"] - opens[g]["GOOG"]
    oos = pairs[g].df.index[TRAIN:TRAIN + n_folds * TEST]
    rows = []
    for e, lb in CELLS:
        q = generate_positions(rolling_zscore(c, lb), e, STOP).astype(float)
        k = q.diff().abs().fillna(0) * HALF
        rows.append(dict(entry_z=e, lookback=lb,
                         same_close=sr((q.shift(1) * c.diff() - k).loc[oos]),
                         next_open=sr((q.shift(2) * o.diff() - k).loc[oos]),
                         next_close=sr((q.shift(2) * c.diff() - k).loc[oos])))
    t5 = pd.DataFrame(rows)
    t5.to_csv(out / "review_checks_cells.csv", index=False)
    print("\n5. fixed ratio, all 12 cells\n", t5.round(2).to_string(index=False))
    print("   medians:", t5[list(FILLS)].median().round(2).to_dict())

    vol_df = {t: pd.read_parquet(sorted((ROOT / "data/volumes").glob(f"{t}__*.parquet"))[-1])
              for t in ("GOOG", "GOOGL")}
    dv = {t: v["close"] * v["volume"] for t, v in vol_df.items()}
    adv = {t: x.iloc[-20:].mean() for t, x in dv.items()}
    ceiling = 0.01 * min(adv.values())
    adj = pairs[g].df
    gap = pd.concat([adj[t] - np.log(vol_df[t]["close"].reindex(adj.index)) for t in ("GOOG", "GOOGL")], axis=1)
    tr = adj[:"2022-12-31"]
    print("\n6. facts")
    print("   volume window ends", dv["GOOG"].index[-1].date(), "| ceiling $M", round(ceiling / 1e6, 1),
          "| one leg / combined volume %", round(ceiling / sum(adv.values()) * 100, 2),
          "| both legs %", round(2 * ceiling / sum(adv.values()) * 100, 2))
    print("   same ceiling with volume ending 2026-05-29, $M",
          round(0.01 * min(x[:"2026-05-29"].iloc[-20:].mean() for x in dv.values()) / 1e6, 1))
    print("   largest gap between the two dividend adjustment factors, bps:",
          round(float((gap.iloc[:, 0] - gap.iloc[:, 1]).abs().max()) * 1e4, 2))
    for lab, d in (("2014-2022 training window", tr), ("full sample", adj)):
        b1 = np.polyfit(d["GOOGL"], d["GOOG"], 1)[0]
        b2 = np.polyfit(d["GOOG"], d["GOOGL"], 1)[0]
        print(f"   {lab}: GOOG on GOOGL {b1:.4f}, reciprocal of reverse fit {1 / b2:.4f}")
    print("   scored dates", oos[0].date(), "to", oos[-1].date(), "| unscored bars after:",
          len(adj) - TRAIN - n_folds * TEST)


if __name__ == "__main__":
    main()
