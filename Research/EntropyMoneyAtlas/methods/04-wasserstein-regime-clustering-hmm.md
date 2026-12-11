# 04 · Wasserstein regime clustering + HMM

**Tier:** CORE  ·  **Source:** https://github.com/kratu/wess_hmm

## Formula

```
Wp(μ,ν) = ( infγ∈Γ(μ,ν) ∫ |x−y|p dγ )1/p · P(zt | x1:t)
```

*distributional distance + probabilistic state with transition persistence*

## What it measures

Distance between whole return distributions rather than their means, plus a state machine that knows how sticky a regime is.

## Where it plugs in

Four states — trend, range, choppy, transitional — with a persistence governor that suppresses the flip-flopping that kills most 1-minute regime filters.

## What to watch

HMMs are path-dependent. Fit on a rolling window and freeze the parameters at session open so the state cannot rewrite its own history intraday.
