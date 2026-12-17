"""
AZWORXSCIENCE Mission 07 — Concept 03: Time and Space Complexity
Concept ID: computer-science.algorithms.complexity
Version: 0.1.0 | License: NOASSERTION

Deterministic Python 3 operation-counting models illustrating growth classes,
explicitly parameterized average-case analysis, recurrences, and time-space
trade-offs without relying on hardware-dependent wall-clock benchmarks.
"""

from __future__ import annotations

import math
from typing import Dict, Sequence, Tuple

MAX_N_QUADRATIC = 2_000
MAX_N_EXPONENTIAL = 20
MAX_FIB_N = 1_000


def constant_lookup(arr: Sequence[int], index: int) -> Tuple[int, int]:
    """O(1) direct index lookup returning (value, operations)."""
    if not isinstance(arr, (list, tuple)) or len(arr) == 0:
        raise ValueError("arr must be a non-empty sequence.")
    if isinstance(index, bool) or not isinstance(index, int) or not (0 <= index < len(arr)):
        raise IndexError("index out of valid range [0, len(arr)-1].")
    return arr[index], 1


def logarithmic_halving_steps(n: int) -> int:
    """Count exact halving steps floor(log2(n)) + 1 for integer n >= 1."""
    if isinstance(n, bool) or not isinstance(n, int) or n < 1:
        raise ValueError("n must be an integer >= 1.")
    steps = 0
    size = n
    while size > 0:
        steps += 1
        size //= 2
    assert steps == int(math.floor(math.log2(n))) + 1
    return steps


def linear_scan_search(arr: Sequence[int], target: int) -> Dict[str, int]:
    """Linear scan returning first matching index (-1 if absent) and exact comparison count."""
    if not isinstance(arr, (list, tuple)):
        raise TypeError("arr must be a list or tuple.")
    comparisons = 0
    for idx, val in enumerate(arr):
        comparisons += 1
        if val == target:
            return {"index": idx, "comparisons": comparisons}
    return {"index": -1, "comparisons": comparisons}


def linear_search_case_analysis(n: int) -> Dict[str, float]:
    """Best, worst, and uniform-present average comparisons on n distinct items.

    Distributional assumption: target is present in arr and uniformly distributed
    across all n indices (probability 1/n each), yielding analytical mean (n + 1)/2.
    """
    if isinstance(n, bool) or not isinstance(n, int) or n < 1 or n > 10_000:
        raise ValueError("n must be an integer in [1, 10000].")
    arr = list(range(n))
    counts = [linear_scan_search(arr, target)["comparisons"] for target in arr]
    absent_count = linear_scan_search(arr, -1)["comparisons"]
    avg_empirical = sum(counts) / n
    avg_analytical = (n + 1) / 2.0
    assert math.isclose(avg_empirical, avg_analytical, rel_tol=0.0, abs_tol=1e-12)
    return {
        "n": n,
        "best_present": min(counts),
        "worst_present": max(counts),
        "worst_absent": absent_count,
        "average_present_empirical": avg_empirical,
        "average_present_analytical": avg_analytical,
    }


def linearithmic_merge_operations(n: int) -> int:
    """Exact merge-level work for T(n) = T(floor(n/2)) + T(ceil(n/2)) + n, T(1) = 0."""
    if isinstance(n, bool) or not isinstance(n, int) or n < 0 or n > 100_000:
        raise ValueError("n must be an integer in [0, 100000].")
    if n <= 1:
        return 0
    left = n // 2
    right = n - left
    return linearithmic_merge_operations(left) + linearithmic_merge_operations(right) + n


def quadratic_unique_pairs_count(arr: Sequence[int]) -> Dict[str, int]:
    """Count unordered pairs (i < j) and equal-value pairs; exact comparisons = n(n-1)/2."""
    if not isinstance(arr, (list, tuple)):
        raise TypeError("arr must be a list or tuple.")
    n = len(arr)
    if n > MAX_N_QUADRATIC:
        raise ValueError(f"n exceeds quadratic bound {MAX_N_QUADRATIC}.")
    comparisons = 0
    equal_pairs = 0
    for i in range(n):
        for j in range(i + 1, n):
            comparisons += 1
            if arr[i] == arr[j]:
                equal_pairs += 1
    assert comparisons == n * (n - 1) // 2
    return {"n": n, "comparisons": comparisons, "equal_pairs": equal_pairs}


