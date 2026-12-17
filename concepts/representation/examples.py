"""
AZWORXSCIENCE Mission 07 — Concept 01: Data Representation and Computation
Concept ID: computer-science.fundamentals.representation
Version: 0.1.0 | License: NOASSERTION

Educational, deterministic Python 3 reference implementations using only the
standard library. All operations validate inputs and enforce explicit bounds.
"""

from __future__ import annotations

import math
import struct
from decimal import Decimal
from typing import Dict, List, Sequence, Tuple, Union

MAX_BIT_WIDTH = 64
MAX_BASE_VALUE = 2**64
MAX_DFA_LENGTH = 10_000
DIGITS = "0123456789ABCDEF"


def integer_to_base(n: int, base: int) -> str:
    """Convert non-negative integer n to positional string in base b (2 <= b <= 16).

    Args:
        n: Non-negative integer (0 <= n <= MAX_BASE_VALUE).
        base: Target radix integer (2 <= base <= 16).

    Returns:
        Uppercase positional numeral string.

    Raises:
        TypeError: If n or base is not an int (or is a bool).
        ValueError: If n < 0, n > MAX_BASE_VALUE, or base not in [2, 16].
    """
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("n must be an integer (not bool).")
    if isinstance(base, bool) or not isinstance(base, int):
        raise TypeError("base must be an integer (not bool).")
    if n < 0:
        raise ValueError("n must be non-negative.")
    if n > MAX_BASE_VALUE:
        raise ValueError(f"n exceeds bounded limit {MAX_BASE_VALUE}.")
    if not (2 <= base <= 16):
        raise ValueError("base must satisfy 2 <= base <= 16.")
    if n == 0:
        return "0"
    digits: List[str] = []
    q = n
    while q > 0:
        q, r = divmod(q, base)
        digits.append(DIGITS[r])
    digits.reverse()
    return "".join(digits)


def base_to_integer(text: str, base: int) -> int:
    """Parse a non-negative positional numeral string in base b (2 <= b <= 16)."""
    if not isinstance(text, str) or len(text) == 0:
        raise ValueError("text must be a non-empty string.")
    if len(text) > 128:
        raise ValueError("text length exceeds bounded limit of 128 characters.")
    if isinstance(base, bool) or not isinstance(base, int) or not (2 <= base <= 16):
        raise ValueError("base must be an integer satisfying 2 <= base <= 16.")
    valid = DIGITS[:base]
    total = 0
    for ch in text.upper():
        idx = valid.find(ch)
        if idx == -1:
            raise ValueError(f"Invalid digit {ch!r} for base {base}.")
        total = total * base + idx
    return total


def encode_unsigned(value: int, width: int) -> str:
    """Encode an integer into a fixed-width unsigned w-bit binary string."""
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError("value must be an integer.")
    if isinstance(width, bool) or not isinstance(width, int) or not (1 <= width <= MAX_BIT_WIDTH):
        raise ValueError(f"width must be an integer in [1, {MAX_BIT_WIDTH}].")
    if not (0 <= value <= (1 << width) - 1):
        raise OverflowError(
            f"Unsigned value {value} out of range [0, {(1 << width) - 1}] for width={width}."
        )
    return format(value, f"0{width}b")


def encode_twos_complement(value: int, width: int) -> str:
    """Encode a signed integer into a w-bit two's-complement binary string."""
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError("value must be an integer.")
    if isinstance(width, bool) or not isinstance(width, int) or not (2 <= width <= MAX_BIT_WIDTH):
        raise ValueError(f"width must be an integer in [2, {MAX_BIT_WIDTH}].")
    min_val = -(1 << (width - 1))
    max_val = (1 << (width - 1)) - 1
    if not (min_val <= value <= max_val):
        raise OverflowError(
            f"Signed value {value} out of two's complement range [{min_val}, {max_val}] for width={width}."
        )
    raw = value if value >= 0 else (1 << width) + value
    return format(raw, f"0{width}b")


def decode_twos_complement(bits: str) -> int:
    """Decode a w-bit (w >= 2) two's-complement binary string into a signed int."""
    if not isinstance(bits, str) or len(bits) < 2 or len(bits) > MAX_BIT_WIDTH:
        raise ValueError(f"bits must be a binary string of length in [2, {MAX_BIT_WIDTH}].")
    if any(c not in "01" for c in bits):
        raise ValueError("bits must contain only '0' and '1'.")
    w = len(bits)
    unsigned_val = base_to_integer(bits, 2)
    return unsigned_val - (1 << w) if bits[0] == "1" else unsigned_val


