# 02 · Transfer entropy

**Tier:** CORE  ·  **Source:** https://github.com/Wadoudo02/crypto-venue-entropy

## Formula

```
TEX→Y = H(Yt+1 | Yt(k)) − H(Yt+1 | Yt(k), Xt(l))
```

*histogram estimator on a ternary alphabet {−1, 0, +1}*

## What it measures

Directional information flow: how much X's past reduces uncertainty about Y's next move, beyond Y's own past. Asymmetry = leadership.

## Where it plugs in

SPY→QQQ, QQQ→SPY, VIX→SPY, DXY→SPY on rolling windows. Net TE asymmetry becomes a validator gate — never a trigger.

## What to watch

TE is biased upward in finite samples — surrogate-test it. Their own out-of-sample run: entropy levels generalised across regimes, TE leadership did not.
