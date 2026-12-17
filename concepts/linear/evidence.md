# Evidence and Reproducibility Record — Linear Data Structures

- **Concept ID:** `computer-science.data-structures.linear`
- **Version:** `0.1.0` | **Validation Level:** `L0` (Preliminary Draft) | **License:** `NOASSERTION`
- **Date:** 2026-12-17

## 1. Source-to-Claim Mapping

| Principle / Claim | Supporting References |
| :--- | :--- |
| ADT vs. concrete implementation separation | `shaffer2013dsa` (Sec. 1.2), `black2020dads`, `mit6006s2020` (Lec. 2) |
| Arrays, linked lists, stacks, queues, deques | `cormen2022introduction` (Ch. 10), `knuth1997taocp1` (Ch. 2) |
| Aggregate & potential amortized analysis of dynamic arrays | `tarjan1985amortized`, `cormen2022introduction` (Ch. 16) |
| Python `list` vs. `collections.deque` complexity | `python3docs_collections` |

## 2. Actual Computational Verification

Execution took place in Python `3.11.8` (`Linux-4.19.0-gvisor-x86_64-with-glibc2.27`). All **18 / 18 sandbox tests PASSED**, verifying `DynamicArray` exact write counts across $n \in \{1, 2, 4, 8, 16, 17, 64, 1000\}$ (post-resize peak `2.8235` writes/append at $n=17$; `2,023` total writes at $n=1000$), `DoublyLinkedList.check_invariants()` forward/backward symmetry, and `CircularArrayQueue` wraparound + resize preservation (`[1, 2, 3, 4, 5, 6]`). Note that `DynamicArray._resize` in the exported `examples.py` includes an added defensive guard (`or new_capacity <= self._capacity`) for the `MAX_CAPACITY` saturation edge case; standalone repository CI execution and live `core/validator.py` validation against `concept.schema.v1.1.0.json` remain unexecuted.

## 3. Limitations & AI Disclosure

Educational `DynamicArray` implements growth without shrinking (shrinking requires a $1/4$ threshold to prevent thrashing). Prepared and sandbox-tested with AI assistance on 2026-12-17; **independent human review is deferred** (`L0`).
