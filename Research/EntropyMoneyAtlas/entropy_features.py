"""
entropy_features.py — reference port of the two CORE measures from the
"information theory of money" repo sweep (Capability Atlas, 34 repos, 2026-12-10).

Three functions, no dependencies beyond numpy:

  1. permutation_entropy(x, m=3, tau=1)
     Bandt-Pompe ordinal-pattern entropy, normalized to [0, 1].
     Source pattern: jayadevrana/pinescript-permutation-entropy-regime-indicator
     (Pine v6, m=3, delay=1). 0 = perfectly ordered path, 1 = coin flip.

  2. structure_rank(pe, window=200)
     Percentile rank (0-100) of the current PE inside its own trailing
     window. This is the actual gate: the raw PE level is not comparable
     across symbols or bar sizes, the rank is.

  3. selection_entropy(returns, window=200, n_bins=7, vol_window=60)
     H(S_{t+1} | X_t) with X = 7 return bins, S = 2 volatility regimes.
     Source: Mioulin/selection-entropy-finance src/selection_entropy.py
     (the repo's own docstring calls it an illustrative proxy, so treat the
     binning as a design choice to test, not a settled estimator).

  4. integrated_autocorrelation_time(x, max_lag=200)
     tau_int = 1 + 2 * sum_k rho_k.  The bar-validity check: if tau_int is
     long relative to your bar, the bars are not independent samples and any
     per-bar statistic is over-counted.

Run `python3 entropy_features.py` for the self-test. The self-test uses
synthetic series only (a deterministic cycle and white noise) to verify that
the estimators move in the right direction. It is a unit test, not data.
"""

from __future__ import annotations

from math import factorial

import numpy as np

__all__ = [
    "permutation_entropy",
    "structure_rank",
    "selection_entropy",
    "integrated_autocorrelation_time",
    "kl_divergence_series",
]


def _pattern_codes(x: np.ndarray, m: int, tau: int) -> np.ndarray:
    """Ordinal pattern id for every complete window of length (m-1)*tau+1."""
    x = np.asarray(x, dtype=float)
    span = (m - 1) * tau + 1
    if len(x) < span:
        return np.empty(0, dtype=np.int64)
    win = np.lib.stride_tricks.sliding_window_view(x, span)[:, ::tau]
    order = np.argsort(win, axis=1, kind="stable")
    # Lehmer code -> a dense permutation index in [0, m!)
    rank = np.zeros(len(win), dtype=np.int64)
    for i in range(m):
        smaller = (order[:, i + 1 :] < order[:, i : i + 1]).sum(axis=1)
        rank += smaller * factorial(m - 1 - i)
    return rank


def permutation_entropy(x, m: int = 3, tau: int = 1, window: int | None = None):
    """
    Rolling normalized Bandt-Pompe permutation entropy.

    Returns (pe, n_patterns): `pe[t]` is the entropy of the `window` patterns
    ending at pattern index t (NaN before the first full window). If `window`
    is None the whole series is used and a single value is returned.

    H_pe = -1/ln(m!) * sum_pi p(pi) ln p(pi)
    """
    codes = _pattern_codes(x, m, tau)
    n_states = factorial(m)

    if len(codes) == 0:
        return (np.nan, 0) if window is None else (np.empty(0), 0)

    if window is None:
        counts = np.bincount(codes, minlength=n_states).astype(float)
        p = counts[counts > 0] / counts.sum()
        return float(-(p * np.log(p)).sum() / np.log(n_states))

    window = int(window)
    onehot = np.zeros((len(codes), n_states), dtype=np.int32)
    onehot[np.arange(len(codes)), codes] = 1
    csum = np.vstack([np.zeros(n_states, dtype=np.int32), np.cumsum(onehot, axis=0)])
    pe = np.full(len(codes), np.nan)
    log_states = np.log(n_states)
    for t in range(window - 1, len(codes)):
        counts = (csum[t + 1] - csum[t + 1 - window]).astype(float)
        p = counts[counts > 0] / window
        pe[t] = -(p * np.log(p)).sum() / log_states
    return pe, len(codes)


def structure_rank(pe, window: int = 200):
    """
    Percentile rank (0-100) of each PE value inside its trailing window.
    NaN until `window` valid observations exist.
    """
    pe = np.asarray(pe, dtype=float)
    out = np.full(len(pe), np.nan)
    for t in range(len(pe)):
        lo = max(0, t - window + 1)
        hist = pe[lo : t + 1]
        hist = hist[~np.isnan(hist)]
        if len(hist) < window or np.isnan(pe[t]):
            continue
        out[t] = 100.0 * (hist <= pe[t]).mean()
    return out


