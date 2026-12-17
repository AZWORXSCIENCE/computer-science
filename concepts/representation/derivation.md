# Mathematical Derivations and Formal Arguments — Data Representation and Computation

**Concept ID:** `computer-science.fundamentals.representation` | **Version:** `0.1.0`

> **Epistemic Distinction:** Proofs below establish exact mathematical properties within specified finite-width or abstract models. Empirical Python 3.11.8 executions reported in `evidence.md` confirm code alignment with these theorems on finite test sets but do not substitute for formal proof.

---

## 1. Existence and Uniqueness of Positional Base-$b$ Representation

**Theorem 1.** Let $b \ge 2$ be an integer. Every integer $N \ge 1$ has a unique representation $N = \sum_{i=0}^{k-1} d_i b^i$ with $k \ge 1$, $d_i \in \{0, \dots, b-1\}$, and $d_{k-1} \ne 0$.

**Proof (Strong Induction on $N$):**
1. *Base cases ($1 \le N < b$):* Setting $k = 1$ and $d_0 = N$ gives existence. If another representation had $k \ge 2$ with $d_{k-1} \ge 1$, then $\sum_{i=0}^{k-1} d_i b^i \ge b^{k-1} \ge b > N$, contradiction; thus $k = 1$ and $d_0 = N$ uniquely.
2. *Inductive step:* Assume uniqueness holds for all integers $1 \le m < N$ where $N \ge b$. By the Division Algorithm, there exist unique integers $q, r$ such that $N = q b + r$ with $0 \le r < b$ and $1 \le q < N$. By the inductive hypothesis, $q$ has a unique base-$b$ expansion $q = \sum_{j=0}^{m-1} c_j b^j$ ($c_{m-1} \ne 0$). Substituting yields:
   $$N = r + \sum_{j=0}^{m-1} c_j b^{j+1} = d_0 + \sum_{i=1}^{m} d_i b^i \quad (d_0 = r,\; d_i = c_{i-1})$$
   For uniqueness, any valid expansion $N = \sum_{i=0}^{k-1} d'_i b^i$ satisfies $N = b\left(\sum_{i=1}^{k-1} d'_i b^{i-1}\right) + d'_0$ with $0 \le d'_0 < b$. Uniqueness of the Division Algorithm forces $d'_0 = r$ and forces the quotient to equal $q$, whose expansion is unique by hypothesis. $\blacksquare$

*Algorithmic corollary:* Repeated `divmod(q, base)` in `integer_to_base` extracts $d_0, d_1, \dots, d_{k-1}$ exactly, and Horner's evaluation `total = total * base + d` in `base_to_integer` reconstructs $N$ in $\Theta(k)$ steps.

---

## 2. Bijection and Modular Equivalence of $w$-Bit Two's Complement

**Theorem 2.** For integer $w \ge 2$, $B2T_w: \{0,1\}^w \to [-2^{w-1}, 2^{w-1}-1]$ defined by $B2T_w(\vec{x}) = -x_{w-1}2^{w-1} + \sum_{i=0}^{w-2} x_i 2^i$ is a bijection satisfying:

$$B2T_w(\vec{x}) \equiv B2U_w(\vec{x}) \pmod{2^w}$$

**Proof:**
1. *Congruence:* Subtracting $B2T_w(\vec{x})$ from $B2U_w(\vec{x}) = x_{w-1}2^{w-1} + \sum_{i=0}^{w-2} x_i 2^i$ yields $B2U_w(\vec{x}) - B2T_w(\vec{x}) = x_{w-1} 2^w \equiv 0 \pmod{2^w}$.
2. *Range and Bijection:* If $x_{w-1} = 0$, the remaining $w-1$ bits span $[0, 2^{w-1}-1]$ bijectively by Theorem 1. If $x_{w-1} = 1$, adding $-2^{w-1}$ shifts $[0, 2^{w-1}-1]$ bijectively onto $[-2^{w-1}, -1]$. Because these intervals are disjoint, their union is $[-2^{w-1}, 2^{w-1}-1]$ of cardinality $2^w = |\{0,1\}^w|$. $\blacksquare$

**Corollary (Bitwise Negation Identity):** Let $\overline{x}_i = 1 - x_i$. Since $x_i + \overline{x}_i = 1$ for every $i$:

$$B2U_w(\vec{x}) + B2U_w(\overline{\vec{x}}) = \sum_{i=0}^{w-1} 2^i = 2^w - 1 \implies B2U_w(\overline{\vec{x}}) + 1 \equiv -B2U_w(\vec{x}) \pmod{2^w}$$

