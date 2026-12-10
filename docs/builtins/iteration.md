---
title: Iteration
---

# Iteration

Built-in functions that create, combine, filter, order, and test iterables. Most of them return a lazy iterator.

## `iter()` {#iter}

Returns an iterator for an iterable, or an iterator that calls a function until a sentinel value.

| Form | Meaning |
|---|---|
| `iter(iterable)` | Iterator from `iterable.__iter__()`, or from `__getitem__()` with indexes from 0 |
| `iter(callable, sentinel)` | Call `callable()` with no arguments. Stop when the result equals `sentinel`. |

```pycon
>>> it = iter([10, 20])
>>> next(it), next(it)
(10, 20)
>>> import io
>>> f = io.StringIO('a\nb\n')
>>> list(iter(f.readline, ''))
['a\n', 'b\n']
>>> iter(5)
Traceback (most recent call last):
  ...
TypeError: 'int' object is not iterable
```

**Watch out:** The sentinel is not part of the output. An iterator is also an iterable: `iter(it)` returns `it`.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#iter" />

## `next()` {#next}

Returns the next item from an iterator. Can return a default value when the iterator ends.

| Form | Meaning |
|---|---|
| `next(iterator)` | Next item. Raises `StopIteration` at the end. |
| `next(iterator, default)` | Return `default` at the end |

```pycon
>>> it = iter('ab')
>>> next(it), next(it), next(it, 'end')
('a', 'b', 'end')
>>> next(it)
Traceback (most recent call last):
  ...
StopIteration
>>> next(x for x in [1, 5, 8] if x > 3)
5
```

**Watch out:** `next()` needs an iterator. A list raises `TypeError`: call `iter()` first.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#next" />

## `aiter()` {#aiter}

Returns an asynchronous iterator for an asynchronous iterable. This is the async form of `iter()`.

| Form | Meaning |
|---|---|
| `aiter(async_iterable)` | Calls `__aiter__()` on the object <SinceBadge v="3.10" /> |

```python
import asyncio

async def numbers():
    yield 1
    yield 2

async def main():
    it = aiter(numbers())
    print(await anext(it), await anext(it))

asyncio.run(main())
```

**Watch out:** `aiter()` has no two-argument form. Use it inside a coroutine, with `await anext()` or `async for`.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#aiter" />

## `anext()` {#anext}

Returns an awaitable that gives the next item of an asynchronous iterator, with an optional default.

| Form | Meaning |
|---|---|
| `anext(async_iterator)` | Awaitable. Raises `StopAsyncIteration` at the end. <SinceBadge v="3.10" /> |
| `anext(async_iterator, default)` | Awaitable that gives `default` at the end |

```python
import asyncio

async def numbers():
    yield 1

async def main():
    it = aiter(numbers())
    print(await anext(it), await anext(it, 'done'))

asyncio.run(main())
```

**Watch out:** `anext()` does not give the item itself. You must `await` its result.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#anext" />

## `enumerate()` {#enumerate}

Pairs each item of an iterable with a counter. Returns an iterator of `(index, item)` tuples.

| Form | Meaning |
|---|---|
| `enumerate(iterable)` | Count from 0 |
| `enumerate(iterable, start=n)` | Count from `n` |

```pycon
>>> list(enumerate('abc'))
[(0, 'a'), (1, 'b'), (2, 'c')]
>>> list(enumerate('abc', start=1))
[(1, 'a'), (2, 'b'), (3, 'c')]
>>> for i, name in enumerate(['x', 'y']):
...     print(i, name)
0 x
1 y
```

**Watch out:** `start` changes only the counter. It does not skip items.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#enumerate" />

## `zip()` {#zip}

Combines several iterables item by item. Returns an iterator of tuples. Stops at the shortest input.

| Form | Meaning |
|---|---|
| `zip(*iterables)` | Tuples of the 1st items, the 2nd items, and so on |
| `zip(*iterables, strict=True)` | Raise `ValueError` if the lengths differ <SinceBadge v="3.10" /> |
| `zip()` | Empty iterator |
| `zip(*pairs)` | Transpose: swap rows and columns |

```pycon
>>> list(zip([1, 2, 3], 'ab'))
[(1, 'a'), (2, 'b')]
>>> list(zip(*[(1, 'a'), (2, 'b')]))
[(1, 2), ('a', 'b')]
>>> list(zip([1, 2], 'a', strict=True))
Traceback (most recent call last):
  ...
ValueError: zip() argument 2 is shorter than argument 1
```

**Watch out:** Without `strict=True`, `zip()` drops extra items without a warning. Use `itertools.zip_longest` to keep them.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#zip" />

## `map()` {#map}

Applies a function to each item of one or more iterables. Returns a lazy iterator of the results.

