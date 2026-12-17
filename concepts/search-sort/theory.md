# Searching and Sorting

**Concept ID:** `computer-science.algorithms.search-sort`  
**Version:** `0.1.0` | **Validation Level:** `L0` (Preliminary Draft) | **Prerequisites:** `computer-science.data-structures.linear`, `computer-science.algorithms.complexity`

---

## 1. Search Problem Formulation: Linear Search vs. Binary Search

Given sequence $A[0..n-1]$ and target key $x$, the **search problem** returns an index $i$ with $A[i] = x$, or `-1` proving $x \notin A$. **Linear (sequential) search** checks elements left-to-right without any ordering precondition (`black2020dads`, `linearSearch`), running in $\Theta(1)$ best, $\Theta(n)$ worst, and $(n+1)/2 = \Theta(n)$ average assuming uniform $1/n$ presence over distinct keys.

**Binary search** halves an active interval `[lo, hi]` by testing `A[mid]` against $x$, completing in $\Theta(\log n)$ worst/average time ($\le \lfloor \log_2 n \rfloor + 1$ comparisons) and $O(1)$ iterative auxiliary space (`black2020dads`, `binarySearch`; `python3docs_bisect`). Binary search imposes two strict requirements: (1) **monotonic sorted order** ($A[0] \le \dots \le A[n-1]$; unsorted inputs silently discard the matching half) and (2) **$O(1)$ random access** (on a linked list, midpoint traversal degrades total time to $O(n)$). To avoid fixed-width integer overflow when `lo + hi > TMax` in languages like C/Java, implementations compute `mid = lo + (hi - lo) // 2` (`black2020dads`). Python's `bisect.bisect_left` and `bisect.bisect_right` locate insertion points for duplicates in $O(\log n)$, though `bisect.insort` remains $O(n)$ because array insertion shifts trailing elements (`python3docs_bisect`).

---

## 2. Sorting Problem Formulation, Stability, and In-Place Execution