Inverting all bits and adding 1 therefore computes $-x \pmod{2^w}$. For $x = -2^{w-1}$ (`100...0`), $-(-2^{w-1}) = 2^{w-1} \equiv -2^{w-1} \pmod{2^w}$, establishing that $T_{\min}$ is its own modular additive inverse (`bryant2016csapp`, Ch. 2).

---

## 3. Signed Two's-Complement Overflow Criterion

**Theorem 3.** Let $a, b \in [-2^{w-1}, 2^{w-1}-1]$ and let $s = B2T_w\big((B2U_w(a) + B2U_w(b)) \bmod 2^w\big)$. Then $s \ne a + b$ if and only if $a$ and $b$ have the same sign bit and $s$ has the opposite sign bit.

**Proof:**
1. *Opposite signs ($a \ge 0, b < 0$ or $a < 0, b \ge 0$):* Then $-2^{w-1} \le a + b \le 2^{w-1}-1$, so no overflow can occur.
2. *Both non-negative ($a \ge 0, b \ge 0$):* $0 \le a + b \le 2^w - 2$. Overflow occurs iff $a + b \ge 2^{w-1}$, in which case $s = a + b - 2^w \in [-2^{w-1}, -2]$, strictly negative (sign bit `1` $\ne$ `0`).
3. *Both negative ($a < 0, b < 0$):* $-2^w \le a + b \le -2$. Overflow occurs iff $a + b < -2^{w-1}$, in which case $s = a + b + 2^w \in [0, 2^{w-1}-1]$, non-negative (sign bit `0` $\ne$ `1`). $\blacksquare$

---

## 4. Exact IEEE 754 Binary64 Derivation for 0.1

We seek the normalized `binary64` representation $V = J / 2^N$ closest to $1/10$ with $p = 53$ precision bits ($2^{52} \le J < 2^{53}$; `python3docs_float`; `ieee754_2019`):

1. Solving $2^{52} \le 2^N / 10 < 2^{53}$ requires $10 \cdot 2^{52} \le 2^N < 10 \cdot 2^{53}$. Because $2^3 < 10 < 2^4$, $2^{55} < 10 \cdot 2^{52} < 2^{56}$, forcing $N = 56$.
2. Exact Euclidean division of $2^{56} = 72057594037927936$ by 10 yields quotient $q = 7205759403792793$ and remainder $r = 6$.
3. Since $r/10 = 0.6 > 0.5$, rounding to nearest selects $J = q + 1 = 7205759403792794$.
4. Dividing numerator and denominator by 2 gives the exact stored dyadic rational:
   $$\mathrm{fl}(0.1) = \frac{7205759403792794}{2^{56}} = \frac{3602879701896397}{2^{55}}$$
   with absolute rounding error $|\mathrm{fl}(0.1) - 0.1| = \frac{4}{10 \cdot 2^{56}} \approx 5.5511 \times 10^{-18} < \frac{1}{2}\mathrm{ulp}(0.1)$ and unbiased exponent -4 (biased exponent $E = 1023 - 4 = 1019$).

---

## 5. Correctness of the Divisibility-by-3 DFA

Let $M = (\{0, 1, 2\}, \{0, 1\}, \delta, 0, \{0\})$ with $\delta(q, b) = (2q + b) \bmod 3$.

**Claim:** After reading any non-empty binary string $w$ representing integer $\mathrm{val}(w)$, the DFA resides in state $q = \mathrm{val}(w) \bmod 3$.

**Proof (Induction on $|w|$):**
1. *Base case ($|w| = 1$):* Reading single bit $b \in \{0, 1\}$ moves from $q_0 = 0$ to $\delta(0, b) = (2\cdot 0 + b) \bmod 3 = b = \mathrm{val}(b) \bmod 3$.
2. *Inductive step:* Suppose after prefix $w$ the state is $q = \mathrm{val}(w) \bmod 3$. Appending bit $b$ yields $\mathrm{val}(wb) = 2\,\mathrm{val}(w) + b$. The next state is $\delta(q, b) = (2(\mathrm{val}(w) \bmod 3) + b) \bmod 3 = (2\,\mathrm{val}(w) + b) \bmod 3 = \mathrm{val}(wb) \bmod 3$.
Hence $M$ accepts $w$ iff the final state is 0, i.e., iff $3 \mid \mathrm{val}(w)$. $\blacksquare$
