# 03 · Selection entropy (conditional entropy of the next regime)

**Tier:** CORE  ·  **Source:** https://github.com/Mioulin/selection-entropy-finance

## Formula

```
SE = H(St+1 | Xt) = Σx p(x) Σs −p(s|x) ln p(s|x)
```

*X = return-pattern bin, S = next volatility regime*

## What it measures

How much uncertainty about the next regime survives after you condition on today's pattern. Low SE = the pattern is informative. High SE = it is telling you nothing.

## Where it plugs in

A measured replacement for hand-tuned 'confidence' scores. Trade only when SE sits in its bottom tercile — the market is in a readable state.

## What to watch

The repo itself calls its implementation an illustrative proxy, not the research formulation. Binning choices dominate the output — test bin stability before trusting the level.
