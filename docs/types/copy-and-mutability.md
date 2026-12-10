---
title: 'Copy and mutability'
---

# Copy and mutability

A mutable object changes in place. An immutable object never changes. Assignment copies a reference, not the object. Know which types change, so that you know when a copy is needed.

## Mutable and immutable types (mutable, immutable, hashable) {#mutability}

Which built-in types change in place. Immutable types with immutable content are hashable.

| Form | Meaning |
|---|---|
| `list`, `dict`, `set`, `bytearray` | Mutable; not hashable |
| `int`, `float`, `complex`, `bool`, `str`, `bytes`, `range`, `None` | Immutable; hashable |
| `tuple`, `frozenset` | Immutable; hashable only when every item is hashable |
| `frozendict` | Immutable; hashable only when every value is hashable <SinceBadge v="3.15" /> |
| `memoryview` | A view of a buffer; it can change the buffer when that buffer is writable |
| Instances of your own classes | Mutable by default; hashable by identity unless the class defines `__eq__()` |

```pycon
>>> hash((1, 2)) == hash((1, 2))
True
>>> hash(([1], 2))
Traceback (most recent call last):
  ...
TypeError: unhashable type: 'list'
```

**Watch out:** An immutable container can hold a mutable item. The tuple stays the same, but the list inside it can change.

<DocLink href="https://docs.python.org/3.15/reference/datamodel.html#objects" />

## Aliasing (`b = a`, same object) {#aliasing}

Two names that refer to one object. A change through one name shows through the other.

| Form | Meaning |
|---|---|
| `b = a` | `b` refers to the same object as `a`; no copy |
| `a is b` | True when both names refer to one object |
| `a == b` | True when the objects have equal values |
| `f(a)` | The function gets a reference to the same object |

```pycon
>>> a = [1, 2]
>>> b = a
>>> b.append(3)
>>> a, a is b
([1, 2, 3], True)
>>> c = a.copy()
>>> c is a, c == a
(False, True)
```

**Watch out:** Rebinding a name (`b = [9]`) does not change the other name. Only a change in place does.

<DocLink href="https://docs.python.org/3.15/reference/datamodel.html#objects" />

## Shallow copy (`x.copy()`, `list(x)`, `x[:]`, `copy.copy()`) {#shallow-copy}

A shallow copy makes a new outer container. The items inside are the same objects.

| Form | Meaning |
|---|---|
| `x.copy()` | Method on `list`, `dict`, `set`, `bytearray` (and `frozenset`, `frozendict`) |
| `list(x)`, `dict(x)`, `set(x)` | The constructor builds a new container from the old one |
| `x[:]` | Full slice of a sequence; a list gives a new list |
| `copy.copy(x)` | Works for most objects; returns a copy of the same type |
| `{**d}`, `[*x]` | Unpacking in a display makes a new container |

```pycon
>>> import copy
>>> x = [[1], [2]]
>>> forms = [x.copy(), list(x), x[:], copy.copy(x)]
>>> [f is x for f in forms], [f[0] is x[0] for f in forms]
([False, False, False, False], [True, True, True, True])
>>> t = (1, 2)
>>> t[:] is t, tuple(t) is t, copy.copy(t) is t
(True, True, True)
```

**Watch out:** Immutable types return the same object for a copy. Nested mutable items stay shared in a shallow copy.

<DocLink href="https://docs.python.org/3.15/library/copy.html#copy.copy" />

## Deep copy (`copy.deepcopy()`) {#deep-copy}

A deep copy copies the container and, recursively, the objects inside it. It also handles reference cycles.

| Form | Meaning |
|---|---|
| `copy.deepcopy(x, memo=None)` | New object with copies of all nested objects |

```pycon
>>> import copy
>>> x = [[1], [2]]
>>> y = copy.deepcopy(x)
>>> y[0].append(9)
>>> x, y
([[1], [2]], [[1, 9], [2]])
```

**Watch out:** Deep copy can be slow and can fail on objects such as open files. See the official page for `__deepcopy__()` and `memo`.

<DocLink href="https://docs.python.org/3.15/library/copy.html#copy.deepcopy" />

## Copy with changes (`copy.replace()`) {#replace}

Makes a copy of an object, with some fields changed. The object must support `__replace__()`.

| Form | Meaning |
|---|---|
| `copy.replace(obj, /, **changes)` | New object of the same type, with the named fields replaced |
| `obj.__replace__(**changes)` | The special method that `copy.replace()` calls |

```pycon
>>> import copy, dataclasses
>>> @dataclasses.dataclass
... class Point:
...     x: int
...     y: int
>>> copy.replace(Point(1, 2), y=9)
Point(x=1, y=9)
>>> copy.replace([1, 2])
Traceback (most recent call last):
  ...
TypeError: replace() does not support list objects
```

**Watch out:** Supported types include dataclasses, named tuples, and several `datetime` types. `list` and `dict` do not support it.

<SinceBadge v="3.13" />

<DocLink href="https://docs.python.org/3.15/library/copy.html#copy.replace" />

## Mutable default arguments (`def f(x=[])`) {#mutable-defaults}

A default value is built once, when `def` runs. Calls that omit the argument share that one object.

| Form | Meaning |
|---|---|
| `def f(x=[])` | One shared list for every call without `x`; usually a bug |
| `def f(x=None)` | Safe pattern: test `if x is None: x = []` inside the body |

```pycon
>>> def bad(x=[]):
...     x.append(1)
...     return x
>>> bad(), bad()
([1, 1], [1, 1])
>>> def good(x=None):
...     if x is None:
...         x = []
...     x.append(1)
...     return x
>>> good(), good()
([1], [1])
```

**Watch out:** The two results of `bad()` are the same list, so both show `[1, 1]`. See [mutable default problem](/syntax/functions-definition#mutable-default).

<DocLink href="https://docs.python.org/3.15/tutorial/controlflow.html#tut-defaultargs" />

## Augmented assignment (`+=` on list and tuple) {#augmented}

The operator `+=` changes a list in place. On a tuple, it builds a new tuple and rebinds the name.

| Form | Meaning |
|---|---|
| `lst += it` | Calls `list.extend()`; the same list object; other names see the change |
| `tup += other` | New tuple; the old tuple stays the same |
| `lst = lst + other` | New list; other names do not see the change |
| `t[i] += x` with a list in `t` | The list changes, then the item store fails with `TypeError` |

```pycon
>>> a = [1, 2]; b = a; b += [3]; a
[1, 2, 3]
>>> p = (1, 2); q = p; q += (3,); p, q
((1, 2), (1, 2, 3))
>>> t = ([1], 2)
>>> t[0] += [3]
Traceback (most recent call last):
  ...
TypeError: 'tuple' object does not support item assignment
>>> t
([1, 3], 2)
```

**Watch out:** The failed `t[0] += [3]` still changed the list inside `t`. Use `t[0].extend([3])` to avoid the error.

<DocLink href="https://docs.python.org/3.15/reference/simple_stmts.html#augassign" />
