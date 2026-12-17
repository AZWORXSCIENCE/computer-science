# Evidence and Reproducibility Record — Data Representation and Computation

- **Concept ID:** `computer-science.fundamentals.representation`
- **Version:** `0.1.0` | **Validation Level:** `L0` (Preliminary Research Draft) | **License:** `NOASSERTION`
- **Date:** 2026-12-17

## 1. Research Methodology

Authoritative primary standards (IEEE Std 754-2019, Unicode 17.0.0/18.0.0, IETF RFC 20 and RFC 3629), foundational peer-reviewed publications (Shannon 1938/1948, Turing 1937, Goldberg 1991), Python 3 documentation, and graduate/undergraduate reference texts (Bryant & O'Hallaron 2016; Sipser 2013) were verified directly before authoring original bilingual theory, derivations, and deterministic Python code.

## 2. Source-to-Claim Mapping

| Scientific Claim | Supporting Reference Keys |
| :--- | :--- |
| Bit definition ($\log_2 2^N = N$) and Boolean switching circuits | `shannon1948mathematical`, `shannon1938symbolic` |
| Hexadecimal, unsigned, two's complement, modular overflow | `bryant2016csapp` (Ch. 1–2) |
| 7-bit ASCII (0x00–0x7F) and UTF-8 well-formed byte ranges / surrogate prohibition | `cerf1969rfc20`, `yergeau2003rfc3629`, `unicode_v17` (Tables 3-6, 3-7), `unicode2026v18` (Ch. 3 D7, D92) |
| IEEE 754 binary32/64 bitfields, `roundTiesToEven`, non-associativity, 0.1 dyadic fraction | `ieee754_2019` (Clauses 3–4), `goldberg1991floating`, `python3docs_float` |
| DFA and Turing machine formalisms and limits of computability | `turing1937computable`, `sipser2013computation` (Ch. 1, 3) |

## 3. Mathematical Correctness & Complexity Arguments

`derivation.md` proves base-$b$ uniqueness by strong induction, two's-complement bijection onto $[-2^{w-1}, 2^{w-1}-1]$, signed overflow sign-bit equivalence, exact `binary64` rounding of 0.1 to $3602879701896397 / 2^{55}$, and inductive correctness of the divisibility-by-3 DFA. Algorithmic costs are $O(\log_b N)$ for base conversion, $O(w)$ for fixed-width encoding, $O(1)$ per code point for UTF-8 encoding/decoding, and $\Theta(|w|)$ time / $\Theta(1)$ space for the DFA.

## 4. Actual Computational Verification

Execution took place in Python `3.11.8` on `Linux-4.19.0-gvisor-x86_64-with-glibc2.27` (`x86_64`), IEEE 754 binary64 (`mant_dig=53`, `epsilon=2.220446049250313e-16`). All **44 / 44 sandbox checks PASSED**, covering base conversion, unsigned/two's-complement boundaries and overflow (`100 + 50 -> -106`, `10010110`), full-adder truth table (all 8 input triples), UTF-8 round-trip against Python stdlib `chr(cp).encode('utf-8')` and rejection of overlong/surrogate/`>U+10FFFF` sequences, IEEE 754 binary64 inspection (`0.1`, `-0.0`, subnormal `5e-324`, `inf`, `nan`), `0.1 + 0.2` rounding tolerance checks, and exhaustive DFA verification on integers 0–63. Supplementary checks verified `binary32` bit layouts (`-6.5 -> 0xC0D00000`, `0.1 -> 0x3DCCCCCD`), floating-point non-associativity (`(1e16 + (-1e16)) + 1.0 == 1.0` vs `1e16 + ((-1e16) + 1.0) == 0.0`), 4-bit ripple-carry addition, and 8-bit `TMin` negation (`-(-128) = -128`).

**Unexecuted Checks:** Standalone file execution inside `AZWORXSCIENCE/computer-science`, automated JSON test-loader runs, and live `AZWORXSCIENCE/core/validator.py` execution against commit `16d090220a187edf243872b5ce0cd663b1ad7dd5` `concept.schema.v1.1.0.json` have **not** been executed.

## 5. Implementation Assumptions, Limitations & AI Disclosure

Python `int` has arbitrary precision, so fixed-width wraparound is explicitly simulated via bitmasking (`& ((1 << width) - 1)`), and `inspect_ieee754_binary64` relies on standard CPython IEEE 754 `struct.pack(">d", x)`. Endianness, Unicode normalization (NFC/NFD), decimal floating-point (`decimal64`), and sequential flip-flop circuits fall outside introductory scope. This package was drafted and sandbox-tested with AI research assistance on 2026-12-17 under AZWORXSCIENCE Governance V2.1; **independent human scientific review is pending/deferred**, and validation remains strictly `L0`.
