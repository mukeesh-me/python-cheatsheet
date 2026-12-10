---
title: Indexing and slicing
---

# Indexing and slicing

Square brackets pick one item, or a range of items, from a sequence or another container.

## Indexing (`s[i]`, negative index) {#indexing}

Gets one item by position. Counting starts at 0. Negative numbers count from the end.

| Form | Meaning |
|---|---|
| `s[0]` | First item |
| `s[i]` | Item at position `i` |
| `s[-1]` | Last item |
| `s[-n]` | The `n`th item from the end |
| `s[len(s) - 1]` | The last item, written without a negative index |
| `d[key]` | For a mapping, the value for `key` |
| `s[i] = v` | Replace item `i`. Needs a mutable object. |
| `del s[i]` | Remove item `i` |

```pycon
>>> s = 'python'
>>> s[0], s[-1], s[-2]
('p', 'n', 'o')
>>> a = [10, 20, 30]
>>> a[1] = 99
>>> a
[10, 99, 30]
```

**Watch out:** An index outside the range raises `IndexError`. The index must be an `int`, or an object with `__index__()`. A `float` raises `TypeError`.

<DocLink href="https://docs.python.org/3.15/reference/expressions.html#subscriptions" />

## Slicing (`s[start:stop:step]`, slice) {#slicing}

Gets a slice: a part of a sequence, as a new object. The slice excludes `stop`.

| Form | Meaning |
|---|---|
| `s[i:j]` | Items from index `i` to `j - 1` |
| `s[i:]` | From index `i` to the end |
| `s[:j]` | From the start to index `j - 1` |
| `s[:]` | A slice of all items: a shallow copy |
| `s[i:j:k]` | Every `k`th item from `i` to `j - 1` |
| `s[::k]` | Every `k`th item of the whole sequence |
| `s[::-1]` | All items in reverse order |
| `s[i:j:-1]` | Reverse step: `i` must be larger than `j` |
| `s[-3:]` | The last three items |
| `s[:-1]` | All items except the last |

```pycon
>>> s = 'python'
>>> s[1:4], s[:2], s[4:], s[::2]
('yth', 'py', 'on', 'pto')
>>> s[-3:], s[:-1], s[::-1]
('hon', 'pytho', 'nohtyp')
>>> s[5:1:-2], s[10:], s[-100:2]
('nh', '', 'py')
```

**Watch out:** A slice never raises `IndexError`. It clips out-of-range numbers. A step of `0` raises `ValueError`.

<DocLink href="https://docs.python.org/3.15/reference/expressions.html#slicings" />

## Multi-dimensional subscripts (`a[1, 2]`, `a[1:2, ::3]`, `a[*idx]`) {#multi-subscript}

A comma in the brackets passes one tuple to `__getitem__()`. Libraries such as NumPy use this.

| Form | Meaning |
|---|---|
| `a[1, 2]` | The key is the tuple `(1, 2)` |
| `a[1:2, ::3]` | The key is a tuple of two `slice` objects |
| `a[..., 0]` | `Ellipsis` inside a tuple key |
| `a[1,]` | A tuple with one item: `(1,)` |
| `a[()]` | The empty tuple as key |
| `a[*idx]` | Unpack `idx` into the key tuple <SinceBadge v="3.11" /> |
| `a[*idx, 0]` | Star unpacking mixed with other items <SinceBadge v="3.11" /> |
| `a[i := 1]` | An assignment expression as an index <SinceBadge v="3.10" /> |

```pycon
>>> class Show:
...     def __getitem__(self, key): return key
>>> a = Show()
>>> a[1, 2], a[1:2, ::3], a[..., 0]
((1, 2), (slice(1, 2, None), slice(None, None, 3)), (Ellipsis, 0))
>>> idx = (1, 2)
>>> a[*idx], a[*idx, 3], a[1,], a[()]
((1, 2), (1, 2, 3), (1,), ())
```

**Watch out:** Built-in sequences reject a tuple key with `TypeError`. A `dict` accepts it as a normal key.

<DocLink href="https://docs.python.org/3.15/reference/expressions.html#subscriptions" />

## Slice assignment (`s[i:j] = iterable`) {#slice-assignment}

Replaces a range of a mutable sequence with the items of an iterable.

| Form | Meaning |
|---|---|
| `s[i:j] = it` | Replace the range. `it` can have any length. |
| `s[i:i] = it` | Insert `it` before index `i` |
| `s[i:j] = []` | Delete the range |
| `s[:] = it` | Replace all items. The list object stays the same. |
| `s[::k] = it` | Extended slice: `it` must have the same length as the slice |
| `s[i:] = it` | Replace from `i` to the end |

```pycon
>>> a = list(range(6))
>>> a[1:3] = ['x']; a
[0, 'x', 3, 4, 5]
>>> a[1:1] = [7, 8]; a
[0, 7, 8, 'x', 3, 4, 5]
>>> b = [0] * 4
>>> b[::2] = [1, 2]; b
[1, 0, 2, 0]
```

**Watch out:** An extended slice with the wrong number of items raises `ValueError`. `tuple` and `str` do not support slice assignment.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#typesseq-mutable" />

## Slice deletion (`del s[i:j]`) {#slice-deletion}

Removes a range of items from a mutable sequence.

| Form | Meaning |
|---|---|
| `del s[i:j]` | Remove items `i` to `j - 1` |
| `del s[i:]` | Remove from `i` to the end |
| `del s[::k]` | Remove every `k`th item |
| `del s[:]` | Remove all items. The same as `s.clear()`. |
| `del s[i]` | Remove one item |

```pycon
>>> a = list(range(8))
>>> del a[:2]; a
[2, 3, 4, 5, 6, 7]
>>> del a[::2]; a
[3, 5, 7]
>>> del a[:]; a
[]
```

**Watch out:** `del a[i]` shifts later items left. Delete from the end first when you delete many indexes in a loop.

<DocLink href="https://docs.python.org/3.15/reference/simple_stmts.html#del" />

## Slice objects (`start`, `stop`, `step` attributes) {#slice-objects}

A `slice` object stores the three numbers of a slice. Python builds one for each `a[i:j:k]`.

| Form | Meaning |
|---|---|
| `slice(j)` | The same as `[:j]` |
| `slice(i, j)` | The same as `[i:j]` |
| `slice(i, j, k)` | The same as `[i:j:k]` |
| `slice(None, None, -1)` | The same as `[::-1]` |
| `s.start`, `s.stop`, `s.step` | The stored values. Missing ones are `None`. |
| `s.indices(n)` | Tuple `(start, stop, step)` made concrete for length `n` |
| `a[s]` | Use a slice object as a key |

```pycon
>>> first_two = slice(2)
>>> 'python'[first_two], [1, 2, 3][first_two]
('py', [1, 2])
>>> sl = slice(1, None, 2)
>>> sl, sl.start, sl.stop, sl.step
(slice(1, None, 2), 1, None, 2)
>>> slice(None, None, -1).indices(5)
(4, -1, -1)
```

**Watch out:** `slice(5)` sets `stop`, not `start`. Name slice objects to reuse the same cut on many sequences.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#slice" />