def exponential_subset_count(n: int) -> int:
    """Bounded recursive subset-tree leaf count verifying exact 2^n growth (n <= 20)."""
    if isinstance(n, bool) or not isinstance(n, int) or not (0 <= n <= MAX_N_EXPONENTIAL):
        raise ValueError(f"n must be an integer in [0, {MAX_N_EXPONENTIAL}].")
    if n == 0:
        return 1
    return exponential_subset_count(n - 1) + exponential_subset_count(n - 1)


def fibonacci_tradeoff_compare(n: int) -> Dict[str, Dict[str, int]]:
    """Compare iterative O(1)-space, memoized O(n)-space, and bounded naive recursive Fibonacci."""
    if isinstance(n, bool) or not isinstance(n, int) or not (0 <= n <= MAX_FIB_N):
        raise ValueError(f"n must be an integer in [0, {MAX_FIB_N}].")

    iter_steps = 0
    if n == 0:
        iter_val = 0
    elif n == 1:
        iter_val = 1
    else:
        a, b = 0, 1
        for _ in range(2, n + 1):
            a, b = b, a + b
            iter_steps += 1
        iter_val = b

    memo: Dict[int, int] = {0: 0, 1: 1}
    memo_calls = 0

    def _fib_memo(k: int) -> int:
        nonlocal memo_calls
        memo_calls += 1
        if k in memo:
            return memo[k]
        memo[k] = _fib_memo(k - 1) + _fib_memo(k - 2)
        return memo[k]

    memo_val = _fib_memo(n)
    assert memo_val == iter_val

    res: Dict[str, Dict[str, int]] = {
        "iterative_O1_space": {"value": iter_val, "additions": iter_steps, "aux_vars": 2},
        "memoized_On_space": {"value": memo_val, "calls": memo_calls, "table_entries": len(memo)},
    }

    if n <= MAX_N_EXPONENTIAL:
        naive_calls = 0

        def _fib_naive(k: int) -> int:
            nonlocal naive_calls
            naive_calls += 1
            if k <= 1:
                return k
            return _fib_naive(k - 1) + _fib_naive(k - 2)

        naive_val = _fib_naive(n)
        assert naive_val == iter_val
        res["naive_recursive"] = {
            "value": naive_val,
            "calls": naive_calls,
            "max_stack_depth": max(1, n),
        }
    return res


def has_duplicate_quadratic_O1_space(arr: Sequence[int]) -> Tuple[bool, int]:
    """O(n^2) worst-case time, O(1) auxiliary space duplicate detector."""
    if not isinstance(arr, (list, tuple)) or len(arr) > MAX_N_QUADRATIC:
        raise ValueError(f"arr must be a sequence with length <= {MAX_N_QUADRATIC}.")
    comps = 0
    n = len(arr)
    for i in range(n):
        for j in range(i + 1, n):
            comps += 1
            if arr[i] == arr[j]:
                return True, comps
    return False, comps


def has_duplicate_hashset_On_space(arr: Sequence[int]) -> Tuple[bool, int, int]:
    """Expected O(n) time (under uniform hashing), O(n) auxiliary space duplicate detector."""
    if not isinstance(arr, (list, tuple)):
        raise TypeError("arr must be a list or tuple.")
    seen = set()
    probes = 0
    for x in arr:
        probes += 1
        if x in seen:
            return True, probes, len(seen)
        seen.add(x)
    return False, probes, len(seen)


if __name__ == "__main__":
    print("Linear search analysis (n=100):", linear_search_case_analysis(100))
    print("Fib(15) trade-off:", fibonacci_tradeoff_compare(15))
    print("Fib(20) trade-off:", fibonacci_tradeoff_compare(20))
