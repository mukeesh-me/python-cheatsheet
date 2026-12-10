---
title: 'list'
---

# list

A `list` is a mutable sequence. It keeps items in order, allows duplicates, and can hold items of any type. Create one with `[a, b]`, `list(iterable)`, or a [list comprehension](/syntax/comprehensions#listcomp).

## Add items (`list.append()`, `list.extend()`, `list.insert()`) {#add}

Methods that add items to a list in place. They return `None`.

| Form | Meaning |
|---|---|
| `list.append(object, /)` | Add one item at the end |
| `list.extend(iterable, /)` | Add every item of the iterable at the end; same as `lst += iterable` |
| `list.insert(index, object, /)` | Insert before `index`; an index past the end appends |

```pycon
>>> a = [1, 2]
>>> a.append([3]); a.extend('ab'); a.insert(0, 0)
>>> a
[0, 1, 2, [3], 'a', 'b']
>>> a.insert(-1, 'x'); a.insert(99, 'end')
>>> a
[0, 1, 2, [3], 'a', 'x', 'b', 'end']
```

**Watch out:** `append(x)` adds `x` as one item. `extend(x)` adds each item of `x`.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#list.append" />

## Remove items (`list.pop()`, `list.remove()`, `list.clear()`) {#remove}

Methods that remove items in place. `pop()` returns the removed item.

| Form | Meaning |
|---|---|
| `list.pop(index=-1, /)` | Remove and return the item at `index`; default is the last item |
| `list.remove(value, /)` | Remove the first item equal to `value` |
| `list.clear()` | Remove all items; same as `del lst[:]` |

```pycon
>>> a = [5, 6, 7, 6]
>>> a.pop(), a.pop(0)
(6, 5)
>>> a.remove(6); a
[7]
>>> a.clear(); a
[]
>>> a.pop()
Traceback (most recent call last):
  ...
IndexError: pop from empty list
```

**Watch out:** `remove()` raises `ValueError` when the value is missing. `pop()` raises `IndexError` on an empty list or a bad index.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#list.pop" />

## Search and count (`list.index()`, `list.count()`) {#search}

Methods that find items by equality. Use `in` for a plain yes-or-no test.

| Form | Meaning |
|---|---|
| `list.index(value, start=0, stop=sys.maxsize, /)` | Position of the first item equal to `value` in `lst[start:stop]` |
| `list.count(value, /)` | Number of items equal to `value` |

```pycon
>>> a = [1, 2, 1, 3, 1]
>>> a.index(1), a.index(1, 1), a.count(1)
(0, 2, 3)
>>> 3 in a
True
>>> a.index(9)
Traceback (most recent call last):
  ...
ValueError: list.index(x): x not in list
```

**Watch out:** The match test is identity first, then `==`. So `[nan].count(nan)` is 1 for the same `nan` object.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#list.index" />

## Sort and reverse (`list.sort()`, `list.reverse()`) {#order}

Methods that reorder a list in place. Both return `None`. For a new list, use `sorted()` or `reversed()`.

| Form | Meaning |
|---|---|
| `list.sort(*, key=None, reverse=False)` | Sort in place, ascending with `<`; `key` maps each item to a sort key |
| `list.reverse()` | Reverse the item order in place |

```pycon
>>> pairs = [(2, 'b'), (1, 'z'), (2, 'a'), (1, 'y')]
>>> pairs.sort(key=lambda p: p[0])
>>> pairs
[(1, 'z'), (1, 'y'), (2, 'b'), (2, 'a')]
>>> pairs.sort(key=lambda p: p[0], reverse=True)
>>> pairs
[(2, 'b'), (2, 'a'), (1, 'z'), (1, 'y')]
>>> [3, 1, 2].sort() is None
True
```

**Watch out:** The sort is stable: equal keys keep their order, also with `reverse=True`. `x = x.sort()` sets `x` to `None`. Types that cannot be compared raise `TypeError`.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#list.sort" />

## Copy (`list.copy()`) {#copy}

Makes a new list with the same items. The copy is shallow.

| Form | Meaning |
|---|---|
| `list.copy()` | New list with the same item objects; same as `lst[:]` and `list(lst)` |

```pycon
>>> a = [[1], [2]]
>>> b = a.copy()
>>> b is a, b[0] is a[0]
(False, True)
>>> b[0].append(9); a
[[1, 9], [2]]
```

**Watch out:** A shallow copy shares the inner objects. See [Copy and mutability](/types/copy-and-mutability).

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#list.copy" />

## Common operations and cost {#operations}

Operators and built-in functions that work on every list. The cost table follows.

| Form | Meaning |
|---|---|
| `len(lst)` | Number of items |
| `x in lst`, `x not in lst` | Membership test with `==` |
| `lst[i]`, `lst[i] = x`, `del lst[i]` | Get, set, or delete one item; a negative `i` counts from the end |
| `lst[i:j:k]`, `lst[i:j] = it`, `del lst[i:j]` | Slice read, slice assignment, slice delete; see [slicing](/syntax/indexing-and-slicing) |
| `lst + other`, `lst * n` | New list from joining two lists, or repeating one |
| `lst += it`, `lst *= n` | Extend or repeat in place |
| `lst < other` | Compare item by item (lexicographic order); also `<=`, `>`, `>=`, `==` |
| `min(lst)`, `max(lst)`, `sum(lst)` | Smallest, largest, and total of the items |

| Operation | Cost (CPython detail) | Note |
|---|---|---|
| `lst[i]`, `lst[i] = x`, `len(lst)` | O(1) | |
| `lst.append(x)` | O(1) amortized | Occasional resize copies the item array |
| `lst.pop()` | O(1) | Last item |
| `lst.pop(0)`, `lst.insert(0, x)` | O(n) | All later items move; use `collections.deque` for a queue |
| `lst.insert(i, x)`, `del lst[i]`, `lst.pop(i)` | O(n) | Items after `i` move |
| `x in lst`, `lst.index(x)`, `lst.count(x)`, `lst.remove(x)` | O(n) | Linear scan |
| `lst[i:j]` | O(j - i) | Copies the slice |
| `lst.extend(it)` | O(k) | `k` = length of `it` |
| `lst.sort()` | O(n log n) | Timsort; O(n) for data that is already sorted |
| `lst.reverse()`, `lst.copy()` | O(n) | |

```pycon
>>> a = [1, 2, 3]
>>> a += [4]; a *= 2
>>> a
[1, 2, 3, 4, 1, 2, 3, 4]
>>> [1, 2] < [1, 3], [1, 2] < [1, 2, 0]
(True, True)
```

**Watch out:** CPython detail: a list is a resizable array of references, so the costs above are for CPython. `[[0]] * 2` repeats the same inner list, not two copies.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#typesseq-mutable" />
