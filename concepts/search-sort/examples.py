"""
AZWORXSCIENCE Mission 07 — Concept 06: Searching and Sorting
Concept ID: computer-science.algorithms.search-sort
Version: 0.1.0 | License: NOASSERTION

Educational, deterministic Python 3 implementations of linear search, binary
search, bubble sort, selection sort, insertion sort, merge sort, iterative
in-place quicksort (O(log n) worst-case stack), heapsort, and exact
decision-tree comparison lower-bound calculations.
"""

from __future__ import annotations

import math
from typing import Callable, Dict, List, Sequence, Tuple, TypeVar

T = TypeVar("T")
MAX_SORT_N = 10_000


def _validate_list(items: Sequence[T]) -> List[T]:
    if not isinstance(items, (list, tuple)):
        raise TypeError("Input must be a list or tuple.")
    if len(items) > MAX_SORT_N:
        raise ValueError(f"Input size {len(items)} exceeds bounded limit {MAX_SORT_N}.")
    return list(items)


def is_non_decreasing(items: Sequence[T], key: Callable[[T], object] = lambda x: x) -> bool:
    return all(key(items[i]) <= key(items[i + 1]) for i in range(len(items) - 1))  # type: ignore[operator]


def linear_search(items: Sequence[T], target: T) -> Tuple[int, int]:
    """Return (first_index_or_-1, comparisons). Works on unsorted sequences."""
    arr = _validate_list(items)
    comps = 0
    for i, val in enumerate(arr):
        comps += 1
        if val == target:
            return i, comps
    return -1, comps


def binary_search(items: Sequence[T], target: T, verify_sorted: bool = True) -> Tuple[int, int]:
    """Iterative binary search returning (index_or_-1, comparisons).

    Precondition: items is sorted in non-decreasing order.
    Uses overflow-safe midpoint formula mid = lo + (hi - lo) // 2.
    """
    arr = _validate_list(items)
    if verify_sorted and not is_non_decreasing(arr):
        raise ValueError("Precondition violated: binary_search requires a non-decreasing sorted sequence.")
    lo, hi = 0, len(arr) - 1
    comps = 0
    while lo <= hi:
        mid = lo + (hi - lo) // 2
        comps += 1
        if arr[mid] == target:
            return mid, comps
        if arr[mid] < target:  # type: ignore[operator]
            lo = mid + 1
        else:
            hi = mid - 1
    return -1, comps


def bubble_sort(items: Sequence[T], key: Callable[[T], object] = lambda x: x) -> Tuple[List[T], Dict[str, int]]:
    """Adaptive Bubble Sort with early-exit flag: stable, in-place on working copy."""
    arr = _validate_list(items)
    n = len(arr)
    comps = 0
    swaps = 0
    for i in range(n):
        swapped = False
        for j in range(0, n - 1 - i):
            comps += 1
            if key(arr[j]) > key(arr[j + 1]):  # type: ignore[operator]
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swaps += 1
                swapped = True
        if not swapped:
            break
    return arr, {"comparisons": comps, "swaps": swaps}


def selection_sort(items: Sequence[T], key: Callable[[T], object] = lambda x: x) -> Tuple[List[T], Dict[str, int]]:
    """In-place Selection Sort: always n(n-1)/2 comparisons, <= n-1 swaps, NOT stable."""
    arr = _validate_list(items)
    n = len(arr)
    comps = 0
    swaps = 0
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            comps += 1
            if key(arr[j]) < key(arr[min_idx]):  # type: ignore[operator]
                min_idx = j
        if min_idx != i:
            arr[i], arr[min_idx] = arr[min_idx], arr[i]
            swaps += 1
    return arr, {"comparisons": comps, "swaps": swaps}


def insertion_sort(items: Sequence[T], key: Callable[[T], object] = lambda x: x) -> Tuple[List[T], Dict[str, int]]:
    """Adaptive Insertion Sort: stable, in-place, Theta(n) best case, Theta(n^2) worst case."""
    arr = _validate_list(items)
    comps = 0
    shifts = 0
    for i in range(1, len(arr)):
        current = arr[i]
        curr_key = key(current)
        j = i - 1
        while j >= 0:
            comps += 1
            if key(arr[j]) > curr_key:  # type: ignore[operator]
                arr[j + 1] = arr[j]
                shifts += 1
                j -= 1
            else:
                break
        arr[j + 1] = current
    return arr, {"comparisons": comps, "shifts": shifts}


def merge_sort(items: Sequence[T], key: Callable[[T], object] = lambda x: x) -> Tuple[List[T], Dict[str, int]]:
    """Top-down Merge Sort: stable, Theta(n log n) all cases, Theta(n) auxiliary space."""
    arr = _validate_list(items)
    stats = {"comparisons": 0}

    def _sort(sub: List[T]) -> List[T]:
        if len(sub) <= 1:
            return sub
        mid = len(sub) // 2
        left = _sort(sub[:mid])
        right = _sort(sub[mid:])
        merged: List[T] = []
        i = j = 0
        while i < len(left) and j < len(right):
            stats["comparisons"] += 1
            if key(left[i]) <= key(right[j]):  # type: ignore[operator]
                merged.append(left[i])
                i += 1
            else:
                merged.append(right[j])
                j += 1
        merged.extend(left[i:])
        merged.extend(right[j:])
        return merged

    return _sort(arr), stats


