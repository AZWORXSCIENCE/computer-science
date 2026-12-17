# Evidence and Reproducibility Record — Searching and Sorting

- **Concept ID:** `computer-science.algorithms.search-sort`
- **Version:** `0.1.0` | **Validation Level:** `L0` (Preliminary Draft) | **License:** `NOASSERTION`
- **Date:** 2026-12-17

## 1. Source-to-Claim Mapping

| Principle / Claim | Supporting References |
| :--- | :--- |
| Search & sort problem definitions, overflow-safe midpoint, stability, in-place taxonomy | `black2020dads`, `knuth1998taocp3` (Ch. 5–6), `python3docs_bisect`, `python3docs_sorting` |
| Quicksort design, expected $O(n \log n)$ analysis, $O(\log n)$ stack bound | `hoare1962quicksort`, `cormen2022introduction` (Ch. 7) |
| Heapsort and $O(n)$ bottom-up heapify | `williams1964heapsort`, `floyd1964treesort`, `cormen2022introduction` (Ch. 6) |
| $\Omega(n \log n)$ comparison-based decision-tree lower bound | `cormen2022introduction` (Sec. 8.1), `knuth1998taocp3` (Ch. 5), `shaffer2013dsa` (Sec. 7.9) |

## 2. Actual Computational Verification

Execution ran in Python `3.11.8` (`Linux-4.19.0-gvisor-x86_64-with-glibc2.27`). All **63 / 63 sandbox tests PASSED**: 8 search tests (including rejection of unsorted inputs in `binary_search`), 42 sorting matrix checks (7 sorting variants $\times$ 6 datasets verifying `is_non_decreasing`, `Counter(out) == Counter(orig)`, and exact agreement with Python `sorted()`), 5 stability/instability tests confirming stability of Bubble, Insertion, and Merge sort alongside explicit counterexamples for Selection Sort (`[(1,'c'), (2,'b'), (2,'a')]`) and Heapsort, 6 operation-count and invalid-input checks (`insertion_sort` sorted $n=8 \to 7$ comps / 0 shifts; `selection_sort` sorted $n=8 \to 28$ comps; `quicksort(pivot='last')` sorted $n=8 \to 28$ comps), and 2 decision-tree lower-bound tests (`n=8 -> 16`, `n=16 -> 45`; plus `n=64 -> 296` vs. Stirling `295.9933`). Standalone exported file execution in target GitHub repository CI and live `core/validator.py` checks against `concept.schema.v1.1.0.json` remain unexecuted.

## 3. Limitations & AI Disclosure

Non-comparison sorting algorithms (Counting Sort, Radix Sort, Bucket Sort), 3-way Dutch National Flag partitioning, and external disk sorting fall outside this introductory package. Prepared and sandbox-tested with AI assistance on 2026-12-17; **independent human scientific review is deferred**, and validation remains strictly `L0`.
