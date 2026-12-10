---
title: range
---

# range

A `range` is an immutable sequence of integers. It stores only `start`, `stop`, and `step`, so it uses the same small memory for any length.

## Forms (`range(stop)`, `range(start, stop)`, `range(start, stop, step)`) {#forms}

Makes a sequence of integers. The `stop` value is not in the result.

| Form | Meaning |
|---|---|
| `range(stop)` | `0, 1, ..., stop - 1` |
| `range(start, stop)` | `start, start + 1, ..., stop - 1` |
| `range(start, stop, step)` | Every `step`th integer from `start`, before `stop` |
| `range(10, 0, -3)` | Negative `step`: counts down while the value is above `stop` |
| `range(n)` with `n <= 0` | Empty range |

```pycon
>>> list(range(4)), list(range(2, 6)), list(range(0, 10, 3))
([0, 1, 2, 3], [2, 3, 4, 5], [0, 3, 6, 9])
>>> list(range(10, 0, -3)), list(range(5, 5)), list(range(3, 0))
([10, 7, 4, 1], [], [])
>>> range(0, 10, 0)
Traceback (most recent call last):
  ...
ValueError: range() arg 3 must not be zero
```

**Watch out:** The arguments must be `int` or have `__index__()`. A `float` raises `TypeError`. The call takes no keyword arguments.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#typesseq-range" />

## Attributes (`range.start`, `range.stop`, `range.step`) {#attributes}

Read-only attributes with the values that you gave. The defaults are `0` and `1`.

| Form | Meaning |
|---|---|
| `range.start` | First value. `0` if you gave only `stop`. |
| `range.stop` | End value. It is not in the range. |
| `range.step` | Step between values. `1` if you did not give it. |

```pycon
>>> r = range(2, 20, 5)
>>> r.start, r.stop, r.step
(2, 20, 5)
>>> range(7).start, range(7).stop, range(7).step
(0, 7, 1)
>>> repr(range(1, 5, 1)), repr(range(1, 5, 2))
('range(1, 5)', 'range(1, 5, 2)')
```

**Watch out:** `stop` is the value that you gave, not the last item. The range `range(0, 10, 3)` ends at `9`, but its `stop` is `10`.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#range.start" />

## Methods (`range.count()`, `range.index()`) {#methods}

Both methods compute the answer from the numbers, without a loop.

| Form | Meaning |
|---|---|
| `range.count(value)` | `1` if `value` is in the range, `0` if not |
| `range.index(value)` | Position of `value`. Raises `ValueError` if it is not in the range. |

```pycon
>>> r = range(0, 20, 4)
>>> r.count(8), r.count(9), r.index(8)
(1, 0, 2)
>>> r.index(9)
Traceback (most recent call last):
  ...
ValueError: range.index(x): x not in range
```

**Watch out:** Unlike `list.index`, `range.index` takes no `start` and `stop` arguments in 3.15. Slice the range first.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#range.index" />

## Operations (`len()`, `in`, indexing, slicing, `==`, `reversed()`) {#operations}

A `range` supports the common sequence operations. Each one is fast, because it uses arithmetic.

| Form | Meaning |
|---|---|
| `len(r)` | Number of items. The result must fit in a C `ssize_t`. |
| `x in r` | Membership. Takes constant time for an `int` `x`. |
| `r[i]`, `r[-1]` | One item. `IndexError` if outside the range. |
| `r[i:j:k]` | A slice is a new `range`, not a `list` |
| `r1 == r2` | Equal if both give the same items in the same order |
| `reversed(r)`, `r[::-1]` | Items in reverse order |
| `for x in r` | Lazy loop. The items are made one at a time. |
| `min(r)`, `max(r)`, `sum(r)` | Work as for any iterable. `min` and `max` still read each item. |
| `list(r)` | All items in a new list |
| `hash(r)` | Defined. A `range` is hashable. |

```pycon
>>> r = range(0, 10, 3)
>>> len(r), 6 in r, 7 in r, r[1], r[-1], r[1:], r[::-1]
(4, True, False, 3, 9, range(3, 12, 3), range(9, -3, -3))
>>> range(0, 3, 2) == range(0, 4, 2), range(3) == [0, 1, 2]
(True, False)
>>> 10**19 in range(10**20), range(10**20)[5]
(True, 5)
```

**Watch out:** `5.0 in range(10)` is `True`, but it is slow: Python tests each item. Two empty ranges are equal, whatever their arguments. A `range` has no `+` or `*`, and `<` raises `TypeError`.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#typesseq-range" />