def fixed_width_twos_complement_add(a: int, b: int, width: int) -> Dict[str, Union[int, str, bool]]:
    """Add two w-bit two's-complement integers modulo 2^w and detect signed overflow."""
    bits_a = encode_twos_complement(a, width)
    bits_b = encode_twos_complement(b, width)
    mask = (1 << width) - 1
    raw_sum = (int(bits_a, 2) + int(bits_b, 2)) & mask
    result_bits = format(raw_sum, f"0{width}b")
    wrapped_val = decode_twos_complement(result_bits)
    exact_val = a + b
    min_val = -(1 << (width - 1))
    max_val = (1 << (width - 1)) - 1
    overflow = not (min_val <= exact_val <= max_val)
    bit_overflow = (bits_a[0] == bits_b[0]) and (result_bits[0] != bits_a[0])
    assert overflow == bit_overflow, "Signed overflow invariant mismatch."
    return {
        "a_bits": bits_a,
        "b_bits": bits_b,
        "result_bits": result_bits,
        "wrapped_value": wrapped_val,
        "exact_value": exact_val,
        "overflow": overflow,
    }


def gate_not(a: int) -> int:
    if a not in (0, 1) or isinstance(a, bool):
        raise ValueError("Bit must be integer 0 or 1.")
    return 1 - a


def gate_and(a: int, b: int) -> int:
    if a not in (0, 1) or b not in (0, 1) or isinstance(a, bool) or isinstance(b, bool):
        raise ValueError("Bits must be integer 0 or 1.")
    return a & b


def gate_or(a: int, b: int) -> int:
    if a not in (0, 1) or b not in (0, 1) or isinstance(a, bool) or isinstance(b, bool):
        raise ValueError("Bits must be integer 0 or 1.")
    return a | b


def gate_xor(a: int, b: int) -> int:
    if a not in (0, 1) or b not in (0, 1) or isinstance(a, bool) or isinstance(b, bool):
        raise ValueError("Bits must be integer 0 or 1.")
    return a ^ b


def full_adder(a: int, b: int, carry_in: int) -> Tuple[int, int]:
    """1-bit full adder built from basic logic gates; returns (sum_bit, carry_out)."""
    s1 = gate_xor(a, b)
    sum_bit = gate_xor(s1, carry_in)
    c1 = gate_and(a, b)
    c2 = gate_and(s1, carry_in)
    carry_out = gate_or(c1, c2)
    return sum_bit, carry_out


def utf8_encode_codepoint(code_point: int) -> List[int]:
    """Encode a Unicode scalar value to well-formed UTF-8 byte values (1..4 bytes)."""
    if isinstance(code_point, bool) or not isinstance(code_point, int):
        raise TypeError("code_point must be an integer.")
    if not (0 <= code_point <= 0x10FFFF):
        raise ValueError("code_point out of Unicode range U+0000..U+10FFFF.")
    if 0xD800 <= code_point <= 0xDFFF:
        raise ValueError("UTF-16 surrogate code points U+D800..U+DFFF are not valid Unicode scalar values.")
    if code_point <= 0x7F:
        return [code_point]
    if code_point <= 0x7FF:
        return [0xC0 | (code_point >> 6), 0x80 | (code_point & 0x3F)]
    if code_point <= 0xFFFF:
        return [
            0xE0 | (code_point >> 12),
            0x80 | ((code_point >> 6) & 0x3F),
            0x80 | (code_point & 0x3F),
        ]
    return [
        0xF0 | (code_point >> 18),
        0x80 | ((code_point >> 12) & 0x3F),
        0x80 | ((code_point >> 6) & 0x3F),
        0x80 | (code_point & 0x3F),
    ]


