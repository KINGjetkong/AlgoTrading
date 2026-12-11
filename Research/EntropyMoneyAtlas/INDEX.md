# 2026-12-10 · entropy & money — repo math atlas

> VOS · GITHUB_REPO_SCAN_FINDINGS day folder · Josh King Madrid · research notes, paper only

**Seed:** Frederik The, *Towards a General Theory of Data or a Social Theory of Money* (SSRN, 2014) —
money is information, prices are its lossy compression, a crisis is a failure of that compression.

Repos scored: **34** · methods extracted: **10** · CORE: **4** · runnable port: `entropy_features.py`

**Depth note:** this folder is a metadata + source-reading pass through the Atlas GitHub adapter, not a
function-level index like the daily scan. Most of these repos are Julia / R / C++ theory code, where a
strategy-logic density score would be meaningless. The value here is in `methods/`, not in per-repo cards.

## The ten methods

| # | Tier | Method | Formula | Source |
|---|---|---|---|---|
| [01](methods/01-permutation-entropy-bandt-pompe.md) | CORE | Permutation entropy (Bandt–Pompe) | `Hpe = − 1/ln(m!) · Σπ p(π) ln p(π)` | https://github.com/jayadevrana/pinescript-permutation-entropy-regime-indicator |
| [02](methods/02-transfer-entropy.md) | CORE | Transfer entropy | `TEX→Y = H(Yt+1 ∣ Yt(k)) − H(Yt+1 ∣ Yt(k), Xt(l))` | https://github.com/Wadoudo02/crypto-venue-entropy |
| [03](methods/03-selection-entropy-conditional-entropy-of-the-next-regime.md) | CORE | Selection entropy (conditional entropy of the next regime) | `SE = H(St+1 ∣ Xt) = Σx p(x) Σs −p(s∣x) ln p(s∣x)` | https://github.com/Mioulin/selection-entropy-finance |
| [04](methods/04-wasserstein-regime-clustering-hmm.md) | CORE | Wasserstein regime clustering + HMM | `Wp(μ,ν) = ( infγ∈Γ(μ,ν) ∫ ∣x−y∣p dγ )1/p · P(zt ∣ x1:t)` | https://github.com/kratu/wess_hmm |
| [05](methods/05-integrated-autocorrelation-time.md) | USEFUL | Integrated autocorrelation time | `τint = 1 + 2 Σk=1K ρk` | https://github.com/Wadoudo02/crypto-venue-entropy |
| [06](methods/06-entropy-pooling-views-as-information-constraints.md) | USEFUL | Entropy pooling (views as information constraints) | `q* = argminq KL(q ‖ p)  s.t.  Eq[gi] = vi` | https://github.com/fortitudo-tech/fortitudo.tech |
| [07](methods/07-koopman-entropy-production.md) | RESEARCH | Koopman entropy production | `λk = e−(γk + iωk)τ · Ṡk = ωk2Ak/γk · I(x) = Σk σk∣uk(x) − vk(x)∣2` | https://github.com/keshavkrishnan08/koopman-entropy-production |
| [08](methods/08-path-signatures-maximum-mean-discrepancy.md) | RESEARCH | Path signatures + maximum mean discrepancy | `S(X) = (1, ∫dX, ∫∫dX⊗dX, …) · MMD2 = ‖μP − μQ‖2ℋ` | https://github.com/issaz/signature-regime-detection |
| [09](methods/09-persistent-homology-landscapes.md) | BACKGROUND | Persistent homology landscapes | `Lp(λ) = ‖λ‖p  over the persistence landscape of H1` | https://github.com/mirkovicdev/CRASH-LANDSCAPES |
| [10](methods/10-stock-flow-consistency-money-as-memory.md) | BACKGROUND | Stock-flow consistency (money as memory) | `Σi Bij = 0   for every sector column j` | https://github.com/brianr747/SFC_models |

## Repos ranked by Atlas score

Score = code health and reuse-readiness (maintenance, adoption, docs, tests, CI), 0-100. Not math quality.

