# Formal Correctness Proofs — Algorithm Design and Correctness

**Concept ID:** `computer-science.algorithms.algorithm-design` | **Version:** `0.1.0`

> **Epistemic Distinction:** The derivations below prove total correctness over exact mathematical integers and finite sequences. Sandbox tests in `evidence.md` empirically check the Python implementation against these proofs on finite test suites.

---

## 1. Total Correctness of `find_maximum_with_invariant`

**Specification:** Precondition $P$: sequence $A[0..n-1]$ of finite real numbers with $n \ge 1$. Postcondition $Q$: returns $(m, k)$ with $0 \le k < n$, $m = A[k]$, and $\forall j \in [0, n-1],\; m \ge A[j]$.

**Loop Invariant $I(i)$:** Immediately before iteration $i$ ($1 \le i \le n$), $0 \le k < i$, $m = A[k]$, and $\forall j \in [0, i-1],\; m \ge A[j]$.

1. *Initialization ($i = 1$):* Setting $m = A[0]$ and $k = 0$ satisfies $0 \le 0 < 1$, $m = A[0]$, and $\forall j \in [0, 0],\; m \ge A[j]$.
2. *Maintenance:* Assume $I(i)$ holds for $1 \le i < n$. If $A[i] > m$, updating $m' = A[i], k' = i$ ensures $m' > m \ge A[j]$ for all $j < i$ and $m' = A[i]$; otherwise $m \ge A[i]$ extends the inequality unchanged. In both cases $I(i+1)$ holds.
3. *Termination:* Variant $v = n - i \in \mathbb{N}_0$ strictly decreases by 1 per step, halting after $n - 1$ iterations with $i = n$. Applying $I(n)$ directly yields postcondition $Q$. $\blacksquare$

---

## 2. Total Correctness of the Euclidean GCD Algorithm

**Lemma (Euclidean Remainder Identity).** For integers $x \ge 0$ and $y > 0$, $\gcd(x, y) = \gcd(y, x \bmod y)$.

*Proof:* Write $x = qy + r$ with $r = x \bmod y$. Any common divisor $d$ of $x$ and $y$ divides $r = x - qy$, so $d$ divides both $y$ and $r$. Conversely, any common divisor $d'$ of $y$ and $r$ divides $x = qy + r$, so $d'$ divides both $x$ and $y$. Identical divisor sets imply identical greatest common divisors. $\blacksquare$

**Theorem (Total Correctness of `EUCLID-GCD`).** Given integers $a, b \ge 0$ not both zero, `euclidean_gcd_iterative(a, b)` halts and returns $\gcd(a, b)$.

*Proof:* Define loop invariant $I$: $\gcd(x, y) = \gcd(a, b)$, $x \ge 0$, $y \ge 0$, and $(x, y) \ne (0, 0)$.

1. *Initialization:* $(x, y) = (a, b)$ satisfies $I$ immediately by precondition.
2. *Maintenance:* When $y > 0$, assigning $(x', y') = (y, x \bmod y)$ preserves $x' = y > 0$, $y' \ge 0$, and $\gcd(x', y') = \gcd(y, x \bmod y) = \gcd(x, y) = \gcd(a, b)$ by the Lemma.
3. *Termination:* Define variant $v = y \in \mathbb{N}_0$. Whenever $y > 0$, $y' = x \bmod y$ satisfies $0 \le y' < y$, so $v$ strictly decreases in $\mathbb{N}_0$ until $y = 0$.
4. *Postcondition:* At exit $y = 0$, $x > 0$ and $\gcd(a, b) = \gcd(x, 0) = x$. $\blacksquare$

On consecutive Fibonacci pairs $(F_{k+1}, F_k)$, remainders descend step-by-step through $F_{k-1}, \dots, F_0 = 0$; e.g., $(89, 55) = (F_{11}, F_{10})$ executes exactly 9 iterations, illustrating $O(\log b)$ worst-case step count.

---

## 3. Correctness of Binary Exponentiation

### 3.1 Iterative Proof via Loop Invariant

Let $a \in \mathbb{Z}$ and $n \in \mathbb{N}_0$. Define loop invariant $I$: $r \cdot c^e = a^n$ and $e \ge 0$.

1. *Initialization:* $r = 1, c = a, e = n \implies 1 \cdot a^n = a^n$.
2. *Maintenance:* Suppose $r \cdot c^e = a^n$ with $e > 0$. If $e = 2k$ is even, $r' = r, c' = c^2, e' = k$ gives $r'(c')^{e'} = r(c^2)^k = a^n$; if $e = 2k + 1$ is odd, $r' = r \cdot c, c' = c^2, e' = k$ gives $r'(c')^{e'} = (rc)(c^2)^k = a^n$.
3. *Termination:* Since $e' = \lfloor e / 2 \rfloor < e$ for $e > 0$, $e$ strictly decreases to 0 in $\lfloor \log_2 n \rfloor + 1$ iterations (for $n \ge 1$). At $e = 0$, $r \cdot c^0 = r = a^n$. $\blacksquare$

### 3.2 Recursive Divide-and-Conquer Proof via Strong Induction

Claim $P(n)$: `fast_power_divide_and_conquer(a, n)` halts and returns $a^n$ for all $n \ge 0$ (adopting $0^0 = 1$ as the algebraic empty product).

1. *Base case ($n = 0$):* Returns $1 = a^0$ directly.
2. *Inductive step ($n \ge 1$):* Assume $P(k)$ holds for all $0 \le k < n$. Let $m = \lfloor n / 2 \rfloor$. Because $0 \le m < n$, strong induction guarantees the recursive call halts and returns $h = a^m$. Returning $h^2$ for even $n = 2m$ and $h^2 a$ for odd $n = 2m + 1$ yields $a^n$ in both cases. $\blacksquare$

---

## 4. Strong Induction Proof of `divide_and_conquer_sum`

Let $S(lo, hi) = \sum_{j=lo}^{hi-1} A[j]$ with $0 \le lo \le hi \le n$ and length $L = hi - lo$. Base cases $L = 0$ (returns 0, empty sum) and $L = 1$ (returns $A[lo]$) hold trivially. For $L \ge 2$, setting $mid = lo + \lfloor L/2 \rfloor$ produces strictly smaller subintervals $1 \le mid - lo < L$ and $1 \le hi - mid < L$. By strong induction, both recursive calls terminate and return $\sum_{j=lo}^{mid-1} A[j]$ and $\sum_{j=mid}^{hi-1} A[j]$, whose sum equals $S(lo, hi)$, with recursion depth $\lceil \log_2 L \rceil$. $\blacksquare$
