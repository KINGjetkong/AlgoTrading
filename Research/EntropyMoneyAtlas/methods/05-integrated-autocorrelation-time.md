# 05 · Integrated autocorrelation time

**Tier:** USEFUL  ·  **Source:** https://github.com/Wadoudo02/crypto-venue-entropy

## Formula

```
τint = 1 + 2 Σk=1K ρk
```

*ρk = autocorrelation of returns at lag k*

## What it measures

Critical slowing down — how long the system takes to forget a shock. It rises before regime shifts.

## Where it plugs in

A volatility throttle, not a direction call: when τint clears its 90th percentile, their measured forward 30-minute vol ran 1.65× baseline. Size down automatically.

## What to watch

The window defines the signal. Use automatic windowing (Sokal) instead of a fixed K, or τint will just track your parameter choice.
