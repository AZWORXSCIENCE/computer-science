# Data Representation and Computation

**Concept ID:** `computer-science.fundamentals.representation`  
**Version:** `0.1.0` | **Validation Level:** `L0` (Preliminary Draft) | **Prerequisite:** `math.algebra.linear-equations`

---

## 1. Information, Data, Bits, and Bytes

Digital computers manipulate physical states—voltage levels, electrical charges, or magnetic orientations—abstracted into discrete binary symbols. **Data** consists of raw, uninterpreted symbol sequences (such as bit strings), whereas **information** arises only when a well-defined encoding rule and context assign meaning to those symbols (`bryant2016csapp`, Ch. 1–2). The identical 8-bit pattern `01000001` can represent the unsigned integer 65, the signed two's-complement integer +65, the ASCII character `'A'`, or part of a machine instruction or floating-point significand depending exclusively on contextual interpretation.

In information theory, Claude Shannon formalized the **bit** (*binary digit*, terminology suggested by John W. Tukey) as the fundamental unit of information (`shannon1948mathematical`): a physical component with two stable states stores 1 bit, and $N$ independent binary components have $2^N$ possible states, providing $\log_2(2^N) = N$ bits of information capacity. Modern computer architectures group 8 bits into one **byte** (octet), yielding $2^8 = 256$ distinct bit patterns (`00000000` through `11111111`), which serves as the smallest directly addressable memory unit in byte-addressable machines (`bryant2016csapp`, Sec. 2.1).

---

## 2. Positional Number Systems (Binary, Decimal, Hexadecimal)

A **positional number system** with integer radix (base) $b \ge 2$ represents any non-negative integer $N \in \mathbb{N}_0$ as a finite sequence of digits $d_{k-1} d_{k-2} \dots d_1 d_0$ with $d_i \in \{0, 1, \dots, b-1\}$:

$$N = \sum_{i=0}^{k-1} d_i b^i$$

Decimal ($b = 10$) uses digits `0–9` for human notation; binary ($b = 2$) uses digits `0–1` matching two-state electronic hardware; and hexadecimal ($b = 16$) uses `0–9` and `A–F` (values 10–15). Because $16 = 2^4$, each hexadecimal digit maps bijectively to a 4-bit nibble (`0x0 = 0000` through `0xF = 1111`), giving compact byte notation (2 hex digits per byte) without obscuring bit structure (`bryant2016csapp`, Sec. 2.1.1).

**Worked Example:** Convert decimal 42 to binary and hexadecimal. Repeated division by 2 produces remainders 0, 1, 0, 1, 0, 1 (least significant bit first), so $42_{10} = 101010_2$. Grouping into 4-bit nibbles from the right gives `0010 1010`, which equals `0x2A` ($2 \times 16 + 10 = 42$).

---

## 3. Fixed-Width Integers, Two's Complement, and Integer Overflow

Abstract mathematical integers ($\mathbb{Z}$) are unbounded: for every $n \in \mathbb{Z}$, $n + 1 > n$ always holds. Hardware registers, by contrast, hold a fixed width $w$ bits and distinguish at most $2^w$ values.

| Encoding ($w$ bits) | Value Function | Representable Range | 8-Bit Example ($w = 8$) |
| :--- | :--- | :--- | :--- |
| Unsigned (`B2U_w`) | $\sum_{i=0}^{w-1} x_i 2^i$ | $[0,\; 2^w - 1]$ | `0` to `255` |
| Two's Complement (`B2T_w`) | $-x_{w-1} 2^{w-1} + \sum_{i=0}^{w-2} x_i 2^i$ | $[-2^{w-1},\; 2^{w-1} - 1]$ | `-128` to `127` |

Two's complement is the universal hardware representation for signed integers (`bryant2016csapp`, Ch. 2) because it provides a unique zero (`00...0`, avoiding `+0`/`-0` ambiguity), shares identical bit-level modular addition circuitry with unsigned integers, and requires no separate subtraction hardware. Its defining structural asymmetry is $|T_{\min}| = 2^{w-1} = T_{\max} + 1$: negating $T_{\min}$ (e.g., `-(-128)` in 8-bit arithmetic) wraps back to `10000000` (-128) because +128 is unrepresentable.

Fixed-width binary addition computes exact sums modulo $2^w$, discarding carries beyond bit $w - 1$. **Overflow** occurs whenever the exact mathematical sum falls outside the representable interval (`bryant2016csapp`, Ch. 2): unsigned addition overflows iff $x + y \ge 2^w$ (carry-out equals 1), while signed two's-complement addition overflows iff both operands share the same sign bit and the wrapped sum exhibits the opposite sign bit.