| Form | Meaning |
|---|---|
| `map(function, iterable)` | `function(item)` for each item |
| `map(function, iterable, *iterables)` | Call `function` with one item from each. Stops at the shortest. |
| `map(function, iterable, *iterables, strict=True)` | Raise `ValueError` if the lengths differ <SinceBadge v="3.14" /> |

```pycon
>>> list(map(str.upper, 'ab'))
['A', 'B']
>>> list(map(pow, [2, 3], [3, 2]))
[8, 9]
>>> list(map(pow, [2, 3], [3], strict=True))
Traceback (most recent call last):
  ...
ValueError: map() argument 2 is shorter than argument 1
```

**Watch out:** `map()` is lazy. The function runs when you read the items. A list comprehension is often clearer.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#map" />

## `filter()` {#filter}

Keeps the items of an iterable for which a function returns a true value. Returns a lazy iterator.

| Form | Meaning |
|---|---|
| `filter(function, iterable)` | Items where `function(item)` is true |
| `filter(None, iterable)` | Items that are true themselves |

```pycon
>>> list(filter(str.isdigit, 'a1b2'))
['1', '2']
>>> list(filter(None, [0, 1, '', None, 'a', []]))
[1, 'a']
>>> list(filter(lambda n: n % 2, range(6)))
[1, 3, 5]
```

**Watch out:** `filter(None, x)` also drops `0`, `''`, and empty containers, not only `None`.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#filter" />

## `reversed()` {#reversed}

Returns an iterator that gives the items of a sequence from last to first.

| Form | Meaning |
|---|---|
| `reversed(seq)` | Iterator over a sequence (has `__len__()` and `__getitem__()`) |
| `reversed(obj)` | Uses `obj.__reversed__()` if it exists |

```pycon
>>> list(reversed([1, 2, 3])), list(reversed(range(3)))
([3, 2, 1], [2, 1, 0])
>>> ''.join(reversed('abc'))
'cba'
>>> reversed({1, 2})
Traceback (most recent call last):
  ...
TypeError: 'set' object is not reversible
```

**Watch out:** `reversed()` does not change the original object. It does not accept a generator. A `dict` is reversible since 3.8.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#reversed" />

## `sorted()` {#sorted}

Returns a new sorted list from the items of an iterable. The original is not changed.

| Form | Meaning |
|---|---|
| `sorted(iterable)` | New list in ascending order |
| `sorted(iterable, key=func)` | Sort by `func(item)` |
| `sorted(iterable, reverse=True)` | Descending order |
| `sorted(iterable, *, key=None, reverse=False)` | Full signature. `key` and `reverse` are keyword-only. |

```pycon
>>> sorted('bca'), sorted([3, 1, 2], reverse=True)
(['a', 'b', 'c'], [3, 2, 1])
>>> sorted(['bb', 'a', 'cc'], key=len)
['a', 'bb', 'cc']
>>> sorted([('b', 1), ('a', 1), ('c', 0)], key=lambda t: t[1])
[('c', 0), ('b', 1), ('a', 1)]
```

**Watch out:** The sort is stable: equal items keep their order, also with `reverse=True`. Mixed types such as `int` and `str` raise `TypeError`.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#sorted" />

## `all()` {#all}

Tests whether every item of an iterable is true. Stops at the first false item.

| Form | Meaning |
|---|---|
| `all(iterable)` | `True` if all items are true, or if the iterable is empty |

```pycon
>>> all([1, 'a', [0]]), all([1, 0, 2]), all([])
(True, False, True)
>>> all(n > 0 for n in [3, 1, 2])
True
```

**Watch out:** `all([])` is `True`. A test for "not empty and all true" needs a separate check.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#all" />

## `any()` {#any}

Tests whether at least one item of an iterable is true. Stops at the first true item.

| Form | Meaning |
|---|---|
| `any(iterable)` | `True` if some item is true. `False` if the iterable is empty. |

```pycon
>>> any([0, '', 3]), any([0, '']), any([])
(True, False, False)
>>> any(c.isdigit() for c in 'abc1')
True
```

**Watch out:** Pass a generator expression, not a list, to stop early and save memory.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#any" />

## `len()` {#len}

Returns the number of items in a container, or the length of a sequence.

| Form | Meaning |
|---|---|
| `len(s)` | Calls `s.__len__()`. Works on `str`, `bytes`, `list`, `tuple`, `range`, `dict`, `set`. |

```pycon
>>> len('héllo'), len([1, 2]), len({'a': 1}), len(range(5))
(5, 2, 1, 5)
>>> len(5)
Traceback (most recent call last):
  ...
TypeError: object of type 'int' has no len()
```

**Watch out:** A `str` length counts code points, not bytes. A generator has no length: use `sum(1 for _ in g)`.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#len" />
