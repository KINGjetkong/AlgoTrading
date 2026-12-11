# 08 · Path signatures + maximum mean discrepancy

**Tier:** RESEARCH  ·  **Source:** https://github.com/issaz/signature-regime-detection

## Formula

```
S(X) = (1, ∫dX, ∫∫dX⊗dX, …) · MMD2 = ‖μP − μQ‖2ℋ
```

*iterated integrals of the path, compared between path distributions*

## What it measures

The shape of a path at every order, compared distribution-to-distribution — online regime detection with no model assumption.

## Where it plugs in

Detect 'this morning's path does not look like yesterday's' without hand-building features. A structural drift alarm for your feature layer.

## What to watch

Signature truncation level is the whole ballgame. Level 3–4 is usually enough intraday; higher levels mostly fit noise.