def selection_entropy(returns, window: int = 200, n_bins: int = 7, vol_window: int = 60):
    """
    SE = H(S_{t+1} | X_t), S = volatility regime (2), X = return bin (n_bins).
    Returns an array aligned to the input; NaN before the first full window.
    """
    x = np.asarray(returns, dtype=float)
    n = len(x)
    if n <= window:
        return np.full(n, np.nan)
    eps = 1e-12

    vol = np.sqrt(np.convolve(x**2, np.ones(vol_window) / vol_window, mode="same") + eps)
    regime = (vol > np.nanmedian(vol)).astype(int)

    mu = np.convolve(x, np.ones(vol_window) / vol_window, mode="same")
    std = np.sqrt(np.convolve((x - mu) ** 2, np.ones(vol_window) / vol_window, mode="same") + eps)
    xn = x / std

    edges = np.unique(np.quantile(xn, np.linspace(0, 1, n_bins + 1)))
    if len(edges) < 3:
        edges = np.linspace(np.nanmin(xn), np.nanmax(xn), n_bins + 1)
    pattern = np.digitize(xn, edges[1:-1], right=True)
    n_pat = int(pattern.max()) + 1

    se = np.full(n, np.nan)
    for t in range(window, n):
        pw = pattern[t - window : t - 1]
        sw = regime[t - window + 1 : t]
        counts = np.bincount(pw, minlength=n_pat).astype(float)
        probs = counts / counts.sum()
        h = 0.0
        for pval in range(n_pat):
            if counts[pval] == 0:
                continue
            s = sw[pw == pval]
            if len(s) == 0:
                continue
            q = np.array([(s == 0).sum(), (s == 1).sum()], dtype=float)
            q = q[q > 0] / q.sum()
            h -= probs[pval] * (q * np.log(q)).sum()
        se[t] = h
    return se


def integrated_autocorrelation_time(x, max_lag: int = 200):
    """
    tau_int = 1 + 2 * sum_{k=1..K} rho_k, K stopping at the first negative rho.
    Units are observations (bars), not seconds.
    """
    x = np.asarray(x, dtype=float)
    x = x - x.mean()
    denom = (x * x).sum()
    if denom == 0:
        return np.nan
    tau = 1.0
    for k in range(1, min(max_lag, len(x) - 1) + 1):
        rho = float((x[:-k] * x[k:]).sum() / denom)
        if rho <= 0:
            break
        tau += 2.0 * rho
    return tau


def kl_divergence_series(returns, window: int = 200, n_bins: int = 30):
    """Rolling KL divergence between consecutive empirical distributions."""
    x = np.asarray(returns, dtype=float)
    n = len(x)
    kl = np.full(n, np.nan)
    lo, hi = np.nanpercentile(x, [0.5, 99.5])
    bins = np.linspace(lo, hi, n_bins + 1)
    eps = 1e-12
    prev, _ = np.histogram(x[:window], bins=bins)
    prev = prev.astype(float) + eps
    prev /= prev.sum()
    for t in range(window, n):
        cur, _ = np.histogram(x[t - window : t], bins=bins)
        cur = cur.astype(float) + eps
        cur /= cur.sum()
        kl[t] = float((cur * (np.log(cur) - np.log(prev))).sum())
        prev = cur
    return kl


if __name__ == "__main__":
    rng = np.random.default_rng(7)
    n = 6000
    t = np.arange(n)

    ramp = np.cumsum(np.abs(rng.standard_normal(n))) + 1.0
    noise = rng.standard_normal(n)
    cycle = np.sin(2 * np.pi * t / 40.0) + 0.01 * rng.standard_normal(n)

    pe_ramp, _ = permutation_entropy(ramp, m=3, tau=1, window=200)
    pe_noise, _ = permutation_entropy(noise, m=3, tau=1, window=200)
    pe_cycle, _ = permutation_entropy(cycle, m=3, tau=1, window=200)
    sr = structure_rank(pe_noise, window=200)

    print("PE  monotone ramp  (tail mean): %.3f  -> expect 0 (perfectly ordered)" % np.nanmean(pe_ramp[-1500:]))
    print("PE  white noise    (tail mean): %.3f  -> expect near 1" % np.nanmean(pe_noise[-1500:]))
    print("PE  sine period 40 (tail mean): %.3f  -> mid: PE sees local monotonicity, not periodicity"
          % np.nanmean(pe_cycle[-1500:]))
    print("Structure Rank of last noise bar: %.1f" % sr[-1])

    se_noise = selection_entropy(noise, window=200)
    blocks = np.concatenate([
        rng.standard_normal(300) * (1.0 if (b // 300) % 2 == 0 else 0.15) for b in range(n // 300)
    ])
    se_blocks = selection_entropy(blocks, window=200)
    print("SE  white noise          (tail mean): %.3f bits" % np.nanmean(se_noise[-1500:]))
    print("SE  deterministic vol blocks (tail mean): %.3f bits -> note: barely separates, see README"
          % np.nanmean(se_blocks[-1500:]))

    print("tau_int white noise: %.2f bars -> expect near 1" % integrated_autocorrelation_time(noise))
    print("tau_int cycle      : %.2f bars -> expect much larger" % integrated_autocorrelation_time(cycle))

    assert np.nanmean(pe_ramp[-1500:]) < 0.05
    assert np.nanmean(pe_noise[-1500:]) > 0.9
    assert 0 <= sr[-1] <= 100
    assert 0 <= np.nanmean(se_noise[-1500:]) <= np.log(2)
    assert integrated_autocorrelation_time(noise) < 2
    print("self-test passed")
