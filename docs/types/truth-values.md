---
title: Truth values and comparisons
---

# Truth values and comparisons

Every object has a truth value. Comparison operators test equality, order, and identity, and the rules depend on the types.

## Falsy values (`bool(x)`, `if x:`, `not x`) {#falsy}

Tests an object in a condition. The values below are falsy. All other objects are truthy.

| Form | Meaning |
|---|---|
| `None`, `False` | Falsy |
| `0`, `0.0`, `0j` | Zero of any numeric type is falsy, also `Decimal(0)` and `Fraction(0)` |
| `''`, `b''` | Empty strings and empty bytes are falsy |
| `[]`, `()`, `{}`, `set()`, `range(0)` | Empty containers and empty ranges are falsy |
| `x` with `__bool__()` or `__len__()` | Falsy if the method returns `False` or `0` (see the next entry) |

```pycon
>>> [bool(x) for x in (None, 0, 0.0, '', [], (), {}, set(), range(0))]
[False, False, False, False, False, False, False, False, False]
>>> [bool(x) for x in ('0', 'False', [0], ' ', float('nan'), (None,))]
[True, True, True, True, True, True]
```

**Watch out:** A string such as `'0'` or `'False'` is truthy, because it is not empty. `float('nan')` is also truthy. Use `if x is None` when `0` or `''` is a valid value.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#truth" />

## Truth rule for your classes (`__bool__()`, `__len__()`) {#bool-len}

Python calls `__bool__()` first, then `__len__()`. With neither method, the object is truthy.

| Form | Meaning |
|---|---|
| `__bool__(self)` | Must return a `bool`. Any other type raises `TypeError`. |
| `__len__(self)` | Falsy if the result is `0`. A negative result raises `ValueError`. |
| Neither method | Always truthy |

```pycon
>>> class A:
...     def __len__(self): return 0
>>> class B(A):
...     def __bool__(self): return True
>>> bool(A()), bool(B()), bool(object())
(False, True, True)
>>> class C:
...     def __bool__(self): return 1
>>> bool(C())
Traceback (most recent call last):
  ...
TypeError: C.__bool__() must return a bool, not int
```

**Watch out:** If a class has both methods, only `__bool__()` counts. See [special methods](/syntax/special-methods).

<DocLink href="https://docs.python.org/3.15/reference/datamodel.html#object.__bool__" />

## Comparing numbers (`==`, `<`, `int`, `float`, `complex`) {#numbers}

Numbers of different types compare by their exact mathematical value. `bool` is an `int`, so `True == 1`.

| Form | Meaning |
|---|---|
| `1 == 1.0` | `True`: equal values, different types |
| `True == 1` | `True`: `bool` is a subclass of `int` |
| `1 == 1 + 0j` | `True`: a `complex` equals a real number with imaginary part zero |
| `1 < 2.5 < 3` | A chain: means `1 < 2.5 and 2.5 < 3` |
| `1j < 2` | Raises `TypeError`: a `complex` has no order |
| `Decimal('0.5') == 0.5` | `True`: an exact comparison. `Decimal('0.1') == 0.1` is `False`. |

```pycon
>>> 1 == 1.0, 1 == True, 1 == 1 + 0j, 1 < 2.5 < 3
(True, True, True, True)
>>> 2**53 + 1 == float(2**53 + 1), 10**400 > 1e308
(False, True)
>>> 1j < 2
Traceback (most recent call last):
  ...
TypeError: '<' not supported between instances of 'complex' and 'int'
```

**Watch out:** Float arithmetic has rounding error: `0.1 + 0.2 == 0.3` is `False`. Use `math.isclose()` to compare floats.

<DocLink href="https://docs.python.org/3.15/reference/expressions.html#expressions-value-comparisons" />

## Comparing sequences and containers (`list`, `tuple`, `str`, `set`, `dict`) {#sequences}

Sequences compare item by item from the start. The first different item decides.

| Form | Meaning |
|---|---|
| `(1, 2) < (1, 3)` | `True`: the first difference decides |
| `(1, 2) < (1, 2, 0)` | `True`: a prefix is smaller |
| `[1] == (1,)` | `False`: a `list` never equals a `tuple` |
| `{1, 2} < {1, 2, 3}` | `True`: the subset test. Sets have a partial order only. |
| `{1: 2} == {1: 2}` | `True`: same keys with equal values. `dict` has no `<`. |
| `{1, 2} < {3}` and `{1, 2} > {3}` | Both `False`: neither set is a subset of the other |

