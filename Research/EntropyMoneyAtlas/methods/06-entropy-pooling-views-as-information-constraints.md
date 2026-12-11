# 06 · Entropy pooling (views as information constraints)

**Tier:** USEFUL  ·  **Source:** https://github.com/fortitudo-tech/fortitudo.tech

## Formula

```
q* = argminq KL(q ‖ p)  s.t.  Eq[gi] = vi
```

*p = prior distribution, gi = view function, vi = view value*

## What it measures

How to update a prior with a view while adding the minimum possible information. Formalises 'a view is an information constraint'.

## Where it plugs in

Instead of stacking hard AND-gates that silently multiply to zero, express each signal as a soft view and reweight the distribution. This is the principled version of signal blending.

## What to watch

Infeasible or mutually inconsistent views make the solution degenerate. Check feasibility before you trust the weights.
