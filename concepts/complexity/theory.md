# Time and Space Complexity

**Concept ID:** `computer-science.algorithms.complexity`  
**Version:** `0.1.0` | **Validation Level:** `L0` (Preliminary Draft) | **Prerequisites:** `computer-science.algorithms.algorithm-design`, `math.functions.linear-functions`

---

## 1. Input Size, Cost Models, and Mathematical Complexity vs. Measured Time

Measuring wall-clock execution time in seconds conflates intrinsic algorithmic scalability with CPU frequency, compiler optimizations, runtime interpreter overhead, cache state, and operating system scheduling (`mit6006s2020`, Lec. 1; `shaffer2013dsa`, Ch. 3). **Computational complexity** isolates machine-independent growth by counting elementary operations as a function of **input size** $n$ inside an explicit **computational cost model**.

For sequence problems, input size $n$ is the element count; for graph problems, the pair $(|V|, |E|)$; and for numeric algorithms (such as primality testing or computing $F(m)$), true input encoding size is bit length $b = \lfloor \log_2 m \rfloor + 1$, not numeric magnitude $m$. Under the **word-RAM model**, sequential primitive arithmetic, logic, and random-access memory operations on $w$-bit machine words ($w \ge \log_2 n$) cost 1 unit of time (`cormen2022introduction`, Ch. 2; `mit6006s2020`, Lec. 1). When integers grow beyond machine words (as with Python arbitrary-precision `int` for large Fibonacci outputs), unit-cost assumptions no longer hold and bit-level cost models apply. **Time complexity** counts total primitive operations, while **auxiliary space complexity** measures extra working memory (variables, tables, and call-stack frames) *excluding* the read-only input buffer.

---

## 2. Asymptotic Notation ($O$, $\Omega$, $\Theta$) and Growth Classes

Standardized for computer science by Donald Knuth (`knuth1976bigomicron`; `cormen2022introduction`, Ch. 3; `black2020dads`, `bigOnotation`), asymptotic notation compares growth rates as $n \to \infty$ while suppressing machine-dependent constants and lower-order terms. For asymptotically non-negative $f(n), g(n)$:

- **Big $O$ (Upper Bound):** $f(n) = O(g(n))$ iff $\exists c > 0, n_0 > 0$ such that $0 \le f(n) \le c\,g(n)$ for all $n \ge n_0$.
- **Big $\Omega$ (Lower Bound):** $f(n) = \Omega(g(n))$ iff $\exists c > 0, n_0 > 0$ such that $0 \le c\,g(n) \le f(n)$ for all $n \ge n_0$.
- **Big $\Theta$ (Tight Bound):** $f(n) = \Theta(g(n))$ iff $f(n) = O(g(n))$ and $f(n) = \Omega(g(n))$.

| Class | Notation | Representative Algorithmic Pattern | Verified Ops at $n = 16$ (`examples.py`) |
| :--- | :--- | :--- | :---: |
| Constant | $\Theta(1)$ | Direct array index lookup `arr[i]` | 1 |
| Logarithmic | $\Theta(\log n)$ | Repeated halving / binary search ($\lfloor \log_2 n \rfloor + 1$) | 5 |
| Linear | $\Theta(n)$ | Single linear pass | 16 |
| Linearithmic | $\Theta(n \log n)$ | Merge sort divide-and-conquer work ($n \log_2 n$ at $n=2^k$) | 64 |
| Quadratic (Polynomial) | $\Theta(n^2)$ | All unordered pairs $\binom{n}{2} = n(n-1)/2$ | 120 |
| Exponential | $2^{\Theta(n)}$ | Recursive subset enumeration ($2^n$) | 65,536 |

Polynomial growth $\Theta(n^k)$ for any fixed $k$ scales vastly more favorably than exponential growth $2^{\Theta(n)}$ (`mit6006s2020`, Lec. 1).

---

## 3. Best-Case, Worst-Case, and Distribution-Explicit Average-Case Analysis

Because operation counts can depend on input arrangement as well as size $n$, complexity separates **worst-case** ($\max_{|x|=n} T(x)$, unconditional guarantee), **best-case** ($\min_{|x|=n} T(x)$, useful for identifying adaptive behavior), and **average-case** ($\mathbb{E}_{X \sim \mathcal{D}_n}[T(X)]$), which is **mathematically undefined unless input probability distribution $\mathcal{D}_n$ is explicitly stated**.

