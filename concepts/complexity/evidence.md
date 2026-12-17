# Evidence and Reproducibility Record — Time and Space Complexity

- **Concept ID:** `computer-science.algorithms.complexity`
- **Version:** `0.1.0` | **Validation Level:** `L0` (Preliminary Draft) | **License:** `NOASSERTION`
- **Date:** 2026-12-17

## 1. Source-to-Claim Mapping

| Claim / Theorem | Supporting References |
| :--- | :--- |
| Formal definitions of $O$, $\Omega$, $\Theta$ | `knuth1976bigomicron`, `cormen2022introduction` (Ch. 3), `black2020dads` |
| RAM cost model, operation counting, Master Theorem | `cormen2022introduction` (Ch. 2, 4), `mit6006s2020` (Lec. 1) |
| Complexity vs. measured wall-clock time & empirical caveats | `shaffer2013dsa` (Ch. 3), `sipser2013computation` (Ch. 7–8) |

## 2. Actual Computational Verification

Verification ran in Python `3.11.8` (`Linux-4.19.0-gvisor-x86_64-with-glibc2.27`) using deterministic operation counters exclusively (no wall-clock benchmarks). All **23 / 23 sandbox tests PASSED**, confirming exact growth values at $n \in \{1, 2, 4, 8, 16\}$ (`log_steps=5`, `merge_ops=64`, `pairs=120`, `2^n=65536` at $n=16$), exact uniform-present linear search mean `50.5` at $n=100$, exact Fibonacci call counts `C(15)=1973` and `C(20)=21891` (naive) versus `29` and `39` (memoized) versus `14` and `19` additions (iterative), and the duplicate-check trade-off (`1,225` comparisons vs. `50` hash probes at $n=50$). Standalone file execution in target repository CI and live `core/validator.py` checks against `concept.schema.v1.1.0.json` remain pending.

## 3. Limitations & AI Disclosure

Expected $O(n)$ hash-set duplicate detection assumes uniform hashing; adversarial hash collisions can degrade hash probes to $\Theta(n)$ per lookup. Prepared and verified in sandbox with AI assistance on 2026-12-17; **independent human scientific review is deferred** (`L0`).
