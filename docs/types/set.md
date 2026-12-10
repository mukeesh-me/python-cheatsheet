---
title: 'set and frozenset'
---

# set and frozenset

A `set` is a mutable, unordered collection of unique, hashable items. A `frozenset` is the immutable, hashable form. The rows for `set.name` also cover `frozenset.name`. Both types have `copy`, `difference`, `intersection`, `isdisjoint`, `issubset`, `issuperset`, `symmetric_difference`, and `union`. Only `set` has the methods that change it.

## Create sets (`set()`, `{a, b}`, `frozenset()`) {#create}

Forms that make a set. An empty `{}` is a dict, so use `set()` for an empty set.

| Form | Meaning |
|---|---|
| `set()` | New empty set |
| `set(iterable)` | New set with the unique items of the iterable |
| `{a, b}` | Set display; see [set display](/syntax/comprehensions#set-display) |
| `{expr for x in it}` | Set comprehension; see [set comprehension](/syntax/comprehensions#setcomp) |
| `frozenset()`, `frozenset(iterable)` | New immutable set |

```pycon
>>> type({}).__name__, type(set()).__name__
('dict', 'set')
>>> set([3, 1, 3, 2]), {i % 3 for i in range(10)}
({1, 2, 3}, {0, 1, 2})
>>> frozenset([1, 2])
frozenset({1, 2})
>>> {[1, 2]}
Traceback (most recent call last):
  ...
TypeError: cannot use 'list' as a set element (unhashable type: 'list')
```

**Watch out:** Items must be hashable: no lists, dicts, or sets. Use a `tuple` or a `frozenset` instead. Equal numbers collapse: `{1, 1.0, True}` has one item.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#types-set" />

## Add and remove (`set.add()`, `set.discard()`, `set.remove()`, `set.pop()`, `set.clear()`) {#modify}

Methods that change a set in place. A `frozenset` does not have them.

| Form | Meaning |
|---|---|
| `set.add(object, /)` | Add one item; no effect when it is already there |
| `set.discard(object, /)` | Remove the item if present; no error when missing |
| `set.remove(object, /)` | Remove the item; raises `KeyError` when missing |
| `set.pop()` | Remove and return an arbitrary item; raises `KeyError` on an empty set |
| `set.clear()` | Remove all items |

```pycon
>>> s = {1, 2}
>>> s.add(3); s.add(3); s.discard(9)
>>> sorted(s)
[1, 2, 3]
>>> s.remove(1); s.pop() in {2, 3}
True
>>> s.clear(); s.remove(1)
Traceback (most recent call last):
  ...
KeyError: 1
```

**Watch out:** `set.pop()` gives no order guarantee. Use `sorted()` or `min()` when you need a fixed choice.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#set.add" />

## Combine (`set.union()`, `set.intersection()`, `set.difference()`, `set.symmetric_difference()`) {#combine}

Methods that return a new set. The union, intersection, and difference methods take any number of iterables.

| Form | Meaning |
|---|---|
| `set.union(*others)` | Items in this set or in any of the others |
| `set.intersection(*others)` | Items in this set and in all of the others |
| `set.difference(*others)` | Items in this set and in none of the others |
| `set.symmetric_difference(other, /)` | Items in exactly one of the two |
| `set.copy()` | New set with the same items (shallow copy); `frozenset.copy()` returns the same object |

```pycon
>>> a = {1, 2, 3}
>>> a.union([3, 4], [9]), a.intersection([2, 3, 4])
({1, 2, 3, 4, 9}, {2, 3})
>>> a.difference([1]), a.symmetric_difference([3, 4])
({2, 3}, {1, 2, 4})
>>> a.intersection(), a.copy() is a
({1, 2, 3}, False)
```

**Watch out:** A `frozenset` method returns a `frozenset`. A `set` method returns a `set`.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#set.union" />

## Update in place (`set.update()`, `set.intersection_update()`, `set.difference_update()`, `set.symmetric_difference_update()`) {#update}

Methods that change the set itself. They return `None`. Only `set` has them.

| Form | Meaning |
|---|---|
| `set.update(*others)` | Add all items of the iterables |
| `set.intersection_update(*others)` | Keep only items found in all of the iterables |
| `set.difference_update(*others)` | Remove items found in any of the iterables |
| `set.symmetric_difference_update(other, /)` | Keep items that are in exactly one of the two |

```pycon
>>> s = {1, 2}
>>> s.update([5], [6]); s.intersection_update([1, 5, 6])
>>> s.difference_update([6]); s.symmetric_difference_update([1, 8])
>>> sorted(s)
[5, 8]
```

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#set.update" />

## Compare (`set.issubset()`, `set.issuperset()`, `set.isdisjoint()`) {#compare}

Methods that test a relation. They return a `bool` and take any iterable.

| Form | Meaning |
|---|---|
| `set.issubset(other, /)` | True when every item of this set is in `other`; same as `s <= other` for sets |
| `set.issuperset(other, /)` | True when this set contains every item of `other`; same as `s >= other` |
| `set.isdisjoint(other, /)` | True when the two share no item |
| `s == t`, `s != t` | Same items; a `set` equals a `frozenset` with the same items |

```pycon
>>> s = {1, 2}
>>> s.issubset([1, 2, 3]), s.issuperset([1]), s.isdisjoint([7, 8])
(True, True, True)
>>> s == frozenset({1, 2}), {1} == {2}
(True, False)
```

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#set.issubset" />

## Set operators (`|`, `&`, `-`, `^`, `<=`, `<`, `>=`, `>`) {#operators}

Operators for set algebra and comparison. Both operands must be sets. See also [set and dict operators](/syntax/operators#set-dict-operators).

| Form | Meaning |
|---|---|
| `s \| t`, `s \|= t` | Union; in-place form updates `s` |
| `s & t`, `s &= t` | Intersection; in-place form updates `s` |
| `s - t`, `s -= t` | Difference; in-place form updates `s` |
| `s ^ t`, `s ^= t` | Symmetric difference; in-place form updates `s` |
| `s <= t`, `s < t` | Subset; proper subset (subset and not equal) |
| `s >= t`, `s > t` | Superset; proper superset |
| `len(s)`, `x in s` | Number of items; membership test, O(1) on average (CPython detail) |

```pycon
>>> a, b = {1, 2, 3}, {3, 4}
>>> a | b, a & b, a - b, a ^ b
({1, 2, 3, 4}, {3}, {1, 2}, {1, 2, 4})
>>> {1} < {1, 2}, {1, 2} <= {1, 2}, {1, 2} < {1, 2}
(True, True, False)
>>> a |= {9}; a -= {1}; sorted(a)
[2, 3, 9]
>>> a | [1]
Traceback (most recent call last):
  ...
TypeError: unsupported operand type(s) for |: 'set' and 'list'
```

**Watch out:** Methods accept any iterable; operators accept only sets. With mixed types, the result type follows the left operand: `set & frozenset` is a `set`.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#types-set" />

## frozenset (`frozenset`, immutable set) {#frozenset}

An immutable, hashable set. Use it as a dict key or as an item of another set.

| Form | Meaning |
|---|---|
| `frozenset(iterable=(), /)` | New frozenset; `frozenset()` is empty |
| `hash(fs)` | Same hash for equal frozensets, in any item order |
| Methods and operators that do not change the set | Same as `set`; they return a `frozenset` |
| `add`, `update`, `pop`, `remove`, `discard`, `clear`, and the `_update` methods | Not available |

```pycon
>>> fs = frozenset([1, 2])
>>> {fs: 'key'}[frozenset([2, 1])]
'key'
>>> {fs, frozenset([2, 1])}
{frozenset({1, 2})}
>>> fs | {3}
frozenset({1, 2, 3})
>>> fs.add(3)
Traceback (most recent call last):
  ...
AttributeError: 'frozenset' object has no attribute 'add'. Did you mean to use a 'set' object?
```

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#frozenset" />
