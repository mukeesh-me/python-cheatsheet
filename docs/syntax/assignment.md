---
title: Assignment
---

# Assignment

An assignment binds a name, attribute, item, or slice to a value. It does not copy the value.

## Simple assignment (`=`) {#simple}

Binds one target to the value of the expression on the right.

| Form | Meaning |
|---|---|
| `name = expr` | Binds the name to the value |
| `name = yield expr` | Binds the value that a generator receives |
| `name = a, b` | The right side is one tuple `(a, b)` |

```pycon
>>> x = 10
>>> y = x
>>> y is x
True
>>> t = 1, 2
>>> t
(1, 2)
```

**Watch out:** `=` binds a second name to the same object. Use `copy.copy()` or a slice for a copy.

<DocLink href="https://docs.python.org/3.15/reference/simple_stmts.html#assignment" />

## Chained assignment (multiple targets, `a = b = value`) {#chained}

Binds several targets to the same value. Python evaluates the value once.

| Form | Meaning |
|---|---|
| `a = b = 0` | Both names refer to the same object |
| `a = b, c = 1, 2` | Targets can differ: `a` gets the tuple, `b` and `c` unpack it |
| `x = d[k] = obj.attr = v` | Any targets, assigned from left to right |

```pycon
>>> a = b = []
>>> a.append(1)
>>> b
[1]
>>> t = x, y = 1, 2
>>> t, x, y
((1, 2), 1, 2)
```

**Watch out:** `a = b = []` makes one list, not two. Use `a, b = [], []` for two lists.

<DocLink href="https://docs.python.org/3.15/reference/simple_stmts.html#assignment" />

## Tuple unpacking (`a, b = ...`) {#tuple-unpacking}

Assigns each item of an iterable to one target, from left to right.

| Form | Meaning |
|---|---|
| `a, b = 1, 2` | Two targets, two values |
| `(a, b) = (1, 2)` | The same, with parentheses |
| `a, = [1]` | One target: note the trailing comma |
| `a, b = 'xy'` | Any iterable works on the right side |
| `a, b = d.items()` | Unpacks any iterable, if the length matches |

```pycon
>>> a, b = 1, 2
>>> a, b
(1, 2)
>>> first, = ['only']
>>> first
'only'
>>> x, y = 'xy'
>>> y
'y'
```

**Watch out:** The number of targets must equal the number of items. If not, Python raises `ValueError`.

<DocLink href="https://docs.python.org/3.15/reference/simple_stmts.html#assignment" />

## List unpacking (`[a, b] = ...`) {#list-unpacking}

The same as tuple unpacking, with the targets in square brackets.

| Form | Meaning |
|---|---|
| `[a, b] = 1, 2` | Square brackets around the targets |
| `[a] = [1]` | One target, no trailing comma needed |
| `[a, *rest] = items` | Can include one starred target |

```pycon
>>> [a, b] = (1, 2)
>>> a, b
(1, 2)
>>> [only] = ['x']
>>> only
'x'
```

**Watch out:** The targets do not create a list. The brackets only group the targets.

<DocLink href="https://docs.python.org/3.15/reference/simple_stmts.html#assignment" />

## Starred unpacking (extended unpacking, `*rest`) {#starred}

One starred target collects all items that the other targets do not take, as a list.

| Form | Meaning |
|---|---|
| `first, *rest = items` | First item, then a list of the rest |
| `*init, last = items` | A list of all items except the last, then the last item |
| `a, *mid, b = items` | First, middle list, last |
| `*all_items, = items` | A list of all items (trailing comma needed) |
| `a, *_ = items` | Ignore the rest by convention |

```pycon
>>> first, *rest = [1, 2, 3, 4]
>>> first, rest
(1, [2, 3, 4])
>>> a, *mid, b = 'abcde'
>>> a, mid, b
('a', ['b', 'c', 'd'], 'e')
>>> a, *mid, b = [1, 2]
>>> mid
[]
```

**Watch out:** Only one starred target is allowed in each target list. `*a = items` alone is a `SyntaxError`; write `*a, = items`.

<DocLink href="https://docs.python.org/3.15/reference/simple_stmts.html#assignment" />

## Nested unpacking {#nested}

A target list can contain other target lists, to unpack nested structures.

| Form | Meaning |
|---|---|
| `(a, b), c = (1, 2), 3` | Nested tuple targets |
| `a, (b, c) = 1, [2, 3]` | The inner value can be any iterable |
| `a, (b, *c) = 1, 'xyz'` | A starred target inside a nested target |
| `for i, (k, v) in enumerate(d.items()):` | The same rules in a `for` target |

```pycon
>>> (a, b), c = (1, 2), 3
>>> a, b, c
(1, 2, 3)
>>> name, (x, *rest) = 'p', [1, 2, 3]
>>> x, rest
(1, [2, 3])
```

<DocLink href="https://docs.python.org/3.15/reference/simple_stmts.html#assignment" />

## Swap (`a, b = b, a`) {#swap}

Swaps values without a temporary variable. Python evaluates the right side first.

| Form | Meaning |
|---|---|
| `a, b = b, a` | Swap two names |
| `a, b, c = c, a, b` | Rotate three names |
| `x[i], x[j] = x[j], x[i]` | Swap two items in a list |