Given sequence $S$ of length $n$ over a totally ordered domain, a valid **sorting algorithm** produces $S'$ satisfying both **non-decreasing order** ($S'[0] \le \dots \le S'[n-1]$) and **multiset permutation preservation** ($S'$ contains the exact same elements with identical multiplicities; `black2020dads`, `sort`; `knuth1998taocp3`, Ch. 5). A sort is **stable** if equal-key elements retain their original relative order (critical for multi-key sorting and guaranteed by Python's Timsort; `python3docs_sorting`), and **in-place** if auxiliary working memory is $O(1)$ or $O(\log n)$ call stack (`black2020dads`, `inplacesort`).

---

## 3. Canonical Comparison-Based Sorting Algorithms and Complexity Matrix

Elementary $\Theta(n^2)$ sorts include **Bubble Sort** (early-exit adaptive, stable, in-place, $\Theta(n)$ best on sorted data), **Selection Sort** (always $\binom{n}{2}$ comparisons regardless of input, $\le n-1$ swaps, in-place, **unstable** in swap form—counterexample `[(2,'a'), (2,'b'), (1,'c')] -> [(1,'c'), (2,'b'), (2,'a')]`), and **Insertion Sort** (adaptive $O(n + I)$ where $I$ is inversion count, stable, in-place, excellent on small or nearly sorted arrays; `cormen2022introduction`, Ch. 2).

Efficient $O(n \log n)$ sorts include **Merge Sort** (divide-and-conquer, guaranteed $\Theta(n \log n)$ all cases, stable via `<=` tie-breaking, $\Theta(n)$ auxiliary space), **Quicksort** (Hoare partitioning around a pivot; expected $\Theta(n \log n)$ under uniform random permutations or random pivots, tight cache locality, $O(\log n)$ explicit stack space when processing the smaller subarray first, $\Theta(n^2)$ worst case on bad pivots such as last-element on sorted input, unstable; `hoare1962quicksort`; `cormen2022introduction`, Ch. 7), and **Heapsort** (Williams 1964 + Floyd's $O(n)$ bottom-up heapify; guaranteed $\Theta(n \log n)$ worst-case time and $O(1)$ auxiliary space, unstable, weaker cache locality; `williams1964heapsort`; `floyd1964treesort`; `cormen2022introduction`, Ch. 6).

*(Assumptions: word-RAM pairwise comparison model; Quicksort average case assumes uniform random permutations or independent random pivots; iterative Quicksort pushes larger partition first.)*

| Algorithm | Best Time | Average Time | Worst Time | Aux Space | Stable? | In-Place? |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Bubble Sort (early-exit) | $\Theta(n)$ | $\Theta(n^2)$ | $\Theta(n^2)$ | $O(1)$ | Yes | Yes |
| Selection Sort | $\Theta(n^2)$ | $\Theta(n^2)$ | $\Theta(n^2)$ | $O(1)$ | No (swap) | Yes |
| Insertion Sort | $\Theta(n)$ | $\Theta(n^2)$ | $\Theta(n^2)$ | $O(1)$ | Yes | Yes |
| Merge Sort (array) | $\Theta(n \log n)$ | $\Theta(n \log n)$ | $\Theta(n \log n)$ | $\Theta(n)$ | Yes | No |
| Quicksort (in-place) | $\Theta(n \log n)$ | $\Theta(n \log n)$* | $\Theta(n^2)$ | $O(\log n)$ | No | Yes |
| Heapsort | $\Theta(n \log n)$ | $\Theta(n \log n)$ | $\Theta(n \log n)$ | $O(1)$ | No | Yes |

---

## 4. Comparison-Based Lower Bound and Algorithm Selection Trade-Offs

In the pairwise comparison model, any deterministic sort on $n$ distinct keys forms a binary decision tree with at least $n!$ leaves (`cormen2022introduction`, Sec. 8.1; `knuth1998taocp3`, Ch. 5), forcing worst-case height $h \ge \lceil \log_2(n!) \rceil = \Omega(n \log n)$ (e.g., 16 comparisons at $n=8$ and 296 at $n=64$). This lower bound holds **strictly under the comparison-only model**: non-comparison sorts (Counting Sort, Radix Sort) achieve linear time when integer key ranges or digit lengths are bounded.

Crucially, **no single sorting or searching algorithm is universally optimal** across every input, memory constraint, and hardware platform (`black2020dads`, `sort`). Insertion sort dominates small or nearly sorted inputs (7 comparisons on sorted $n=8$ vs. Merge Sort's 12 and Heapsort's 27); Merge Sort and Python's adaptive **Timsort** (`python3docs_sorting`) provide guaranteed stability; Heapsort simultaneously guarantees $O(n \log n)$ worst-case time and $O(1)$ space; production in-place libraries like **Introsort** blend Quicksort, Heapsort fallback, and Insertion Sort; and one-off lookups on unsorted arrays favor linear search ($\Theta(n)$) over sorting first ($\Theta(n \log n)$).

---

## 5. Common Misconceptions, Assumptions, and Limitations

1. **"Sorting is always impossible faster than $\Omega(n \log n)$."** False: the bound applies only to pure comparison-based sorts; bounded integer domains allow $O(n + k)$ Counting Sort or Radix Sort.
2. **"Quicksort is always faster and strictly $O(n \log n)$."** False: adversarial pivot choices trigger $\Theta(n^2)$ comparisons (28 comparisons on sorted $n=8$ with last-element pivot) unless mitigated by randomization or hybrid fallbacks.
3. **"Testing `is_non_decreasing(out)` proves a sorting implementation is correct."** False: returning `[0, 0, ..., 0]` is sorted! Verification must check *both* ordering and exact multiset preservation (`Counter(out) == Counter(in)`).

**Assumptions & Limitations:** Keys must form a consistent total order (`NaN` violates strict weak ordering and breaks comparison sorts); educational implementations cap input length at `MAX_SORT_N = 10,000` and omit external disk sorting and 3-way Dutch National Flag partitioning.
