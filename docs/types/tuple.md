---
title: tuple
---

# tuple

A `tuple` is an immutable sequence. After you make it, you cannot add, remove, or replace an item. It has two methods.

## Methods (`tuple.count()`, `tuple.index()`) {#methods}

Counts a value, or finds the position of its first match. Both compare with `==`.

| Form | Meaning |
|---|---|
| `tuple.count(value)` | Number of items equal to `value` |
| `tuple.index(value, start=0, stop=sys.maxsize)` | Position of the first item equal to `value`, searching from `start` up to `stop` |

```pycon
>>> t = (1, 2, 2, 3)
>>> t.count(2), t.index(2), t.index(2, 2), t.index(3, 1, 4)
(2, 1, 2, 3)
>>> t.index(2, 0, 1)
Traceback (most recent call last):
  ...
ValueError: tuple.index(x): x not in tuple
```

**Watch out:** `index` raises `ValueError` if there is no match. The returned position counts from the start of the whole tuple, not from `start`.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#tuple.index" />

## Creating tuples (`()`, `(1,)`, `tuple(iterable)`) {#creating}

The comma makes a tuple, not the parentheses. A single item needs a trailing comma.

| Form | Meaning |
|---|---|
| `()`, `tuple()` | Empty tuple. It needs the parentheses. |
| `(1,)`, `1,` | Tuple with one item |
| `(1)` | Not a tuple. It is the `int` `1`. |
| `1, 2, 3` | Tuple, written without parentheses |
| `tuple(iterable)` | Tuple from the items of an iterable |
| `(*a, *b)` | Tuple from unpacking two iterables |

```pycon
>>> type(()), type((1,)), type((1))
(<class 'tuple'>, <class 'tuple'>, <class 'int'>)
>>> tuple('ab'), tuple(range(3)), (*'ab', *[1]), 1, 2
(('a', 'b'), (0, 1, 2), ('a', 'b', 1), 1, 2)
```

**Watch out:** A trailing comma in a call or assignment, such as `x = 1,`, also makes a tuple. This is a common bug.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#typesseq-tuple" />

## Packing and unpacking (`a, b = t`, `*rest`) {#packing}

Packing makes a tuple from values. Unpacking puts items into names. Counts must match, unless you use `*`.

| Form | Meaning |
|---|---|
| `t = 1, 2, 3` | Packing |
| `a, b, c = t` | Unpacking. A wrong count raises `ValueError`. |
| `a, *rest = t` | `rest` is a `list` of the other items |
| `a, b = b, a` | Swap: pack on the right, unpack on the left |
| `for k, v in pairs` | Unpack each item in a loop |

```pycon
>>> t = 1, 2, 3
>>> a, *rest = t
>>> a, rest
(1, [2, 3])
>>> x, y = t
Traceback (most recent call last):
  ...
ValueError: too many values to unpack (expected 2, got 3)
```

**Watch out:** For more forms, see [tuple unpacking](/syntax/assignment#tuple-unpacking), [starred unpacking](/syntax/assignment#starred), and [swap](/syntax/assignment#swap).

<DocLink href="https://docs.python.org/3.15/tutorial/datastructures.html#tut-tuples" />

## Operations (`+`, `*`, `in`, `len()`, comparison, slicing) {#operations}

A `tuple` supports the common sequence operations. Each operation that changes a tuple returns a new tuple.

| Form | Meaning |
|---|---|
| `t1 + t2` | New tuple with the items of both |
| `t * n` | New tuple with the items repeated `n` times |
| `x in t`, `x not in t` | Membership. Takes time in proportion to the length. |
| `len(t)`, `min(t)`, `max(t)`, `sum(t)` | Standard functions |
| `t[i]`, `t[i:j:k]` | One item, or a new tuple. See [slicing](/syntax/indexing-and-slicing#slicing). |
| `t1 < t2`, `t1 == t2` | Compare item by item. A shorter tuple that matches the start is smaller. |
| `hash(t)` | Works only if all items are hashable |

```pycon
>>> (1, 2) + (3,), (0,) * 3, (1, 2) < (1, 3), (1, 2) < (1, 2, 0)
((1, 2, 3), (0, 0, 0), True, True)
>>> (1, 2) == [1, 2], 2 in (1, 2), len(())
(False, True, 0)
>>> hash((1, [2]))
Traceback (most recent call last):
  ...
TypeError: unhashable type: 'list'
```

**Watch out:** A tuple is hashable only when each item is hashable. So you can use `(1, 2)` as a `dict` key, but not `(1, [2])`.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#typesseq-immutable" />

## Immutability (`t[0] = x`, mutable items) {#immutability}

A tuple holds references. You cannot change which objects it holds. A mutable item can still change.

| Form | Meaning |
|---|---|
| `t[i] = x` | `TypeError`: no item assignment |
| `del t[i]` | `TypeError`: no item deletion |
| `t[i].append(x)` | Allowed if `t[i]` is a list. The tuple changes in value. |
| `t[i] += x` | For a list item, the list changes, then `TypeError` is raised |
| `t += (x,)` | Not in place. It makes a new tuple and rebinds `t`. |

```pycon
>>> t = ([1], 2)
>>> t[0].append(5)
>>> t
([1, 5], 2)
>>> t[0] += [6]
Traceback (most recent call last):
  ...
TypeError: 'tuple' object does not support item assignment
>>> t
([1, 5, 6], 2)
```

**Watch out:** The failed `t[0] += [6]` still extended the list. Avoid a mutable item in a tuple that you use as a key.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#typesseq-immutable" />
