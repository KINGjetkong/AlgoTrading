# 07 · Koopman entropy production

**Tier:** RESEARCH  ·  **Source:** https://github.com/keshavkrishnan08/koopman-entropy-production

## Formula

```
λk = e−(γk + iωk)τ · Ṡk = ωk2Ak/γk · I(x) = Σk σk|uk(x) − vk(x)|2
```

*spectral gap Δ = |Re ln λ2| / τ  →  regime persistence ≥ 1/Δ days*

## What it measures

Irreversibility — how far the market's dynamics sit from time-reversible. Complex eigenvalues are probability currents: it falls fast and recovers slowly, measured mode by mode.

## Where it plugs in

A regime half-life that is not a moving average. If Δ implies 5-day persistence, a 0DTE mean-reversion assumption is mis-specified before you write a line of code.

## What to watch

Built on daily data with a neural VAMPnet and no tests. Intraday use means retraining and a surrogate test — treat it as a research spike, not a dependency.