**Worked Example (8-Bit Signed Overflow):** Adding 100 (`01100100`) and 50 (`00110010`) gives exact mathematical sum 150, exceeding $T_{\max} = 127$. The 8-bit hardware result is `10010110`, which decodes as $-128 + 16 + 4 + 2 = -106$ (positive overflow). By contrast, Python's built-in `int` uses arbitrary-precision software integers and does *not* exhibit fixed-width wraparound—an implementation-specific distinction from hardware registers or fixed-width types in C and Rust.

---

## 4. Boolean Logic and Basic Logic Gates

George Boole's algebraic logic was bridged to physical switching networks by Claude Shannon (`shannon1938symbolic`). Operating over truth domain $\{0, 1\}$, basic gates implement NOT ($\neg a$), AND ($a \land b$), OR ($a \lor b$), XOR ($a \oplus b$), and the functionally complete gates NAND and NOR (each of which alone can synthesize any Boolean function).

Combining basic gates yields arithmetic circuits. A **1-bit full adder** accepts bits $a, b$ and carry-in $c_{\text{in}}$ and produces:

$$s = (a \oplus b) \oplus c_{\text{in}}, \qquad c_{\text{out}} = (a \land b) \lor ((a \oplus b) \land c_{\text{in}})$$

Chaining $w$ full adders builds a $w$-bit ripple-carry adder performing unsigned and two's-complement addition directly in silicon.

---

## 5. Character Encoding: ASCII, Unicode, and UTF-8

Representing text maps **abstract characters** (units of textual information distinct from rendered **glyphs**; `unicode2026v18`, Ch. 3 D7) to numeric **code points** and then to byte sequences (**code units**). **US-ASCII** (RFC 20) assigns 7-bit values `0x00–0x7F` (128 code points) to Latin letters, digits, punctuation, and control codes (`cerf1969rfc20`). **The Unicode Standard** (Versions 17.0.0 and 18.0.0) spans `U+0000..U+10FFFF` (1,114,112 code points), with **Unicode scalar values** excluding the 2,048 UTF-16 surrogate code points `U+D800..U+DFFF` (`unicode_v17`, Sec. 3.9; `unicode2026v18`, Ch. 3).

**UTF-8** (RFC 3629; Unicode Ch. 3 D92, Tables 3-6 and 3-7) serializes every Unicode scalar value into 1 to 4 bytes (`yergeau2003rfc3629`; `unicode_v17`):

| Scalar Value Range | Byte 1 | Byte 2 | Byte 3 | Byte 4 | Example |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `U+0000..U+007F` | `0xxxxxxx` (`00..7F`) | — | — | — | `'A'` (`U+0041`) $\to$ `41` |
| `U+0080..U+07FF` | `110yyyyy` (`C2..DF`) | `10xxxxxx` (`80..BF`) | — | — | `'é'` (`U+00E9`) $\to$ `C3 A9` |
| `U+0800..U+FFFF` (excl. surrogates) | `1110zzzz` (`E0..EF`) | `10yyyyyy` (`A0..BF` for `E0`; `80..9F` for `ED`) | `10xxxxxx` (`80..BF`) | — | `'€'` (`U+20AC`) $\to$ `E2 82 AC` |
| `U+10000..U+10FFFF` | `11110uuu` (`F0..F4`) | `10uuzzzz` (`90..BF` for `F0`; `80..8F` for `F4`) | `10yyyyyy` (`80..BF`) | `10xxxxxx` (`80..BF`) | `'😀'` (`U+1F600`) $\to$ `F0 9F 98 80` |

UTF-8 preserves full US-ASCII backward compatibility, avoids endianness ambiguity because its code unit is 1 byte, self-synchronizes cleanly because continuation bytes (`10xxxxxx`) never collide with leading bytes, and strictly rejects non-shortest ("overlong") encodings (e.g., `C0 AF`), surrogate byte sequences (`ED A0 80`), and disallowed bytes `C0–C1` and `F5–FF` (`unicode_v17`, Table 3-7; `unicode2026v18`, Ch. 3 C8–C10).

---

## 6. Floating-Point Representation and Numerical Precision

Because real numbers $\mathbb{R}$ are uncountably infinite, no finite binary encoding represents every real value. **IEEE Std 754-2019** standardizes binary interchange formats (`ieee754_2019`, Clauses 3–4, Table 3.5; `bryant2016csapp`, Ch. 2):

