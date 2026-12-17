# Algorithm Design and Correctness

**Concept ID:** `computer-science.algorithms.algorithm-design`  
**Version:** `0.1.0` | **Validation Level:** `L0` (Preliminary Draft) | **Prerequisite:** `computer-science.fundamentals.representation`

---

## 1. Computational Problems and the Definition of an Algorithm

A **computational problem** specifies a binary relation between a set of valid **inputs** (problem instances) and acceptable **outputs**, expressed via a verifiable predicate that every valid output must satisfy (`mit6006s2020`, Lec. 1; `cormen2022introduction`, Ch. 1). Because meaningful problems span arbitrarily large input domains, computer science formulates general specifications (e.g., *find the maximum of any finite non-empty sequence of length $n$*) rather than isolated instances.

An **algorithm** is a finite, unambiguous, deterministic procedure that transforms valid inputs into outputs. Donald Knuth identifies five defining properties (`knuth1997taocp1`, Ch. 1): **finiteness** (always terminates in finitely many steps), **definiteness** (every step is rigorously specified), **input** (zero or more typed inputs), **output** (one or more outputs bearing the specified relation to inputs), and **effectiveness** (every elementary step can in principle be executed exactly in finite time).

| Artifact | Nature | Scope of Guarantee |
| :--- | :--- | :--- |
| **Algorithm** | Abstract mathematical procedure (prose or pseudocode) | Verified over **all** infinitely many valid inputs via formal proof |
| **Implementation** | Concrete program in a programming language (e.g., Python, C) on target hardware | Subject to language semantics, fixed-width overflow, recursion-stack limits, and floating-point rounding |
| **Empirical Test Result** | Execution outcome on a **finite** sample of test inputs | Can **falsify** correctness (expose bugs) and corroborate code behavior, but can *never* prove correctness across an infinite domain |

---

## 2. Preconditions, Postconditions, Pseudocode, and Control Flow

Formal specification uses **Hoare triples** (`hoare1969axiomatic`):

$$\{P\}\; S\; \{Q\}$$

Here **precondition** $P$ asserts what holds immediately before procedure $S$ runs (e.g., $|A| \ge 1$), and **postcondition** $Q$ asserts what holds when $S$ terminates (e.g., returned $(m, k)$ satisfies $0 \le k < n$, $m = A[k]$, and $\forall j \in \{0, \dots, n-1\},\; m \ge A[j]$). **Pseudocode** communicates algorithmic logic independently of compiler or syntax details through four fundamental control structures: **sequential execution**, **conditional logic** (`if / else`), **iteration** (`for`, `while`), and **recursion** (self-referential reduction to strictly smaller subinstances terminating at base cases; `erickson2019algorithms`, Ch. 1).

---

## 3. Problem Decomposition and Divide-and-Conquer

**Problem decomposition** breaks a complex specification into independently verifiable subproblems whose boundaries are governed by preconditions and postconditions. **Divide-and-conquer** is a canonical recursive strategy (`black2020dads`, `divideAndConquer`; `cormen2022introduction`, Ch. 2 & Ch. 4) operating in three stages:

1. **Divide:** Partition an instance of size $n$ into strictly smaller subproblems of the same structure (e.g., halving exponent $n$ to $\lfloor n/2 \rfloor$ in binary exponentiation or splitting array $A[lo..hi)$ at `mid`).
2. **Conquer:** Solve subproblems recursively, handling base cases directly.
3. **Combine:** Merge subproblem answers into the complete solution.

---

## 4. Partial Correctness, Termination, Loop Invariants, and Induction

Program verification separates correctness into two distinct obligations (`floyd1967assigning`; `hoare1969axiomatic`): **partial correctness** (if precondition $P$ holds *and* the algorithm halts, then postcondition $Q$ holds) and **termination** (if $P$ holds, the algorithm halts in finitely many steps). Together they constitute **total correctness**.

Because algorithms have finite descriptions yet handle unbounded input sizes, finite case inspection cannot establish correctness (`mit6006s2020`, Lec. 1). For iterative procedures, partial correctness is proved using a **loop invariant** $I$ (`floyd1967assigning`; `cormen2022introduction`, Ch. 2):

1. **Initialization:** $I$ holds immediately before the first loop iteration.
2. **Maintenance:** If $I$ and the loop guard hold before an iteration, then $I$ holds immediately after the iteration completes.
3. **Termination:** When the loop guard becomes false, $I$ combined with the negated guard implies postcondition $Q$.

To prove **termination**, we define a **loop variant** $v \in \mathbb{N}_0$ mapping state into the well-founded set of non-negative integers such that every iteration strictly decreases $v$ ($0 \le v_{\text{next}} < v_{\text{prev}}$). Because $\mathbb{N}_0$ admits no infinite strictly decreasing chain, the loop must halt (`floyd1967assigning`; `lehman2015mathcs`). Recursive procedures correspond directly to **weak mathematical induction** ($n - 1 \to n$, e.g., `factorial`) and **strong induction** (all $k < n \to n$, e.g., Euclidean `gcd`, divide-and-conquer `fast_power`, and `dc_sum`) (`erickson2019algorithms`, Ch. 1).

**Worked Example — Euclidean GCD:**

```text
EUCLID-GCD(a, b):
  Precondition: integers a >= 0, b >= 0, not (a = 0 and b = 0)
  x <- a; y <- b
  while y != 0:
      (x, y) <- (y, x mod y)
  return x
```

Tracing `(252, 105)` produces `(252, 105) -> (105, 42) -> (42, 21) -> (21, 0)`, returning `gcd = 21` in 3 steps. Its loop invariant is $\gcd(x, y) = \gcd(a, b)$ with $x, y \ge 0$ not both zero; its termination variant is $v = y \in \mathbb{N}_0$, which strictly decreases since $0 \le x \bmod y < y$; and exit at $y = 0$ yields $\gcd(a, b) = \gcd(x, 0) = x$.

---

## 5. Common Misconceptions

1. **"Passing 100 unit tests proves my algorithm is correct."** False: testing checks finitely many instances; edge bugs (such as off-by-one bounds or `gcd(0, 0)`) can evade large suites.
2. **"A loop invariant alone proves total correctness."** False: an invariant proves only *partial* correctness; termination requires a separate well-founded decreasing variant.
3. **"Recursion and iteration solve fundamentally different problem classes."** False: both have equivalent computational power, though recursion relies on an implicit call stack subject to language depth limits.

---

## 6. Assumptions and Limitations

Abstract proofs assume exact mathematical integers ($\mathbb{Z}$) and deterministic sequential execution. Concrete Python implementations enforce bounded safety caps (`MAX_SEQUENCE_LEN = 100,000`, `MAX_RECURSION_DEPTH = 1,000`, `MAX_FACTORIAL_N = 100`, `MAX_EXP = 1,000,000`) to prevent unbounded resource usage. Randomized, concurrent, and non-terminating reactive systems require verification frameworks beyond deterministic Hoare total correctness.
