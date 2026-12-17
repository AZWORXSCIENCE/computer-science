# Formal Correctness and Lower-Bound Proofs — Searching and Sorting

**Concept ID:** `computer-science.algorithms.search-sort` | **Version:** `0.1.0`

---

## 1. Total Correctness and Complexity of Binary Search

**Precondition:** Sorted array $A[0..n-1]$ ($A[0] \le \dots \le A[n-1]$), target $x$.

**Loop Invariant $I$:** At the start of each iteration with `lo <= hi`, $0 \le \text{lo} \le \text{hi} + 1 \le n$, and if $x \in A$, then $\exists k \in [\text{lo}, \text{hi}]$ with $A[k] = x$.

1. *Initialization:* $\text{lo} = 0, \text{hi} = n - 1$ covers all indices of $A$.
2. *Maintenance:* Midpoint $m = \text{lo} + \lfloor (\text{hi} - \text{lo})/2 \rfloor$ satisfies $\text{lo} \le m \le \text{hi}$ without overflow. If $A[m] = x$, $m$ is returned immediately; if $A[m] < x$, monotonicity excludes $[\text{lo}, m]$ so setting $\text{lo}' = m + 1$ preserves $I$; symmetrically, if $A[m] > x$, setting $\text{hi}' = m - 1$ preserves $I$.
3. *Termination:* Width $W = \text{hi} - \text{lo} + 1 \in \mathbb{N}_0$ satisfies $W' \le \lfloor W / 2 \rfloor < W$, terminating in $\le \lfloor \log_2 n \rfloor + 1$ iterations. If exit occurs with $\text{lo} > \text{hi}$, the active interval is empty, proving $x \notin A$ and justifying `-1`. $\blacksquare$

---

## 2. Correctness of Insertion Sort (Ordering & Permutation Invariant)

**Loop Invariant $I(i)$:** Before iteration $i$ ($1 \le i \le n$), subarray $A[0..i-1]$ is a non-decreasing permutation of the original elements of $A[0..i-1]$. Initialization at $i = 1$ holds trivially. Shifting strictly larger entries (`A[j] > current`) right by one slot preserves all elements and places `current` directly after any equal or smaller key, maintaining sortedness, multiset preservation, and stability. Termination at $i = n$ guarantees $A[0..n-1]$ is a stably sorted permutation of the input. $\blacksquare$

---

## 3. Correctness and Stability of Merge Sort

During merging of sorted halves `left` and `right`, the merge invariant ensures `merged` contains the $i + j$ smallest items in non-decreasing order with every appended item $\le$ all unconsumed elements. Tie-breaking via `key(left[i]) <= key(right[j])` emits equal-key items from `left` before `right`, preserving stability inductively. Strong induction on $n$ (base cases $n \le 1$) establishes total correctness and stability, while $T(n) = T(\lfloor n/2 \rfloor) + T(\lceil n/2 \rceil) + \Theta(n)$ solves to $\Theta(n \log n)$ across all inputs. $\blacksquare$

---

## 4. Quicksort Expected $O(n \log n)$, Worst-Case $\Theta(n^2)$, and Stack Bound

With adversarial pivots (e.g., last-element pivot on sorted input), $T(n) = T(n-1) + (n - 1) = \binom{n}{2} = \Theta(n^2)$ (28 comparisons for $n = 8$). Under uniform random pivots, sorted elements $z_i < z_j$ are compared at most once—iff $z_i$ or $z_j$ is chosen first as pivot from $\{z_i, \dots, z_j\}$, with probability $\frac{2}{j - i + 1}$ (`cormen2022introduction`, Sec. 7.4). By linearity of expectation:

$$\mathbb{E}[C] = \sum_{i=1}^{n-1} \sum_{j=i+1}^{n} \frac{2}{j - i + 1} < 2n \sum_{k=1}^{n} \frac{1}{k} = 2n H_n = \Theta(n \log n)$$

Pushing the larger subarray onto the explicit stack before the smaller ensures every pending pushed interval has at most half the length of its parent, bounding worst-case stack height to $\lfloor \log_2 n \rfloor = O(\log n)$ (`hoare1962quicksort`). $\blacksquare$

---

## 5. Decision-Tree Lower Bound for Comparison-Based Sorting

**Theorem (Comparison Lower Bound).** Any deterministic comparison-based sort on $n$ distinct keys performs at least $\lceil \log_2(n!) \rceil = \Omega(n \log n)$ pairwise comparisons in the worst case (`cormen2022introduction`, Sec. 8.1).

*Proof:* Each internal node of the algorithm's binary decision tree executes one comparison $a_i \le a_j$ and branches to two children, while each leaf outputs a permutation. Distinguishing all $n!$ permutations requires at least $n!$ leaves; a binary tree of height $h$ has at most $2^h$ leaves, giving $2^h \ge n! \implies h \ge \lceil \log_2(n!) \rceil$. Since $n! \ge (n/2)^{n/2}$, $h \ge \frac{n}{2}\log_2(n/2) = \Omega(n \log n)$, refined by Stirling's approximation $\log_2(n!) = n\log_2 n - \frac{n}{\ln 2} + \frac{1}{2}\log_2(2\pi n) + O(1/n)$ (at $n = 64$: exact $\lceil \log_2(64!) \rceil = 296$, Stirling $= 295.9933$). $\blacksquare$
