# Mathematical Derivations — Time and Space Complexity

**Concept ID:** `computer-science.algorithms.complexity` | **Version:** `0.1.0`

---

## 1. Witness Proofs for Asymptotic Bounds

**Proposition 1.** $T(n) = \binom{n}{2} = \frac{1}{2}n^2 - \frac{1}{2}n$ satisfies $T(n) = \Theta(n^2)$.

*Proof:* For all $n \ge 1$, $0 \le \frac{1}{2}n^2 - \frac{1}{2}n \le \frac{1}{2}n^2$, so $c_2 = 1/2, n_0 = 1$ proves $T(n) = O(n^2)$. For all $n \ge 2$, $\frac{1}{2}n \le \frac{1}{4}n^2$, so $T(n) \ge \frac{1}{4}n^2$, giving $c_1 = 1/4, n_0 = 2$ for $T(n) = \Omega(n^2)$. Combining both for $n \ge 2$ proves $T(n) = \Theta(n^2)$. $\blacksquare$

---

## 2. Exact Closed-Form Solutions of Introductory Recurrences

### 2.1 Logarithmic Halving Recurrence

Let $H(n)$ be the iterations of `while size > 0: size //= 2` for integer $n \ge 1$. Expressing $n$ in binary with bit-length $k = \lfloor \log_2 n \rfloor + 1$ ($2^{k-1} \le n < 2^k$), each floor division by 2 removes one bit, yielding $H(n) = \lfloor \log_2 n \rfloor + 1 = \Theta(\log n)$.

### 2.2 Linearithmic Merge-Work Recurrence

Consider $T(n) = 2T(n/2) + n$ for $n = 2^k$ ($k \ge 0$) with $T(1) = 0$. By induction on $k$: base case $T(1) = 0 = 1 \cdot \log_2 1$ holds; assuming $T(2^{k-1}) = (k-1)2^{k-1}$, we obtain $T(2^k) = 2(k-1)2^{k-1} + 2^k = k 2^k = n \log_2 n$. Across all $\log_2 n$ recursion levels, level $j$ contributes $2^j \cdot (n / 2^j) = n$, confirming $T(n) = n \log_2 n = \Theta(n \log n)$. $\blacksquare$

### 2.3 Exponential Recurrence for Naive Fibonacci Calls

Let $C(n)$ denote exact recursive calls in `_fib_naive(n)`: $C(0) = 1$, $C(1) = 1$, and $C(n) = C(n-1) + C(n-2) + 1$ for $n \ge 2$. Adding 1 to both sides gives $C(n) + 1 = (C(n-1) + 1) + (C(n-2) + 1)$ with $C(0)+1 = 2F_1$ and $C(1)+1 = 2F_2$, so by induction $C(n) = 2 F_{n+1} - 1 = \Theta(\phi^n)$ where $\phi = (1 + \sqrt{5})/2 \approx 1.61803$. Checking exact values: $n = 15 \implies 2 F_{16} - 1 = 2(987) - 1 = 1,973$; $n = 20 \implies 2 F_{21} - 1 = 2(10,946) - 1 = 21,891$.

### 2.4 Memoized Fibonacci Call Count

In `_fib_memo(n)` initialized with `{0: 0, 1: 1}`, each $k \in \{2, \dots, n\}$ is evaluated once (spawning 2 child calls), producing a recursion tree with $n - 1$ internal nodes and $1 + 2(n - 1) = 2n - 1 = \Theta(n)$ total calls: $n = 15 \implies 29$ calls; $n = 20 \implies 39$ calls.