```pycon
>>> (1, 2) < (1, 3), (1, 2) < (1, 2, 0), [1, 2] < [1, 3], () < (0,)
(True, True, True, True)
>>> [1] == (1,), {1, 2} == {2, 1}, {1: 'a'} == {1.0: 'a'}
(False, True, True)
>>> {1, 2} < {3}, {1, 2} > {3}
(False, False)
```

**Watch out:** Sorting a list of sets does not give a reliable order, because the order is partial. Items are compared with `==` first, then with `<` at the first difference.

<DocLink href="https://docs.python.org/3.15/reference/expressions.html#expressions-value-comparisons" />

## Mixed types (`TypeError`, `==`, `!=`) {#mixed}

Order operators raise `TypeError` for types without a common order. `==` and `!=` do not raise.

| Form | Meaning |
|---|---|
| `1 < 'a'` | Raises `TypeError` |
| `None < 1` | Raises `TypeError` |
| `[1] < (1,)` | Raises `TypeError` |
| `1 == '1'` | `False` |
| `a == b` for two objects of one class with no `__eq__()` | `False` unless `a is b` |
| `a < b` for such objects | Raises `TypeError` unless the class defines `__lt__()` |

```pycon
>>> 1 == '1', [1] == (1,), None == 0
(False, False, False)
>>> 1 < 'a'
Traceback (most recent call last):
  ...
TypeError: '<' not supported between instances of 'int' and 'str'
>>> [1, 'a'] < [1, 2]
Traceback (most recent call last):
  ...
TypeError: '<' not supported between instances of 'str' and 'int'
```

**Watch out:** A list with mixed types, such as `[1, 'a']`, fails in `sorted()` and `max()` with `TypeError`.

<DocLink href="https://docs.python.org/3.15/reference/expressions.html#expressions-value-comparisons" />

## NaN (`float('nan')`, `math.isnan()`) {#nan}

NaN means "not a number". It is not equal to any value, not even itself.

| Form | Meaning |
|---|---|
| `nan == nan` | `False` |
| `nan != nan` | `True` |
| `nan < 1`, `nan > 1` | Both `False` |
| `math.isnan(x)` | `True` if `x` is NaN. Use this to test for NaN. |
| `nan in [nan]` | `True`: containers test identity first, then equality |

```pycon
>>> nan = float('nan')
>>> nan == nan, nan != nan, nan < 1, nan > 1
(False, True, False, False)
>>> nan in [nan], [nan] == [nan], [nan] == [float('nan')]
(True, True, False)
>>> import math
>>> math.isnan(nan)
True
```

**Watch out:** `sorted()` and `max()` give results that depend on the order of the input when a NaN is present. Remove NaN values first.

<DocLink href="https://docs.python.org/3.15/reference/expressions.html#expressions-value-comparisons" />

## Identity and equality (`is`, `is not`, `==`) {#identity}

`==` asks whether two objects have equal values. `is` asks whether they are the same object.

| Form | Meaning |
|---|---|
| `a == b` | Calls `a.__eq__(b)`. The class decides the result. |
| `a is b` | `True` if both names refer to one object. It cannot be changed by a class. |
| `a is not b` | The reverse of `a is b` |
| `id(a) == id(b)` | Same test as `a is b` |

```pycon
>>> a = [1]; b = [1]
>>> a == b, a is b, a is a
(True, False, True)
>>> class E:
...     def __eq__(self, other): return True
>>> E() == 1, E() == None, E() is None
(True, True, False)
```

**Watch out:** Do not use `is` to compare numbers or strings. CPython can reuse small objects, so the result is not reliable. Python 3.8 and later give a `SyntaxWarning` for `x is 1`.

<DocLink href="https://docs.python.org/3.15/reference/expressions.html#is" />

## Comparing with None (`x is None`, `x is not None`) {#none}

`None` is the only object of its type. Use `is` to test for it. `None` equals only itself.

| Form | Meaning |
|---|---|
| `x is None` | `True` only if `x` is `None`. The standard test. |
| `x is not None` | `True` for every other object |
| `None == None` | `True` |
| `None == 0`, `None == ''` | `False`: `None` is falsy, but it is not equal to a zero value |
| `None < 1` | Raises `TypeError`: `None` has no order |
| `not None` | `True` |

```pycon
>>> None is None, None == 0, None == [], not None
(True, False, False, True)
>>> None < 1
Traceback (most recent call last):
  ...
TypeError: '<' not supported between instances of 'NoneType' and 'int'
```

**Watch out:** A class can define `__eq__()` so that `x == None` is `True`, as in the entry above. `x is None` cannot be changed, so use it.

<DocLink href="https://docs.python.org/3.15/builtins/constants.html#None" />
