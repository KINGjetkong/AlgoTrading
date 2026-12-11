# Entropy & Money — repo math atlas

Ten methods pulled from 34 repositories, scored through [Capability Atlas](https://github.com/TreyEvreux/capability-atlas).
The seed idea is Frederik The's *Towards a General Theory of Data or a Social Theory of Money* (SSRN, 2014):
money is information, prices are a lossy compression of it, and a crisis is a failure of that compression.

**Scope:** this is a math-extraction exercise. Nothing here is a trading recommendation, and none of the
numbers below have been reproduced on SPY/QQQ by us — they are quoted from the source repos.

## The paper's three claims, translated

| Claim | Translation | Measurable |
|---|---|---|
| Price is compression | The compression error is entropy | `H_pe` permutation entropy, KL divergence between successive return distributions |
| Crisis is information failure | Two distinct failures: entropy **collapse** (order) and entropy **spike** (disorder) | `H_pe` regime percentiles, entropy-collapse trigger |
| Money is memory | Money is the accounting record of a social group; every flow has a counterpart | Balance-sheet matrix with columns summing to zero |

## The ten methods

| # | Tier | Method | Formula | Source |
|---|---|---|---|---|
| 01 | CORE | Permutation entropy (Bandt–Pompe) | `Hpe = − 1/ln(m!) · Σπ p(π) ln p(π)` | [jayadevrana/pinescript-permutation-entropy-regime-indicator](https://github.com/jayadevrana/pinescript-permutation-entropy-regime-indicator) |
| 02 | CORE | Transfer entropy | `TEX→Y = H(Yt+1 ∣ Yt(k)) − H(Yt+1 ∣ Yt(k), Xt(l))` | [Wadoudo02/crypto-venue-entropy · src/entropy.py](https://github.com/Wadoudo02/crypto-venue-entropy) |
| 03 | CORE | Selection entropy (conditional entropy of the next regime) | `SE = H(St+1 ∣ Xt) = Σx p(x) Σs −p(s∣x) ln p(s∣x)` | [Mioulin/selection-entropy-finance · src/selection_entropy.py](https://github.com/Mioulin/selection-entropy-finance) |
| 04 | CORE | Wasserstein regime clustering + HMM | `Wp(μ,ν) = ( infγ∈Γ(μ,ν) ∫ ∣x−y∣p dγ )1/p · P(zt ∣ x1:t)` | [kratu/wess_hmm](https://github.com/kratu/wess_hmm) |
| 05 | USEFUL | Integrated autocorrelation time | `τint = 1 + 2 Σk=1K ρk` | [Wadoudo02/crypto-venue-entropy](https://github.com/Wadoudo02/crypto-venue-entropy) |
| 06 | USEFUL | Entropy pooling (views as information constraints) | `q* = argminq KL(q ‖ p)  s.t.  Eq[gi] = vi` | [fortitudo-tech/fortitudo.tech](https://github.com/fortitudo-tech/fortitudo.tech) |
| 07 | RESEARCH | Koopman entropy production | `λk = e−(γk + iωk)τ · Ṡk = ωk2Ak/γk · I(x) = Σk σk∣uk(x) − vk(x)∣2` | [keshavkrishnan08/koopman-entropy-production](https://github.com/keshavkrishnan08/koopman-entropy-production) |
| 08 | RESEARCH | Path signatures + maximum mean discrepancy | `S(X) = (1, ∫dX, ∫∫dX⊗dX, …) · MMD2 = ‖μP − μQ‖2ℋ` | [issaz/signature-regime-detection](https://github.com/issaz/signature-regime-detection) |
| 09 | BACKGROUND | Persistent homology landscapes | `Lp(λ) = ‖λ‖p  over the persistence landscape of H1` | [mirkovicdev/CRASH-LANDSCAPES](https://github.com/mirkovicdev/CRASH-LANDSCAPES) |
| 10 | BACKGROUND | Stock-flow consistency (money as memory) | `Σi Bij = 0   for every sector column j` | [brianr747/SFC_models · AB-CE/abcFinance](https://github.com/brianr747/SFC_models) |

Full description of each — what it measures, where it plugs in, what to watch — is in `methods.json`
and in the [dashboard](math_atlas.html).

## What to build, in order

1. **Permutation entropy + Structure Rank** — the cheapest real edge. `entropy_features.py` in this folder
   implements it (Bandt-Pompe, m=3, delay=1, Lehmer-encoded patterns, rolling percentile rank).
2. **Transfer entropy** as a *validator*, not a trigger. Finite-sample bias means it needs a surrogate test
   before it gates anything.
3. **Selection entropy** — but see the caveat below; it is not gate-ready.
4. **Wasserstein + HMM** regime engine with the persistence governor (the part that stops intraday flip-flopping).

## Findings that change the design

- **The TDA negative result.** The persistence-landscape repo ran the experiment and published the answer:
  landscapes measure *decoupling*, they do not forecast crashes. Do not build a crash predictor on them.
- **Entropy levels generalise, entropy leadership does not.** The transfer-entropy work found that in its own
  out-of-sample run. Gate on levels and ranks; do not treat TE asymmetry as a durable signal.
- **The selection-entropy proxy barely separates structure from noise.** In the self-test here, white noise
  scored 0.498 bits and deterministic volatility blocks 0.589 — the wrong way round. The repo's own docstring
  calls it an illustrative proxy. Treat it as a research feature until it is re-estimated properly
  (k-NN or context-tree conditional entropy) on real bars.
- **Permutation entropy is a monotonicity measure, not a periodicity measure.** A clean sine wave scores ~0.54,
  not 0 — only a strictly monotone ramp scores 0. This matters: a trending-but-choppy tape will read mid-range.

## Repo scores

The Atlas score (0-100) is code health and reuse-readiness — maintenance, adoption, docs, tests, CI — not math quality.
The tier column in `repos.csv` is the judgment call from reading the source. Top of the set:

| Repo | Score | Tier | Why it matters |
|---|---|---|---|
| [bancaditalia/BeforeIT.jl](https://github.com/bancaditalia/BeforeIT.jl) | 92 | copy_edit | Best-maintained simulator here. Overkill for trading, right for policy/money experiments. |
| [Wadoudo02/crypto-venue-entropy](https://github.com/Wadoudo02/crypto-venue-entropy) | 88 | copy_edit | Best methods source in the set. Crypto-only results — port the math, re-test the thresholds on SPY/QQQ. |
| [tubakhxn/Market-Regime-Detection-System](https://github.com/tubakhxn/Market-Regime-Detection-System) | 88 | copy_edit | Good teaching baseline; features are generic. Useful as the benchmark your entropy gate must beat. |
| [INET-Complexity/ESL](https://github.com/INET-Complexity/ESL) | 88 | copy_edit | Use only for the money-theory half — a tested agent-based macro simulator. |
| [keshavkrishnan08/koopman-entropy-production](https://github.com/keshavkrishnan08/koopman-entropy-production) | 88 | copy_edit | Research-grade and genuinely novel, but a neural model with no tests. Not a 0DTE dependency. |
| [kratu/wess_hmm](https://github.com/kratu/wess_hmm) | 87 | copy_edit | Closest thing to a production regime engine. The persistence governor is the piece worth stealing. |
| [mirkovicdev/CRASH-LANDSCAPES](https://github.com/mirkovicdev/CRASH-LANDSCAPES) | 87 | copy_edit | Read it for the negative result. Saves you from building a crash predictor that only describes. |
| [harvard-growth-lab/py-ecomplexity](https://github.com/harvard-growth-lab/py-ecomplexity) | 87 | copy_edit | Country-trade data, not markets. Methodology reference at best. |
| [AB-CE/abcFinance](https://github.com/AB-CE/abcFinance) | 84 | copy_edit | The closest ABM to a monetary system with balance sheets. Stale since 2022 but tested. |
| [jayadevrana/pinescript-permutation-entropy-regime-indicator](https://github.com/jayadevrana/pinescript-permutation-entropy-regime-indicator) | 82 | copy_edit | Cheap, causal, bar-agnostic. Port the ranking logic to Python — do not depend on TradingView. |

All 34 rows, including the ones that are background reading only, are in `repos.csv`.

## Files

| File | What |
|---|---|
| `entropy_features.py` | Runnable port of the core measures. `python3 entropy_features.py` runs the self-test. |
| `methods.json` | The ten methods as data: formula, notation, what it measures, source, caveats. |
| `repos.csv` | 34 repos: URL, category, Atlas score, tier, verdict, notes. |
| `atlas_raw/` | Raw Capability Atlas candidate records, one per repo — the evidence trail. |
| `math_atlas.html` | The dashboard: equations, use, watch-outs, tiers. |
| `repo_scores.html` | The repo-by-repo score view. |
| `run_atlas.sh` | Re-runs the scoring pass from `repos.csv`. |

Compiled 2026-12-10. Paper: The, F. (2014), *Towards a General Theory of Data or a Social Theory of Money*, SSRN.
