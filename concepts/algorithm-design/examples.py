"""
AZWORXSCIENCE Mission 07 — Concept 02: Algorithm Design and Correctness
Concept ID: computer-science.algorithms.algorithm-design
Version: 0.1.0 | License: NOASSERTION

Educational, deterministic Python 3 implementations illustrating preconditions,
postconditions, loop invariants, termination variants, recursion, and
divide-and-conquer strategies.
"""

from __future__ import annotations

import math
from typing import Dict, List, Sequence, Tuple, Union

MAX_SEQUENCE_LEN = 100_000
MAX_RECURSION_DEPTH = 1_000
MAX_FACTORIAL_N = 100
MAX_EXP = 1_000_000


def find_maximum_with_invariant(
    values: Sequence[Union[int, float]],
) -> Tuple[Union[int, float], int]:
    """Return (max_value, first_index) from a non-empty numeric sequence.

    Precondition: values is a non-empty list/tuple of int or non-NaN float.
    Postcondition: returns (m, idx) with m == values[idx] and m >= x for all x in values.
    Loop Invariant: before iteration i, m == max(values[0..i-1]) and values[idx] == m.
    """
    if not isinstance(values, (list, tuple)) or len(values) == 0:
        raise ValueError("Precondition violated: values must be a non-empty sequence.")
    if len(values) > MAX_SEQUENCE_LEN:
        raise ValueError(f"Input length exceeds bounded limit {MAX_SEQUENCE_LEN}.")
    for v in values:
        if isinstance(v, bool) or not isinstance(v, (int, float)) or math.isnan(v):
            raise TypeError("All elements must be numeric (int or non-NaN float).")

    best_val = values[0]
    best_idx = 0
    assert best_val == values[best_idx]
    for i in range(1, len(values)):
        if values[i] > best_val:
            best_val = values[i]
            best_idx = i
        assert best_val == values[best_idx] and best_val >= values[i]
    return best_val, best_idx


def euclidean_gcd_iterative(a: int, b: int) -> Dict[str, Union[int, List[Tuple[int, int]]]]:
    """Compute gcd(a, b) iteratively with termination-variant assertion and trace.

    Precondition: integers a >= 0, b >= 0, and not (a == 0 and b == 0).
    Loop Invariant: gcd(x, y) == gcd(a, b).
    Termination Variant: y >= 0 strictly decreases each iteration.
    """
    if any(isinstance(v, bool) or not isinstance(v, int) for v in (a, b)):
        raise TypeError("a and b must be integers (not bool).")
    if a < 0 or b < 0 or (a == 0 and b == 0):
        raise ValueError(
            "Precondition violated: require a >= 0, b >= 0, and not (a == 0 and b == 0)."
        )
    x, y = a, b
    trace: List[Tuple[int, int]] = [(x, y)]
    while y != 0:
        prev_y = y
        x, y = y, x % y
        assert 0 <= y < prev_y, "Termination variant failed to strictly decrease."
        trace.append((x, y))
    return {"gcd": x, "steps": len(trace) - 1, "trace": trace}


def euclidean_gcd_recursive(a: int, b: int, _depth: int = 0) -> int:
    """Compute gcd(a, b) recursively with explicit bounded recursion depth."""
    if _depth == 0:
        if any(isinstance(v, bool) or not isinstance(v, int) for v in (a, b)):
            raise TypeError("a and b must be integers.")
        if a < 0 or b < 0 or (a == 0 and b == 0):
            raise ValueError("Precondition violated: require a >= 0, b >= 0, and not both zero.")
    if _depth > MAX_RECURSION_DEPTH:
        raise RecursionError("Maximum bounded recursion depth exceeded.")
    if b == 0:
        return a
    return euclidean_gcd_recursive(b, a % b, _depth + 1)


def fast_power_iterative(base: int, exponent: int) -> int:
    """Compute base**exponent via iterative binary exponentiation.

    Loop Invariant: result * (current_base ** rem) == base ** exponent.
    """
    if any(isinstance(v, bool) or not isinstance(v, int) for v in (base, exponent)):
        raise TypeError("base and exponent must be integers.")
    if exponent < 0 or exponent > MAX_EXP:
        raise ValueError(f"exponent must satisfy 0 <= exponent <= {MAX_EXP}.")
    result = 1
    current_base = base
    rem = exponent
    while rem > 0:
        if rem % 2 == 1:
            result *= current_base
        current_base *= current_base
        rem //= 2
    return result


def fast_power_divide_and_conquer(base: int, exponent: int, _depth: int = 0) -> int:
    """Compute base**exponent via recursive divide-and-conquer."""
    if _depth == 0:
        if any(isinstance(v, bool) or not isinstance(v, int) for v in (base, exponent)):
            raise TypeError("base and exponent must be integers.")
        if exponent < 0 or exponent > MAX_EXP:
            raise ValueError(f"exponent must satisfy 0 <= exponent <= {MAX_EXP}.")
    if _depth > MAX_RECURSION_DEPTH:
        raise RecursionError("Maximum bounded recursion depth exceeded.")
    if exponent == 0:
        return 1
    half = fast_power_divide_and_conquer(base, exponent // 2, _depth + 1)
    if exponent % 2 == 0:
        return half * half
    return half * half * base


def factorial_recursive(n: int) -> int:
    """Compute n! recursively for 0 <= n <= MAX_FACTORIAL_N."""
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("n must be an integer.")
    if n < 0 or n > MAX_FACTORIAL_N:
        raise ValueError(f"n must satisfy 0 <= n <= {MAX_FACTORIAL_N}.")
    if n == 0:
        return 1
    return n * factorial_recursive(n - 1)


def divide_and_conquer_sum(values: Sequence[int]) -> int:
    """Compute sum of an integer sequence via divide-and-conquer (empty sum = 0)."""
    if not isinstance(values, (list, tuple)):
        raise TypeError("values must be a list or tuple.")
    if len(values) > MAX_SEQUENCE_LEN:
        raise ValueError(f"Input length exceeds bounded limit {MAX_SEQUENCE_LEN}.")
    for v in values:
        if isinstance(v, bool) or not isinstance(v, int):
            raise TypeError("All elements must be integers.")

    def _helper(lo: int, hi: int, depth: int) -> int:
        if depth > MAX_RECURSION_DEPTH:
            raise RecursionError("Maximum bounded recursion depth exceeded.")
        if lo == hi:
            return 0
        if hi - lo == 1:
            return values[lo]
        mid = lo + (hi - lo) // 2
        return _helper(lo, mid, depth + 1) + _helper(mid, hi, depth + 1)

    return _helper(0, len(values), 0)


if __name__ == "__main__":
    print("find_maximum:", find_maximum_with_invariant([3, 1, 9, 4, 9, 2]))
    print("euclid(252, 105):", euclidean_gcd_iterative(252, 105))
    print("fast_power(2, 13):", fast_power_iterative(2, 13))
    print("divide_and_conquer_sum:", divide_and_conquer_sum([4, -1, 7, 7, 3]))
