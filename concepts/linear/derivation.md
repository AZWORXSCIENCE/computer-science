# Formal Complexity and Invariant Proofs — Linear Data Structures

**Concept ID:** `computer-science.data-structures.linear` | **Version:** `0.1.0`

---

## 1. Amortized Analysis of Dynamic Array Doubling

Consider a `DynamicArray` starting empty ($n_0 = 0$) with initial capacity $c_0 = 1$. On the $i$-th `append` ($i = 1, \dots, n$), if $n_{i-1} = c_{i-1}$, capacity doubles to $2c_{i-1}$ and all $n_{i-1}$ elements are copied before writing the new item:

$$c_i = \begin{cases} i & \text{if } i - 1 = 2^k \text{ for some integer } k \ge 0 \\ 1 & \text{otherwise} \end{cases}$$

### 1.1 Aggregate Method Proof

Summing over any sequence of $n \ge 1$ appends (`tarjan1985amortized`; `cormen2022introduction`, Ch. 16):

$$\sum_{i=1}^{n} c_i = n + \sum_{k=0}^{\lceil \log_2 n \rceil - 1} 2^k = n + \left(2^{\lceil \log_2 n \rceil} - 1\right) < n + 2n - 1 < 3n \implies \frac{1}{n}\sum_{i=1}^{n} c_i < 3 = O(1)$$

Exact verification: $n = 17 \implies 17 + (2^5 - 1) = 48$ writes (`2.8235`/op); $n = 1000 \implies 1000 + (2^{10} - 1) = 2023$ writes (`2.023`/op).

### 1.2 Potential Method Proof

Define potential $\Phi(D) = \max(0, 2n - c)$ with size $n$ and capacity $c$. Initially $\Phi(D_0) = 0$ and $\Phi(D_i) \ge 0$ for all $i$. When no resize occurs ($c_i = 1$, $n$ increments by 1, $c$ constant), $\hat{c}_i = 1 + (2n_i - c) - (2(n_i - 1) - c) = 3$ (for $n_i > c/2$, and $\le 3$ at $i=1$). When a resize triggers at $n_{i-1} = c_{i-1} = m$ ($c_i = m + 1$, $n_i = m + 1$, $c_i^{\text{cap}} = 2m$), $\hat{c}_i = (m + 1) + (2(m + 1) - 2m) - (2m - m) = 3$. Since $\Phi(D_n) \ge \Phi(D_0)$, total actual writes satisfy $\sum c_i \le \sum \hat{c}_i \le 3n$. $\blacksquare$

### 1.3 Why Linear Capacity Growth Degrades to $\Theta(n)$

Growing capacity by a constant $+k$ resizes every $k$ appends, causing $\sum_{j=1}^{\lfloor n/k \rfloor} jk = \Theta(n^2/k)$ total writes and $\Theta(n)$ amortized cost per append; geometric growth ($\alpha > 1$) is required for $O(1)$ amortized append.

---

## 2. Correctness of Circular Array Queue Wraparound

Invariant $I$: $0 \le \text{size} \le C$, $0 \le \text{head} < C$, and logical queue element $q_j$ ($0 \le j < \text{size}$) resides at physical slot $(\text{head} + j) \bmod C$. `enqueue(v)` writes to $(\text{head} + \text{size}) \bmod C$ without collision whenever $\text{size} < C$; `dequeue()` returns slot $\text{head}$ and sets $\text{head}' = (\text{head} + 1) \bmod C$, mapping $(\text{head}' + j) \bmod C$ cleanly to former $q_{j+1}$; and `_grow()` linearizes $q_0, \dots, q_{\text{size}-1}$ into indices $0, \dots, \text{size}-1$ with `head = 0`, preserving FIFO order across capacity doubling. $\blacksquare$
