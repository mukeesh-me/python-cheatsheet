---
title: Numbers
---

# Numbers

The numeric types are `int`, `float`, `complex`, and `bool`. This page lists their constructors, operations, methods, and attributes. For the operator syntax, see [Operators](/syntax/operators#arithmetic).

## Integer constructor (`int()`, `int(x, base)`) {#int-constructor}

Makes an `int` from a number or a string. A `float` is cut toward zero.

| Form | Meaning |
|---|---|
| `int()` | `0` |
| `int(x)` | `x` as an `int`. A `float` loses its fraction. |
| `int(s)` | Parse a string, `bytes`, or `bytearray` in base 10. Spaces and `_` between digits are allowed. |
| `int(s, base)` | Parse in a base from 2 to 36 |
| `int(s, 0)` | Read the base from a prefix: `0b`, `0o`, or `0x` |
| `int(x, base=10)` | The same call, with the keyword argument |

```pycon
>>> int(), int(3.99), int(-3.99), int(' 12 '), int('1_000')
(0, 3, -3, 12, 1000)
>>> int('ff', 16), int('0b101', 0), int('z', 36)
(255, 5, 35)
>>> int('x')
Traceback (most recent call last):
  ...
ValueError: invalid literal for int() with base 10: 'x'
```

**Watch out:** `int('3.5')` raises `ValueError`. Use `int(float('3.5'))`. A `base` argument needs a string, not a number.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#int" />

## Float constructor (`float()`, `float('inf')`, `float('nan')`) {#float-constructor}

Makes a `float` from a number or a string. Strings can also name infinity and not-a-number.

| Form | Meaning |
|---|---|
| `float()` | `0.0` |
| `float(x)` | `x` as a `float` |
| `float('1.5')` | Parse a decimal string. Spaces and `_` between digits are allowed. |
| `float('1e3')` | Parse exponent form: `1000.0` |
| `float('inf')`, `float('-inf')` | Infinity (also `'infinity'`) |
| `float('nan')` | Not a number. Case does not matter. |

```pycon
>>> float(3), float('1.5'), float(' 1e3 '), float('1_0.5')
(3.0, 1.5, 1000.0, 10.5)
>>> float('-Infinity'), float('NaN')
(-inf, nan)
>>> float(10**400)
Traceback (most recent call last):
  ...
OverflowError: int too large to convert to float
```

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#float" />

## Complex constructor (`complex(real, imag)`, `complex('1+2j')`) {#complex-constructor}

Makes a `complex` number from two parts or from one string. The imaginary unit is `j`.

| Form | Meaning |
|---|---|
| `complex()` | `0j` |
| `complex(real)` | A number with imaginary part `0` |
| `complex(real, imag)` | `real + imag*1j`. Both can be `float`. |
| `complex('1+2j')` | Parse a string. It must not contain spaces around the sign. |
| `complex(real=1, imag=2)` | The same call, with keyword arguments |
| `1+2j`, `3j` | Literals. `j` or `J` after a number makes an imaginary literal. |

```pycon
>>> complex(1, 2), complex(1.5), complex('3j'), 2j * 2j
((1+2j), (1.5+0j), 3j, (-4+0j))
>>> complex('1 + 2j')
Traceback (most recent call last):
  ...
ValueError: complex() arg is a malformed string
```

**Watch out:** If the first argument is a string, you cannot give a second argument. `complex` objects do not support `<` or `>`.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#complex" />

## Booleans (`bool`, `True`, `False`) {#bool}

`bool` is a subclass of `int`: `True` is `1` and `False` is `0`. It has no methods of its own.

| Form | Meaning |
|---|---|
| `bool(x)` | `True` or `False`, from the truth value of `x` |
| `bool()` | `False` |
| `True + True` | `2`. A `bool` works as an `int`. |
| `True & False`, `True \| False`, `True ^ True` | Bit operators on two `bool` values return a `bool` |
| `~True` | `-2`, an `int`. Deprecated in 3.12. Use `not`. |
| `isinstance(True, int)` | `True` |

```pycon
>>> bool(0), bool(0.0), bool(''), bool([]), bool('0')
(False, False, False, False, True)
>>> True + True, True * 5, sum([True, False, True])
(2, 5, 2)
>>> True & False, True | False, True ^ True, isinstance(True, int)
(False, True, False, True)
```

**Watch out:** `True == 1` and `hash(True) == hash(1)`. So `{1: 'a', True: 'b'}` has one key. You cannot subclass `bool`. `~True` raises `DeprecationWarning`, and 3.16 removes it. For falsy values, see [Truth values](/types/truth-values).

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#bltin-boolean-values" />

## Arithmetic operations (`+`, `-`, `*`, `/`, `//`, `%`, `**`, `abs`, `divmod`) {#operations}

These operations work on `int`, `float`, and `complex`. Mixed types widen: `int`, then `float`, then `complex`.

| Form | Meaning |
|---|---|
| `x + y`, `x - y`, `x * y` | Sum, difference, product |
| `x / y` | True division. Always a `float` (a `complex` if an operand is). |
| `x // y` | Floor division. Not for `complex`. |
| `x % y` | Remainder. Not for `complex`. |
| `x ** y`, `pow(x, y)` | Power. `pow(x, y, m)` takes a modulus (integers only). |
| `-x`, `+x` | Negation, identity |
| `abs(x)` | Absolute value. For `complex`, the magnitude (a `float`). |
| `divmod(x, y)` | The pair `(x // y, x % y)` |
| `int(x)`, `float(x)`, `complex(x)` | Conversions |
| `round(x)`, `round(x, n)` | Round half to even. See [round](/builtins/numbers-and-math#round). |
| `x == y`, `x < y` | Compare by value across `int` and `float`. `complex` supports only `==` and `!=`. |

```pycon
>>> 7 / 2, 6 / 3, 2 ** -1, 2 ** 100
(3.5, 2.0, 0.5, 1267650600228229401496703205376)
>>> 1 == 1.0, abs(3+4j), pow(3, 4, 5), round(2.5), round(3.5)
(True, 5.0, 1, 2, 4)
>>> 1 / 0
Traceback (most recent call last):
  ...
ZeroDivisionError: division by zero
```

**Watch out:** `int` has no size limit. `float` overflow in `**` raises `OverflowError`, but `1e308 * 10` gives `inf`.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#typesnumeric" />

## Integer division and modulo (`//`, `%`, `divmod()`) {#division-modulo}

`//` rounds toward negative infinity. `%` takes the sign of the divisor. Always `x == (x // y) * y + x % y`.

| Form | Meaning |
|---|---|
| `7 // 2` | `3` |
| `-7 // 2` | `-4`, not `-3` |
| `7 % -3` | `-2`. The result has the sign of the divisor. |
| `-7 % 3` | `2`. The result is never negative for a positive divisor. |
| `divmod(-7, 2)` | `(-4, 1)` |
| `7.5 // 2` | `3.0`. For a `float`, the result is a whole-number `float`. |
| `int(-7 / 2)` | `-3`. Cuts toward zero, unlike `//`. |

```pycon
>>> 7 // 2, -7 // 2, 7 // -2, -7 // -2
(3, -4, -4, 3)
>>> 7 % 3, -7 % 3, 7 % -3, -7 % -3
(1, 2, -2, -1)
>>> divmod(-7, 2), divmod(7.5, 2), -7.5 % 2
((-4, 1), (3.0, 1.5), 0.5)
```

**Watch out:** `//` and `%` by zero raise `ZeroDivisionError`, also for `float`. For a result that cuts toward zero, use `int(x / y)` or `math.fmod`.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#typesnumeric" />

## Float precision (`0.1 + 0.2`, `repr`, `math.isclose`) {#precision}

A `float` is a 64-bit binary number. Most decimal fractions are not exact. `repr` gives the shortest exact text.

| Form | Meaning |
|---|---|
| `0.1 + 0.2` | `0.30000000000000004`, not `0.3` |
| `repr(x)` | Shortest string that gives the same `float` |
| `0.1 + 0.2 == 0.3` | `False`. Do not compare `float` values with `==`. |
| `float(2**53) + 1` | `9007199254740992.0`. Integers above `2**53` lose exactness. |
| `x.as_integer_ratio()` | The exact stored value as a fraction |
| `math.isclose(a, b)` | Compare with a tolerance. See the `math` module. |

```pycon
>>> 0.1 + 0.2, 0.1 * 3, 0.1 + 0.2 == 0.3
(0.30000000000000004, 0.30000000000000004, False)
>>> (0.1).as_integer_ratio()
(3602879701896397, 36028797018963968)
>>> 1e16 + 1, 1e22, 1e-5, float(2**53) + 1
(1e+16, 1e+22, 1e-05, 9007199254740992.0)
```

**Watch out:** For exact decimal money values, use the `decimal` module. For exact fractions, use `fractions`.

<DocLink href="https://docs.python.org/3.15/tutorial/floatingpoint.html#tut-fp-issues" />

## Infinity and not-a-number (`float('inf')`, `float('nan')`) {#inf-nan}

`inf` and `nan` are special `float` values. A `nan` is not equal to anything, not even to itself.

| Form | Meaning |
|---|---|
| `float('inf')`, `-float('inf')` | Positive and negative infinity. `math.inf` is the same value. |
| `float('nan')` | Not a number. `math.nan` is the same value. |
| `nan == nan` | `False`. Test with `math.isnan(x)` or `x != x`. |
| `inf - inf`, `inf * 0` | `nan` |
| `inf + 1`, `1e308 * 10` | `inf` |
| `x < nan`, `x > nan` | `False` for every `x` |

```pycon
>>> inf, nan = float('inf'), float('nan')
>>> inf + 1, inf - inf, nan == nan, nan != nan
(inf, nan, False, True)
>>> 1e308 * 10, -1e308 * 10, 1 / inf
(inf, -inf, 0.0)
```

**Watch out:** `nan` breaks sorting and `min`/`max` without an error. Remove `nan` before you compare a list of `float` values.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#typesnumeric" />

## Integer methods (`int.bit_length()`, `int.to_bytes()`, `int.from_bytes()`) {#int-methods}

Methods on `int` for bits, byte conversion, and duck-type compatibility with `float`.

| Form | Meaning |
|---|---|
| `int.bit_length()` | Number of bits needed, without sign and leading zeros. `0` gives `0`. |
| `int.bit_count()` <SinceBadge v="3.10" /> | Number of `1` bits in the absolute value |
| `int.to_bytes(length=1, byteorder='big', *, signed=False)` | Bytes of the integer. `length` and `byteorder` have defaults from 3.11. |
| `int.from_bytes(bytes, byteorder='big', *, signed=False)` | Class method. Make an `int` from bytes or an iterable of `int`. |
| `int.as_integer_ratio()` <SinceBadge v="3.8" /> | `(self, 1)` |
| `int.is_integer()` <SinceBadge v="3.12" /> | Always `True`. Matches `float.is_integer`. |

```pycon
>>> (37).bit_length(), (-37).bit_length(), (19).bit_count()
(6, 6, 3)
>>> (1024).to_bytes(2, 'big'), (1000).to_bytes(2, 'little')
(b'\x04\x00', b'\xe8\x03')
>>> int.from_bytes(b'\xfc\x00', 'big', signed=True), (10).as_integer_ratio()
(-1024, (10, 1))
```

**Watch out:** `to_bytes` raises `OverflowError` if the value does not fit in `length` bytes. A negative number needs `signed=True`.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#int.to_bytes" />

## Float methods (`float.is_integer()`, `float.hex()`, `float.from_number()`) {#float-methods}

Methods on `float`: exact ratio, whole-number test, hexadecimal form, and conversion from a number.

| Form | Meaning |
|---|---|
| `float.as_integer_ratio()` | Exact ratio `(n, d)` in lowest terms. `inf` raises `OverflowError`; `nan` raises `ValueError`. |
| `float.is_integer()` | `True` if the value is finite and whole |
| `float.hex()` | Exact hexadecimal text, for example `'0x1.8000000000000p+0'` |
| `float.fromhex(string)` | Class method. Make a `float` from hexadecimal text. |
| `float.from_number(number, /)` <SinceBadge v="3.14" /> | Class method. Convert a number to `float`; use `__float__()` or `__index__()`. |
| `complex.from_number(number, /)` <SinceBadge v="3.14" /> | Class method. Convert a number to `complex`; use `__complex__()`, `__float__()`, or `__index__()`. |

```pycon
>>> (2.0).is_integer(), (2.5).is_integer(), (0.75).as_integer_ratio()
(True, False, (3, 4))
>>> (1.5).hex(), float.fromhex('0x1.8p0')
('0x1.8000000000000p+0', 1.5)
>>> float.from_number(3), complex.from_number(3)
(3.0, (3+0j))
```

**Watch out:** `float.from_number` and `complex.from_number` do not accept a string. Use `float(s)` for a string.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#float.from_number" />

## Number attributes and `conjugate()` (`real`, `imag`, `numerator`, `denominator`) {#attributes}

All number types have `real`, `imag`, and `conjugate()`. Only `int` has `numerator` and `denominator`. `bool` uses the `int` ones.

| Form | Meaning |
|---|---|
| `int.real` | The number itself |
| `int.imag` | `0` |
| `int.numerator` | The number itself |
| `int.denominator` | `1` |
| `int.conjugate()` | The number itself |
| `float.real` | The number itself |
| `float.imag` | `0.0` |
| `float.conjugate()` | The number itself |
| `complex.real` | Real part, a `float` |
| `complex.imag` | Imaginary part, a `float` |
| `complex.conjugate()` | Same real part, imaginary part with opposite sign |

```pycon
>>> (3+4j).real, (3+4j).imag, (3+4j).conjugate()
(3.0, 4.0, (3-4j))
>>> (5).real, (5).imag, (5).numerator, (5).denominator
(5, 0, 5, 1)
>>> (2.5).real, (2.5).imag, True.numerator
(2.5, 0.0, 1)
```

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#typesnumeric" />

## Integer string-conversion limit (`sys.set_int_max_str_digits()`) {#int-str-limit}

CPython detail: converting an `int` to or from a decimal string fails above 4300 digits. The limit stops slow attacks.

| Form | Meaning |
|---|---|
| `sys.get_int_max_str_digits()` | The current limit. The default is `4300`. |
| `sys.set_int_max_str_digits(n)` <SinceBadge v="3.11" /> | Set the limit. `0` removes it. A nonzero `n` must be at least `640`. |
| `-X int_max_str_digits=n` | Command-line option for the same limit |
| `PYTHONINTMAXSTRDIGITS=n` | Environment variable for the same limit |

```pycon
>>> import sys
>>> sys.get_int_max_str_digits()
4300
>>> len(str(10**4299))
4300
>>> str(10**4300)
Traceback (most recent call last):
  ...
ValueError: Exceeds the limit (4300 digits) for integer string conversion; use sys.set_int_max_str_digits() to increase the limit
```

**Watch out:** The limit applies to bases that are not a power of 2. `hex()`, `bin()`, and `int(s, 16)` have no limit.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#int-max-str-digits" />
