# 01 · Permutation entropy (Bandt–Pompe)

**Tier:** CORE  ·  **Source:** https://github.com/jayadevrana/pinescript-permutation-entropy-regime-indicator

## Formula

```
Hpe = − 1/ln(m!) · Σπ p(π) ln p(π)
```

*π = ordinal patterns of length m (m = 3, delay = 1)*

## What it measures

How much of the price path is deterministic ordering versus coin-flip randomness. 0 = perfectly ordered, 1 = random walk.

## Where it plugs in

Percentile-rank Hpe over a trailing 200-bar window into a Structure Rank. Momentum setups only above the 70th percentile; mean-reversion only below the 30th. It is a no-trade filter, not a direction signal.

## What to watch

Bar-size sensitive. Compute it on the exact bar family you trade — a 1-min PE and a 5-min PE disagree by design.