| Format | Total Bits | Sign | Exponent ($e$) | Fraction ($p-1$) | Precision ($p$) | Bias | Machine Epsilon ($\varepsilon = 2^{-(p-1)}$) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `binary32` (single) | 32 | 1 | 8 | 23 | 24 bits | 127 | $2^{-23} \approx 1.19 \times 10^{-7}$ |
| `binary64` (double) | 64 | 1 | 11 | 52 | 53 bits | 1023 | $2^{-52} \approx 2.22 \times 10^{-16}$ |

Bit patterns classify into four regimes by biased exponent $E$ and fraction $f$: **normalized** ($0 < E < 2^e - 1$, $V = (-1)^s (1 + f) 2^{E - \text{bias}}$), **signed zero and subnormal** ($E = 0$, giving $\pm 0.0$ when $f = 0$ and gradual underflow $(-1)^s f \cdot 2^{1 - \text{bias}}$ when $f \ne 0$), **signed infinity** ($E = 2^e - 1, f = 0$), and **NaN** ($E = 2^e - 1, f \ne 0$).

Decimal fractions whose reduced denominator has prime factors other than 2 repeat infinitely in base 2 (`python3docs_float`; `goldberg1991floating`). Under IEEE 754 default **`roundTiesToEven`** rounding in `binary64`, 0.1 is stored exactly as:

$$\frac{3602879701896397}{2^{55}} = 0.1000000000000000055511151231257827021181583404541015625$$

As a consequence, `0.1 + 0.2 == 0.3` evaluates to `False` in `binary64` (`0.1 + 0.2` stores `0.3000000000000000444089209850062616169452667236328125`), floating-point addition is **non-associative** (`(1e16 + (-1e16)) + 1.0 == 1.0` whereas `1e16 + ((-1e16) + 1.0) == 0.0`), and subtracting nearly equal rounded values triggers **catastrophic cancellation** (`goldberg1991floating`).

---

## 7. Abstract Computational Models and Limitations of Digital Representation

Theoretical computer science analyzes computation independently of physical hardware via formal models (`turing1937computable`; `sipser2013computation`, Ch. 1 & 3). A **Deterministic Finite Automaton (DFA)** is a 5-tuple $M = (Q, \Sigma, \delta, q_0, F)$ with fixed finite memory recognizing regular languages (such as binary strings divisible by 3 using 3 remainder states). A **Turing Machine** extends finite control with an unbounded read/write tape; under the **Church–Turing thesis**, it captures every effectively computable procedure.

| Dimension | Abstract Mathematics | Digital Computer Representation |
| :--- | :--- | :--- |
| Integers ($\mathbb{Z}$) | Countably infinite; closed under $+, -, \times$ | Finite $w$-bit modular ring $\mathbb{Z}/2^w\mathbb{Z}$ or memory-bounded bignums |
| Real Numbers ($\mathbb{R}$) | Uncountably infinite continuum; field axioms hold | Finite discrete subset ($< 2^{64}$ `binary64` states); non-associative |
| Text Symbols | Conceptual linguistic units | Finite code points serialized into validated byte sequences |
| Computability | Arbitrary functions $f: \mathbb{N} \to \mathbb{N}$ | Countably many Turing-computable functions; halting is undecidable (`turing1937computable`) |

---

## 8. Common Misconceptions

1. **"Floating-point numbers are exact real numbers with 15–17 decimal digits."** False: `binary64` stores dyadic rationals $J / 2^N$, so decimal literals like `0.1` incur immediate representation error.
2. **"Adding two positive integers always produces a larger positive integer."** True in $\mathbb{Z}$, false in fixed-width $w$-bit signed hardware where positive overflow wraps to negative values.
3. **"UTF-8 uses 1 byte per character, and Unicode is an encoding."** False: Unicode defines the character-to-code-point mapping; UTF-8 is a variable-length (1–4 byte) encoding form.
4. **"Given enough memory and time, computers can decide every well-defined mathematical problem."** False: Turing established that computable sequences are countable and that specific decision problems (such as the Halting Problem and Hilbert's Entscheidungsproblem) are strictly undecidable (`turing1937computable`).

---

## 9. Assumptions and Limitations

Fixed-width overflow semantics vary by hardware and language (hardware ALU wraparound, undefined behavior for signed overflow in C, versus arbitrary-precision software `int` in Python). Tolerance-based comparisons (`math.isclose`) handle representation rounding but cannot cure numerical instability or catastrophic cancellation. Sequential circuits with clock timing hazards, decimal floating-point formats (`decimal64`), and Unicode normalization (NFC/NFD) fall outside this introductory module.
