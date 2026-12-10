---
title: Numbers and math
---

# Numbers and math

Built-in functions for absolute value, division, powers, rounding, sums, and the smallest or largest item.

## `abs()` {#abs}

Returns the absolute value (the size without the sign) of a number.

| Form | Meaning |
|---|---|
| `abs(x)` | Absolute value of `int`, `float`, or `bool` |
| `abs(z)` | For a `complex` number, its magnitude as a `float` |
| `abs(obj)` | Calls `obj.__abs__()` for other objects |

```pycon
>>> abs(-7), abs(-2.5), abs(3 + 4j)
(7, 2.5, 5.0)
>>> from fractions import Fraction
>>> abs(Fraction(-1, 3))
Fraction(1, 3)
```

**Watch out:** `abs()` raises `TypeError` for an object without `__abs__()`, such as a `str`.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#abs" />

## `divmod()` {#divmod}

Returns the quotient and the remainder of a division as one tuple.

| Form | Meaning |
|---|---|
| `divmod(x, y)` | The tuple `(x // y, x % y)` |

```pycon
>>> divmod(17, 5)
(3, 2)
>>> divmod(-7, 2)
(-4, 1)
>>> divmod(7.5, 2)
(3.0, 1.5)
>>> divmod(1, 0)
Traceback (most recent call last):
  ...
ZeroDivisionError: division by zero
```

**Watch out:** The quotient rounds toward negative infinity. The remainder has the sign of `y`.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#divmod" />

## `pow()` {#pow}

Raises a number to a power (exponentiation), with an optional modulus.

| Form | Meaning |
|---|---|
| `pow(base, exp)` | Same as `base ** exp` |
| `pow(base, exp, mod)` | Same as `base ** exp % mod`, but faster. `int` arguments only. |
| `pow(base, exp, mod=None)` | `mod` can be a keyword argument <SinceBadge v="3.8" /> |
| `pow(base, -n, mod)` | Modular inverse power. `base` and `mod` must be coprime. <SinceBadge v="3.8" /> |

```pycon
>>> pow(2, 10), pow(2, -1), pow(2, 0.5)
(1024, 0.5, 1.4142135623730951)
>>> pow(3, 4, 5)
1
>>> pow(2, -1, 5)
3
```

**Watch out:** An `int` base with a negative `int` exponent gives a `float`. A negative base with a fraction exponent gives a `complex` number.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#pow" />

## `round()` {#round}

Rounds a number to a given number of decimal digits. Ties go to the nearest even digit.

| Form | Meaning |
|---|---|
| `round(x)` | Nearest `int`. A tie goes to the even `int`. |
| `round(x, ndigits)` | Same type as `x`, rounded to `ndigits` decimal digits |
| `round(x, -n)` | Round to tens, hundreds, and so on |
| `round(x, None)` | Same as `round(x)` |

```pycon
>>> round(2.5), round(3.5), round(-0.5)
(2, 4, 0)
>>> round(1234, -2), round(1.2345, 2)
(1200, 1.23)
>>> round(2.675, 2)
2.67
```

**Watch out:** Most decimal fractions have no exact `float` form. `2.675` is stored a little below 2.675, so it rounds down. Use `decimal` for exact decimal rounding.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#round" />

## `sum()` {#sum}

Adds the items of an iterable from left to right and returns the total.

| Form | Meaning |
|---|---|
| `sum(iterable)` | Total of the items, starting from `0` |
| `sum(iterable, start)` | Start from `start` instead of `0` |
| `sum(iterable, start=0)` | `start` can be a keyword argument <SinceBadge v="3.8" /> |

```pycon
>>> sum([1, 2, 3]), sum([1, 2, 3], 10)
(6, 16)
>>> sum([[1], [2, 3]], [])
[1, 2, 3]
>>> sum(['a', 'b'], '')
Traceback (most recent call last):
  ...
TypeError: sum() can't sum strings [use ''.join(seq) instead]
```

**Watch out:** Use `''.join()` for strings. `sum()` of lists copies the list each step, so it is slow for long input. Use `itertools.chain`.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#sum" />

## Float precision of sums (`math.fsum()`, compensated sum) {#sum-float}

`sum()` adds `float` items with a compensated algorithm, so the result has less rounding error than a plain loop.

| Form | Meaning |
|---|---|
| `sum(floats)` | Compensated sum of `float` items <SinceBadge v="3.12" /> |
| `math.fsum(floats)` | Exactly rounded sum. Slower than `sum()`. |
| `a + b + c` | Plain left-to-right addition. More rounding error. |

```pycon
>>> 0.1 + 0.2 + 0.3
0.6000000000000001
>>> sum([0.1, 0.2, 0.3])
0.6
>>> import math
>>> sum([1e100, 1.0, -1e100]), math.fsum([1e100, 1.0, -1e100])
(1.0, 1.0)
```

**Watch out:** Compensation works only while all items are `float` or `int`. A `Decimal` or `Fraction` sum is exact by itself.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#sum" />

## `min()` {#min}

Returns the smallest item of an iterable, or the smallest of several arguments.

| Form | Meaning |
|---|---|
| `min(iterable)` | Smallest item. Raises `ValueError` if empty. |
| `min(iterable, default=obj)` | Return `obj` if the iterable is empty |
| `min(iterable, key=func)` | Compare the results of `func(item)` |
| `min(a, b, *args, key=func)` | Smallest of two or more positional arguments |

```pycon
>>> min(4, 2, 8), min('hello'), min([], default=0)
(2, 'e', 0)
>>> min(['pear', 'fig', 'apple'], key=len)
'fig'
>>> min([])
Traceback (most recent call last):
  ...
ValueError: min() iterable argument is empty
```

**Watch out:** On a tie, `min()` returns the first item. `default` is not allowed with several positional arguments.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#min" />

## `max()` {#max}

Returns the largest item of an iterable, or the largest of several arguments.

| Form | Meaning |
|---|---|
| `max(iterable)` | Largest item. Raises `ValueError` if empty. |
| `max(iterable, default=obj)` | Return `obj` if the iterable is empty |
| `max(iterable, key=func)` | Compare the results of `func(item)` |
| `max(a, b, *args, key=func)` | Largest of two or more positional arguments |

```pycon
>>> max(4, 2, 8), max([3, 9, 1]), max([], default=None)
(8, 9, None)
>>> max(['pear', 'fig', 'apple'], key=len)
'apple'
>>> max(3, 3.0), max(3.0, 3)
(3, 3.0)
>>> max([1], [1, 0])
[1, 0]
```

**Watch out:** On a tie, `max()` returns the first item. `max([4])` takes an iterable, but `max(4)` raises `TypeError`.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#max" />