```pycon
>>> a, b = 1, 2
>>> a, b = b, a
>>> a, b
(2, 1)
>>> x = [10, 20, 30]
>>> x[0], x[2] = x[2], x[0]
>>> x
[30, 20, 10]
```

**Watch out:** Python assigns the targets from left to right. In `i, x[i] = 1, 5`, `x[i]` uses the new `i`.

<DocLink href="https://docs.python.org/3.15/reference/simple_stmts.html#assignment" />

## Augmented assignment (`+=`, `-=`, and others) {#augmented}

Combines a binary operation and an assignment. A mutable object can change in place.

| Form | Meaning |
|---|---|
| `x += y` | Add |
| `x -= y` | Subtract |
| `x *= y` | Multiply |
| `x /= y` | True division |
| `x //= y` | Floor division |
| `x %= y` | Modulo |
| `x **= y` | Power |
| `x @= y` | Matrix multiplication |
| `x &= y` | Bitwise AND |
| `x \|= y` | Bitwise OR (also dict and set union) |
| `x ^= y` | Bitwise XOR |
| `x <<= y` | Left shift |
| `x >>= y` | Right shift |

```pycon
>>> a = [1]
>>> b = a
>>> a += [2]
>>> b
[1, 2]
>>> s = 'x'
>>> s *= 3
>>> s
'xxx'
```

**Watch out:** The target must be one name, attribute, or item. `a, b += 1, 2` is a `SyntaxError`. `x += 1` needs an existing `x`.

<DocLink href="https://docs.python.org/3.15/reference/simple_stmts.html#augassign" />

## Annotated assignment (`x: int = 0`) {#annotated}

Assigns a value and records a type annotation for the target.

| Form | Meaning |
|---|---|
| `name: type = value` | Annotation and value |
| `obj.attr: type = value` | Annotation on an attribute target |
| `d[key]: type = value` | Annotation on a subscript target |
| `(name): type = value` | Parentheses: the annotation is not stored for the name |

```pycon
>>> count: int = 0
>>> count
0
```

```pycon
>>> import annotationlib
>>> class Point:
...     x: float = 0.0
...     y: float = 0.0
>>> annotationlib.get_annotations(Point)
{'x': <class 'float'>, 'y': <class 'float'>}
```

**Watch out:** Python does not check the type. Only one target is allowed: `a, b: int = 1, 2` is a `SyntaxError`.

<DocLink href="https://docs.python.org/3.15/reference/simple_stmts.html#annassign" />

## Annotation without value (`x: int`) {#annotation-only}

Records an annotation but does not bind the name.

| Form | Meaning |
|---|---|
| `name: type` | Annotation only. The name stays unbound. |
| `obj.attr: type` | Python evaluates `obj`, but not the annotation |
| `class C:⏎    field: int` | Declares a field, for example for `dataclasses` |

```pycon
>>> x: int
>>> x
Traceback (most recent call last):
  ...
NameError: name 'x' is not defined
```

```python
from dataclasses import dataclass

@dataclass
class User:
    name: str
    age: int = 0
```

**Watch out:** Since Python 3.14, Python evaluates annotations only when code reads them. Use `annotationlib.get_annotations()` to read them.

<DocLink href="https://docs.python.org/3.15/reference/simple_stmts.html#annassign" />

## Attribute and subscript targets (`obj.attr = v`, `d[k] = v`) {#attribute-subscript}

Assigns to an attribute or an item of an object, instead of a name.

| Form | Meaning |
|---|---|
| `obj.attr = v` | Sets an attribute. Calls `__setattr__()`. |
| `seq[i] = v` | Replaces an item. Calls `__setitem__()`. |
| `d[key] = v` | Adds or replaces a dictionary item |
| `m[i, j] = v` | The key is the tuple `(i, j)` |

```pycon
>>> d = {}
>>> d['a'] = 1
>>> d[1, 2] = 'tuple key'
>>> d
{'a': 1, (1, 2): 'tuple key'}
>>> nums = [0, 0]
>>> nums[-1] = 9
>>> nums
[0, 9]
```

**Watch out:** A list index must already exist. `nums[5] = 1` on a short list raises `IndexError`; use `append()`.

<DocLink href="https://docs.python.org/3.15/reference/simple_stmts.html#assignment" />

## Slice assignment (`a[i:j] = iterable`) {#slice-assignment}

Replaces a slice of a mutable sequence with the items of an iterable.

| Form | Meaning |
|---|---|
| `a[i:j] = items` | Replace the slice. The length can change. |
| `a[i:i] = items` | Insert at index `i` |
| `a[i:j] = []` | Delete the slice (the same as `del a[i:j]`) |
| `a[:] = items` | Replace all contents, but keep the same list object |
| `a[len(a):] = items` | Append at the end |
| `a[i:j:k] = items` | Extended slice: `items` must have the same length as the slice |

```pycon
>>> a = [1, 2, 3, 4, 5]
>>> a[1:3] = ['x']
>>> a
[1, 'x', 4, 5]
>>> a[:0] = [0]
>>> a
[0, 1, 'x', 4, 5]
>>> a[::2] = 'ABC'
>>> a
['A', 1, 'B', 4, 'C']
```

**Watch out:** A step other than 1 needs an exact length match. If not, Python raises `ValueError`.

<DocLink href="https://docs.python.org/3.15/reference/simple_stmts.html#assignment" />