**Worked Example — Linear Search (`linear_scan_search`):** Across $n$ distinct elements, best-case cost is 1 comparison ($\Theta(1)$, target at index 0) and worst-case cost is $n$ comparisons ($\Theta(n)$, target at index $n-1$ or absent). *Assuming the target is present and uniformly distributed over indices $0, \dots, n-1$ with probability $1/n$ each*:

$$\mathbb{E}[C] = \sum_{k=1}^{n} \frac{1}{n} \cdot k = \frac{n + 1}{2} = \Theta(n)$$

For $n = 100$, the exact uniform-present average is 50.5 comparisons. If instead the target is absent with probability $1 - p$ and uniformly present with probability $p$, then $\mathbb{E}[C] = p \frac{n+1}{2} + (1 - p) n$.

---

## 4. Introductory Recurrence Relations

Recursive procedures yield **recurrence relations** analyzed via substitution, recursion trees, or the **Master Theorem** (`cormen2022introduction`, Ch. 4). For $T(n) = a\,T(n/b) + f(n)$ with $a \ge 1, b > 1$ and watershed exponent $c_{\text{crit}} = \log_b a$:

1. **Leaf-dominated:** If $f(n) = O(n^{c_{\text{crit}} - \epsilon})$ for some $\epsilon > 0$, then $T(n) = \Theta(n^{\log_b a})$.
2. **Balanced levels:** If $f(n) = \Theta(n^{c_{\text{crit}}} \log^k n)$ ($k \ge 0$), then $T(n) = \Theta(n^{\log_b a} \log^{k+1} n)$.
3. **Root-dominated:** If $f(n) = \Omega(n^{c_{\text{crit}} + \epsilon})$ and regularity $a\,f(n/b) \le \delta f(n)$ holds ($\delta < 1$), then $T(n) = \Theta(f(n))$.

Canonical instances include binary search ($T(n) = T(n/2) + \Theta(1) \implies \Theta(\log n)$, Case 2), merge sort ($T(n) = 2T(n/2) + \Theta(n) \implies \Theta(n \log n)$, Case 2), and subset enumeration ($T(n) = 2T(n-1) + \Theta(1) \implies \Theta(2^n)$, solved by direct unrolling).

---

## 5. Time–Space Trade-Offs

Algorithms frequently invest auxiliary memory to reduce operation counts, though structural reformulation can sometimes improve both simultaneously. Computing Fibonacci $F(20) = 6,765$ (`fibonacci_tradeoff_compare`) requires **21,891 calls** ($O(\phi^n)$ time, $\Theta(n)$ stack depth) via naive recursion, **39 calls** ($\Theta(n)$ time) with 21 table entries ($\Theta(n)$ space) via memoization, and only **19 additions** ($\Theta(n)$ time) with **2 scalar variables** ($\Theta(1)$ space) via iterative state compression. Similarly, duplicate detection on 50 distinct items executes 1,225 pairwise comparisons ($\Theta(n^2)$ worst-case time, $\Theta(1)$ auxiliary space) versus 50 hash-set probes (expected $\Theta(n)$ time under uniform hashing, $\Theta(n)$ auxiliary space).

---

## 6. Common Misconceptions, Assumptions, and Limitations

1. **"Big $O$ means worst-case time and Big $\Omega$ means best-case time."** False (`knuth1976bigomicron`): $O, \Omega, \Theta$ describe upper, lower, and tight bounds on *any* cost function—worst-case, best-case, or expected.
2. **"An $O(n \log n)$ algorithm always beats an $O(n^2)$ algorithm."** False: suppressed constant factors $c$ and threshold $n_0$ allow simple quadratic routines (such as insertion sort) to outperform linearithmic routines on small arrays.
3. **Asymptotic & Hardware Limitations:** Word-RAM analysis omits CPU cache hierarchies, branch misprediction, memory bandwidth, garbage collection, and I/O latency, and assumes fixed-word operands; it guides scalable algorithm selection but must be paired with principled empirical profiling on target hardware (`shaffer2013dsa`, Ch. 3).