def quicksort(
    items: Sequence[T],
    key: Callable[[T], object] = lambda x: x,
    pivot_strategy: str = "median_of_three",
) -> Tuple[List[T], Dict[str, int]]:
    """Iterative in-place Quicksort with O(log n) worst-case explicit stack depth.

    Supports pivot_strategy in {'last', 'median_of_three'}. NOT stable in general.
    """
    if pivot_strategy not in ("last", "median_of_three"):
        raise ValueError("pivot_strategy must be 'last' or 'median_of_three'.")
    arr = _validate_list(items)
    comps = 0
    swaps = 0
    max_stack = 0
    if len(arr) <= 1:
        return arr, {"comparisons": 0, "swaps": 0, "max_stack_depth": 0}

    stack: List[Tuple[int, int]] = [(0, len(arr) - 1)]
    while stack:
        max_stack = max(max_stack, len(stack))
        lo, hi = stack.pop()
        if lo >= hi:
            continue
        if pivot_strategy == "median_of_three":
            mid = lo + (hi - lo) // 2
            if key(arr[mid]) < key(arr[lo]):  # type: ignore[operator]
                arr[lo], arr[mid] = arr[mid], arr[lo]
                swaps += 1
            if key(arr[hi]) < key(arr[lo]):  # type: ignore[operator]
                arr[lo], arr[hi] = arr[hi], arr[lo]
                swaps += 1
            if key(arr[mid]) < key(arr[hi]):  # type: ignore[operator]
                arr[mid], arr[hi] = arr[hi], arr[mid]
                swaps += 1
            comps += 3
        pivot_key = key(arr[hi])
        i = lo
        for j in range(lo, hi):
            comps += 1
            if key(arr[j]) <= pivot_key:  # type: ignore[operator]
                if i != j:
                    arr[i], arr[j] = arr[j], arr[i]
                    swaps += 1
                i += 1
        if i != hi:
            arr[i], arr[hi] = arr[hi], arr[i]
            swaps += 1
        left_len = i - 1 - lo
        right_len = hi - (i + 1)
        if left_len > right_len:
            if lo < i - 1:
                stack.append((lo, i - 1))
            if i + 1 < hi:
                stack.append((i + 1, hi))
        else:
            if i + 1 < hi:
                stack.append((i + 1, hi))
            if lo < i - 1:
                stack.append((lo, i - 1))
    return arr, {"comparisons": comps, "swaps": swaps, "max_stack_depth": max_stack}


def heapsort(items: Sequence[T], key: Callable[[T], object] = lambda x: x) -> Tuple[List[T], Dict[str, int]]:
    """In-place Heapsort using a max-heap: Theta(n log n) worst time, O(1) aux space, NOT stable."""
    arr = _validate_list(items)
    n = len(arr)
    comps = 0
    swaps = 0

    def sift_down(start: int, end: int) -> None:
        nonlocal comps, swaps
        root = start
        while True:
            left = 2 * root + 1
            if left > end:
                break
            largest = root
            comps += 1
            if key(arr[left]) > key(arr[largest]):  # type: ignore[operator]
                largest = left
            right = left + 1
            if right <= end:
                comps += 1
                if key(arr[right]) > key(arr[largest]):  # type: ignore[operator]
                    largest = right
            if largest != root:
                arr[root], arr[largest] = arr[largest], arr[root]
                swaps += 1
                root = largest
            else:
                break

    for start in range(n // 2 - 1, -1, -1):
        sift_down(start, n - 1)
    for end in range(n - 1, 0, -1):
        arr[0], arr[end] = arr[end], arr[0]
        swaps += 1
        sift_down(0, end - 1)
    return arr, {"comparisons": comps, "swaps": swaps}


def comparison_sort_lower_bound(n: int) -> Dict[str, float]:
    """Return exact decision-tree lower bound ceil(log2(n!)) and Stirling approximation."""
    if isinstance(n, bool) or not isinstance(n, int) or n < 0 or n > 1000:
        raise ValueError("n must be an integer in [0, 1000].")
    if n <= 1:
        return {"n": n, "exact_ceil_log2_n_fact": 0, "exact_log2_n_fact": 0.0, "stirling_approx": 0.0}
    exact_log2 = math.lgamma(n + 1) / math.log(2)
    fact = math.factorial(n)
    ceil_val = (fact - 1).bit_length()
    stirling = n * math.log2(n) - n / math.log(2) + 0.5 * math.log2(2 * math.pi * n)
    return {
        "n": n,
        "exact_ceil_log2_n_fact": ceil_val,
        "exact_log2_n_fact": round(exact_log2, 4),
        "stirling_approx": round(stirling, 4),
    }


if __name__ == "__main__":
    sample = [12, -4, 7, 0, 19, -4, 3, 8, 1]
    print("Merge sort:", merge_sort(sample))
    print("Quicksort (med3):", quicksort(sample))
    print("Heapsort:", heapsort(sample))
    print("Decision-tree lower bound (n=16):", comparison_sort_lower_bound(16))