def utf8_decode_single(byte_seq: Sequence[int]) -> int:
    """Decode one well-formed UTF-8 sequence, rejecting overlong, surrogate, and >U+10FFFF bytes."""
    if not isinstance(byte_seq, (list, tuple, bytes)) or not (1 <= len(byte_seq) <= 4):
        raise ValueError("byte_seq must have length 1..4.")
    bs = list(byte_seq)
    if any(isinstance(b, bool) or not isinstance(b, int) or not (0 <= b <= 0xFF) for b in bs):
        raise ValueError("All elements must be integers in [0, 255].")
    n = len(bs)
    if n == 1:
        if not (0x00 <= bs[0] <= 0x7F):
            raise ValueError("Ill-formed 1-byte UTF-8 sequence.")
        return bs[0]
    if any(not (0x80 <= b <= 0xBF) for b in bs[1:]):
        raise ValueError("Invalid UTF-8 continuation byte.")
    if n == 2:
        if not (0xC2 <= bs[0] <= 0xDF):
            raise ValueError("Ill-formed or overlong 2-byte UTF-8 lead byte.")
        return ((bs[0] & 0x1F) << 6) | (bs[1] & 0x3F)
    if n == 3:
        b0, b1, b2 = bs
        if b0 == 0xE0 and not (0xA0 <= b1 <= 0xBF):
            raise ValueError("Overlong 3-byte UTF-8 sequence.")
        if b0 == 0xED and not (0x80 <= b1 <= 0x9F):
            raise ValueError("Surrogate code point forbidden in UTF-8.")
        if not (0xE0 <= b0 <= 0xEF):
            raise ValueError("Invalid 3-byte UTF-8 lead byte.")
        return ((b0 & 0x0F) << 12) | ((b1 & 0x3F) << 6) | (b2 & 0x3F)
    b0, b1, b2, b3 = bs
    if b0 == 0xF0 and not (0x90 <= b1 <= 0xBF):
        raise ValueError("Overlong 4-byte UTF-8 sequence.")
    if b0 == 0xF4 and not (0x80 <= b1 <= 0x8F):
        raise ValueError("Code point exceeds U+10FFFF.")
    if not (0xF0 <= b0 <= 0xF4):
        raise ValueError("Invalid 4-byte UTF-8 lead byte.")
    return ((b0 & 0x07) << 18) | ((b1 & 0x3F) << 12) | ((b2 & 0x3F) << 6) | (b3 & 0x3F)


def inspect_ieee754_binary64(x: float) -> Dict[str, Union[int, str, float, bool]]:
    """Decompose an IEEE 754 binary64 float into sign, exponents, fraction bits, and exact decimal."""
    if isinstance(x, bool) or not isinstance(x, (int, float)):
        raise TypeError("x must be a float or int.")
    xf = float(x)
    bits_int = struct.unpack(">Q", struct.pack(">d", xf))[0]
    bit_str = format(bits_int, "064b")
    sign = int(bit_str[0], 2)
    exp_bits = bit_str[1:12]
    frac_bits = bit_str[12:]
    biased_exp = int(exp_bits, 2)
    frac_int = int(frac_bits, 2)
    bias = 1023
    if biased_exp == 0:
        classification = "zero" if frac_int == 0 else "subnormal"
        unbiased_exp = 1 - bias
    elif biased_exp == 2047:
        classification = "infinity" if frac_int == 0 else "nan"
        unbiased_exp = 1024
    else:
        classification = "normal"
        unbiased_exp = biased_exp - bias
    exact_decimal = str(Decimal.from_float(xf)) if math.isfinite(xf) else str(xf)
    return {
        "sign": sign,
        "biased_exponent": biased_exp,
        "unbiased_exponent": unbiased_exp,
        "exponent_bits": exp_bits,
        "fraction_bits": frac_bits,
        "classification": classification,
        "exact_decimal": exact_decimal,
    }


def dfa_binary_divisible_by_3(bit_string: str) -> Dict[str, Union[bool, int, List[int]]]:
    """Deterministic Finite Automaton recognizing non-empty binary strings divisible by 3."""
    if not isinstance(bit_string, str) or len(bit_string) == 0:
        raise ValueError("bit_string must be a non-empty binary string.")
    if len(bit_string) > MAX_DFA_LENGTH:
        raise ValueError(f"bit_string exceeds bounded length {MAX_DFA_LENGTH}.")
    if any(ch not in "01" for ch in bit_string):
        raise ValueError("bit_string must contain only '0' and '1'.")
    delta = {0: {"0": 0, "1": 1}, 1: {"0": 2, "1": 0}, 2: {"0": 1, "1": 2}}
    state = 0
    trace = [0]
    for ch in bit_string:
        state = delta[state][ch]
        trace.append(state)
    return {"accepted": state == 0, "final_state": state, "state_trace": trace}


if __name__ == "__main__":
    print("42 in base 2:", integer_to_base(42, 2))
    print("255 in base 16:", integer_to_base(255, 16))
    print("8-bit signed 100 + 50:", fixed_width_twos_complement_add(100, 50, 8))
    print("UTF-8 U+20AC:", [hex(b) for b in utf8_encode_codepoint(0x20AC)])
    print("IEEE 754 binary64(0.1):", inspect_ieee754_binary64(0.1)["exact_decimal"])
    print("DFA div-by-3('110'):", dfa_binary_divisible_by_3("110"))