| # | repo | score | tier | verdict | why it matters here |
|---|---|---|---|---|---|
| 1 | [bancaditalia/BeforeIT.jl](https://github.com/bancaditalia/BeforeIT.jl) | 92 | copy_edit | SIMULATE | Best-maintained simulator here. Overkill for trading, right for policy/money experiments. |
| 2 | [Wadoudo02/crypto-venue-entropy](https://github.com/Wadoudo02/crypto-venue-entropy) | 88 | copy_edit | BUILD ON | Best methods source in the set. Crypto-only results — port the math, re-test the thresholds on SPY/QQQ. |
| 3 | [tubakhxn/Market-Regime-Detection-System](https://github.com/tubakhxn/Market-Regime-Detection-System) | 88 | copy_edit | ADAPT | Good teaching baseline; features are generic. Useful as the benchmark your entropy gate must beat. |
| 4 | [INET-Complexity/ESL](https://github.com/INET-Complexity/ESL) | 88 | copy_edit | SIMULATE | Use only for the money-theory half — a tested agent-based macro simulator. |
| 5 | [keshavkrishnan08/koopman-entropy-production](https://github.com/keshavkrishnan08/koopman-entropy-production) | 88 | copy_edit | REFERENCE | Research-grade and genuinely novel, but a neural model with no tests. Not a 0DTE dependency. |
| 6 | [kratu/wess_hmm](https://github.com/kratu/wess_hmm) | 87 | copy_edit | BUILD ON | Closest thing to a production regime engine. The persistence governor is the piece worth stealing. |
| 7 | [mirkovicdev/CRASH-LANDSCAPES](https://github.com/mirkovicdev/CRASH-LANDSCAPES) | 87 | copy_edit | REFERENCE | Read it for the negative result. Saves you from building a crash predictor that only describes. |
| 8 | [harvard-growth-lab/py-ecomplexity](https://github.com/harvard-growth-lab/py-ecomplexity) | 87 | copy_edit | SKIP | Country-trade data, not markets. Methodology reference at best. |
| 9 | [AB-CE/abcFinance](https://github.com/AB-CE/abcFinance) | 84 | copy_edit | SIMULATE | The closest ABM to a monetary system with balance sheets. Stale since 2022 but tested. |
| 10 | [jayadevrana/pinescript-permutation-entropy-regime-indicator](https://github.com/jayadevrana/pinescript-permutation-entropy-regime-indicator) | 82 | copy_edit | BUILD ON | Cheap, causal, bar-agnostic. Port the ranking logic to Python — do not depend on TradingView. |
| 11 | [chirindaopensource/mapping_crisis_driven_market_dynamics](https://github.com/chirindaopensource/mapping_crisis_driven_market_dynamics) | 80 | adapt_pattern | BUILD ON | Cleanest TE codebase here. Direct reuse for a SPY-QQQ-VIX leadership graph. |
| 12 | [aaron-wheeler/Brokerage.jl](https://github.com/aaron-wheeler/Brokerage.jl) | 79 | adapt_pattern | SIMULATE | Modern and documented. Use it to stress-test market-structure hypotheses, not to trade. |
| 13 | [fortitudo-tech/fortitudo.tech](https://github.com/fortitudo-tech/fortitudo.tech) | 78 | reference_only | REFERENCE | The cleanest implementation of 'a view is information'. Read the math for the entropy-pooling formulation. |
| 14 | [Mioulin/selection-entropy-finance](https://github.com/Mioulin/selection-entropy-finance) | 78 | adapt_pattern | REFERENCE | Interesting metric, zero tests, zero adoption. Prototype only if PE and TE stall. |
| 15 | [FinancialComputingUCL/LOBFrame](https://github.com/FinancialComputingUCL/LOBFrame) | 76 | reference_only | REFERENCE | Serious framework, but needs LOB data and a deep-learning stack. Wrong horizon for 0DTE options. |
| 16 | [brianr747/SFC_models](https://github.com/brianr747/SFC_models) | 75 | adapt_pattern | SIMULATE | The formal version of 'money is memory'. Best SFC entry point for a Python shop. |
| 17 | [VincenzoManto/Doxa](https://github.com/VincenzoManto/Doxa) | 74 | reference_only | SKIP | Wrong problem — no information-theory core. |
| 18 | [Echobits06/Market-Regime-Classifier](https://github.com/Echobits06/Market-Regime-Classifier) | 72 | reference_only | REFERENCE | The gate-then-classify pattern is worth copying conceptually. |
| 19 | [karimkhemkapital/janus-anti-fragility-strategy](https://github.com/karimkhemkapital/janus-anti-fragility-strategy) | 72 | reference_only | REFERENCE | Interesting framing. Treat it as a paper, not code. |
| 20 | [juanhenao21/financial_response_spread_year](https://github.com/juanhenao21/financial_response_spread_year) | 71 | reference_only | REFERENCE | The 'price as a signal' side of microstructure. Academic notebook. |
| 21 | [joaomacalos/sfcr](https://github.com/joaomacalos/sfcr) | 70 | reference_only | REFERENCE | Well-used in the SFC community. R stack. |
| 22 | [Ali-Marandi/quantforge-enterprise](https://github.com/Ali-Marandi/quantforge-enterprise) | 70 | reference_only | SKIP | Too broad to audit. Nothing you cannot get from the focused repos. |
| 23 | [StxGuy/Econophysics](https://github.com/StxGuy/Econophysics) | 69 | adapt_pattern | REFERENCE | Good grounding in the physics vocabulary the paper leans on. Not a signal library. |
| 24 | [davidrpugh/sfi-complexity-mooc](https://github.com/davidrpugh/sfi-complexity-mooc) | 69 | adapt_pattern | REFERENCE | Learning material for the ontology behind the paper. Not code to ship. |
| 25 | [issaz/signature-regime-detection](https://github.com/issaz/signature-regime-detection) | 65 | reference_only | REFERENCE | Strong theory, no runnable package. Reference the paper, re-implement if you need it. |
| 26 | [aarshdayal/Market-Regime-Detection-Using-Shannon-Entropy](https://github.com/aarshdayal/Market-Regime-Detection-Using-Shannon-Entropy) | 65 | reference_only | REFERENCE | The no-look-ahead discipline is the lesson here. |
| 27 | [mariogutierrezroig/smite](https://github.com/mariogutierrezroig/smite) | 65 | reference_only | REFERENCE | Useful if you want coarse-grained TE that is robust to noise. |
| 28 | [Kalash-Somnathe/market-regime-detection](https://github.com/Kalash-Somnathe/market-regime-detection) | 65 | reference_only | SKIP | HTML repo. Read the concepts, nothing to run. |
| 29 | [u3ffrzi/Geopolital-Risk-analysis-on-GOLD-and-SPY-](https://github.com/u3ffrzi/Geopolital-Risk-analysis-on-GOLD-and-SPY-) | 60 | reference_only | REFERENCE | Macro-horizon, not intraday. R code. |
| 30 | [theo-dim/regime_detection_ml](https://github.com/theo-dim/regime_detection_ml) | 54 | reference_only | REFERENCE | Dated (2021). Superseded by wess_hmm. |
| 31 | [S120/PKSFC](https://github.com/S120/PKSFC) | 54 | reference_only | REFERENCE | Academic reference. |
| 32 | [bz2341/Random-Network-for-financial-risk-contagion](https://github.com/bz2341/Random-Network-for-financial-risk-contagion) | 54 | reference_only | REFERENCE | Directly relevant to 'crisis as information failure'. 2018 code. |
| 33 | [zylMozart/HE7001_Mathematical_Economics_Project](https://github.com/zylMozart/HE7001_Mathematical_Economics_Project) | 54 | reference_only | SKIP | Student project, no reusable surface. |
| 34 | [fiquant/marketsimulator](https://github.com/fiquant/marketsimulator) | 54 | reference_only | SKIP | Abandoned for a decade. |

## Findings that change the design

- **The TDA negative result.** Persistence landscapes measure decoupling, not crashes — the source repo
  published that conclusion itself. Do not build a crash predictor on them.
- **Entropy levels generalise, entropy leadership does not.** From the transfer-entropy repo's own
  out-of-sample run. Gate on levels and ranks, not on TE asymmetry.
- **The selection-entropy proxy barely separates structure from noise.** In the self-test in this folder,
  white noise scored 0.498 bits and deterministic volatility blocks 0.589 — wrong way round. Not gate-ready.
- **Permutation entropy measures monotonicity, not periodicity.** A clean sine scores ~0.54; only a
  monotone ramp scores 0. A trending-but-choppy tape reads mid-range.

## Files

| File | What |
|---|---|
| `README.md` | The full write-up: paper-to-math translation, build order, caveats. |
| `methods/` | One card per method: equation, what it measures, where it plugs in, caveats. |
| `entropy_features.py` | Runnable port of permutation entropy + Structure Rank + selection entropy + tau_int. |
| `math_atlas.html` | The dashboard view. |
| `repo_scores.html` | Repo-by-repo score view. |
| `INDEX.csv` | The ranked repo table as data. |
| `repos.csv` | All 34 repos with category, score, tier, verdict, notes. |
| `methods.json` | The ten methods as machine-readable data. |
| `atlas_raw/` | Raw Atlas candidate record per repo — the evidence trail. |
| `run_atlas.sh` | Re-runs the scoring pass. |
