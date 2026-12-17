# Evidence and Reproducibility Record — Trees and Graphs

- **Concept ID:** `computer-science.data-structures.trees-graphs`
- **Version:** `0.1.0` | **Validation Level:** `L0` (Preliminary Draft) | **License:** `NOASSERTION`
- **Date:** 2026-12-17

## 1. Source-to-Claim Mapping

| Principle / Claim | Supporting References |
| :--- | :--- |
| Graph representations, BFS, DFS, $\Theta(|V|+|E|)$ complexity | `cormen2022introduction` (Ch. 20), `mit6006s2020` (Lec. 9–10), `black2020dads` |
| Tree edge identity, height bounds, BST invariants & traversals | `lehman2015mathcs`, `cormen2022introduction` (Ch. 12), `shaffer2013dsa` (Ch. 5), `munir2024matdis` |
| Binary min-heap 0-based array invariant and $O(n)$ bottom-up heapify | `python3docs_heapq`, `cormen2022introduction` (Ch. 6) |

## 2. Actual Computational Verification

Execution took place in Python `3.11.8` (`Linux-4.19.0-gvisor-x86_64-with-glibc2.27`). All **22 / 22 sandbox tests PASSED**, verifying Campus graph BFS/DFS exact order and distances, adjacency matrix symmetry, disconnected Island Network 3-component decomposition, DAG vs. directed-cycle detection, balanced ($h=2$) vs. skewed ($h=6$) BST traversals and global invariant checks, and `BinaryMinHeap` cross-checked identically against Python `heapq`. Standalone exported file CI runs and live `core/validator.py` execution against `concept.schema.v1.1.0.json` remain pending.

## 3. Limitations & AI Disclosure

Self-balancing BST rotations (AVL/Red-Black), BST node deletion, strongly connected components, and weighted shortest-path algorithms (Dijkstra/Bellman–Ford) are deferred to intermediate packages. Prepared and sandbox-tested with AI assistance on 2026-12-17; **independent human review is deferred** (`L0`).
