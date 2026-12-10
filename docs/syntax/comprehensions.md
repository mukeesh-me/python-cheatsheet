---
title: 'Comprehensions and generator expressions'
---

# Comprehensions and generator expressions

Displays write a container item by item. Comprehensions and generator expressions build one from a loop.

## List display (`[a, b]`) {#list-display}

Builds a `list` from items written one by one.

| Form | Meaning |
|---|---|
| `[]` | Empty list |
| `[a]` | One item |
| `[a, b, c]` | Items in order |
| `[a, b,]` | A trailing comma is allowed |
| `[*it, a]` | Unpack an iterable into the list. See "Unpacking in displays". |
| `[(y := f(x)), y]` | Items can be assignment expressions, with parentheses |

```pycon
>>> [], [1], [1, 2,]
([], [1], [1, 2])
>>> [[0] * 2, [0] * 2]
[[0, 0], [0, 0]]
>>> list('ab')
['a', 'b']
```

**Watch out:** `[[0] * 2] * 3` repeats the same inner list three times. A change in one row changes all rows.

<DocLink href="https://docs.python.org/3.15/reference/expressions.html#lists" />

## Tuple display (`(a,)`, `a, b`) {#tuple-display}

Builds a `tuple`. The comma makes the tuple, not the parentheses.

| Form | Meaning |
|---|---|
| `()` | Empty tuple |
| `(a,)` or `a,` | One item. The comma is required. |
| `(a, b)` or `a, b` | Two items |
| `(a, b,)` | A trailing comma is allowed |
| `(*it, a)` | Unpack an iterable into the tuple |
| `tuple(it)` | Build a tuple from an iterable |

```pycon
>>> (), (1,), 1, 2
((), (1,), 1, 2)
>>> t = 1, 2
>>> (*t, 3), tuple('ab')
((1, 2, 3), ('a', 'b'))
```

**Watch out:** `(1)` is the integer `1`, not a tuple. In a call, `f(1, 2)` passes two arguments, not one tuple.

<DocLink href="https://docs.python.org/3.15/reference/expressions.html#tuple-display" />

## Set display (`{a, b}`) {#set-display}

Builds a `set`. Duplicates collapse. There is no literal for an empty set.

| Form | Meaning |
|---|---|
| `{a}` | One item |
| `{a, b, c}` | Several items. Order is not defined. |
| `{a, b,}` | A trailing comma is allowed |
| `{*it, a}` | Unpack an iterable into the set |
| `set()` | The empty set |
| `{}` | Not an empty set: an empty dictionary |

```pycon
>>> {1, 2, 2, 3} == {3, 2, 1}
True
>>> type({}), type(set()), set()
(<class 'dict'>, <class 'set'>, set())
>>> sorted({*'hello', 'z'})
['e', 'h', 'l', 'o', 'z']
```

**Watch out:** Set items must be hashable. `{[1]}` raises `TypeError`.

<DocLink href="https://docs.python.org/3.15/reference/expressions.html#set" />

## Dictionary display (`{k: v}`) {#dict-display}

Builds a `dict` from key and value pairs. Later duplicate keys replace earlier values.

| Form | Meaning |
|---|---|
| `{}` | Empty dictionary |
| `{k: v}` | One pair |
| `{k1: v1, k2: v2}` | Several pairs, in the order written |
| `{k: v,}` | A trailing comma is allowed |
| `{**d, k: v}` | Unpack a mapping into the dictionary |
| `dict(k=v)` | The constructor. Keys are names, so they are strings. |

```pycon
>>> {'a': 1, 'b': 2}
{'a': 1, 'b': 2}
>>> {'a': 1, 'a': 2}
{'a': 2}
>>> {1: 'x', 1.0: 'y', True: 'z'}
{1: 'z'}
```

**Watch out:** `1`, `1.0`, and `True` are equal and have the same hash, so they are one key. Keys must be hashable.

<DocLink href="https://docs.python.org/3.15/reference/expressions.html#dict" />

## Unpacking in displays (`[*a, *b]`, `{**a, **b}`) {#display-unpacking}

`*` adds the items of an iterable. `**` adds the pairs of a mapping.

| Form | Meaning |
|---|---|
| `[*a, *b]` | List with the items of `a`, then `b` |
| `(*a, x)` | Tuple with unpacking |
| `{*a, *b}` | Set with the items of both |
| `{**a, **b}` | Dictionary with the pairs of both. Later keys win. |
| `{**a, 'k': v}` | Mixed unpacking and pairs |
| `{'k': v, **a}` | Here `a` can replace `'k'` |
| `*a, *b` | Unpacking in a bare tuple, for example in `return` or `for` |

```pycon
>>> a, b = [1, 2], 'xy'
>>> [*a, *b], (*a, 3), sorted({*a, *a})
([1, 2, 'x', 'y'], (1, 2, 3), [1, 2])
>>> d = {'a': 1, 'b': 2}
>>> {**d, 'b': 9}, {'b': 9, **d}
({'a': 1, 'b': 9}, {'b': 2, 'a': 1})
```

**Watch out:** `**` needs a mapping. `*` in a dictionary display is an error. A single `*a` alone, as in `x = *a`, is also an error.

<DocLink href="https://docs.python.org/3.15/reference/expressions.html#iterable-unpacking" />

## List comprehension (`[expr for x in it]`) {#listcomp}

Builds a `list` by running a loop and collecting an expression.

| Form | Meaning |
|---|---|
| `[e for x in it]` | One item `e` for each `x` |
| `[e for x in it if c]` | Only when `c` is true |
| `[a if c else b for x in it]` | A conditional expression as the item |
| `[e for x in it for y in it2]` | Nested loops. The first `for` is the outer loop. |
| `[[e for y in r] for x in it]` | A list of lists: a nested comprehension |
| `[e for x, y in pairs]` | Unpacking in the target |
| `[e async for x in ait]` | Async iteration, inside `async def` |

```pycon
>>> [x * x for x in range(5) if x % 2 == 0]
[0, 4, 16]
>>> [x if x % 2 else -x for x in range(4)]
[0, 1, -2, 3]
>>> [(x, y) for x in range(2) for y in 'ab']
[(0, 'a'), (0, 'b'), (1, 'a'), (1, 'b')]
```

**Watch out:** A conditional expression with `else` goes before `for`. A filter `if` without `else` goes after the iterable.

<DocLink href="https://docs.python.org/3.15/reference/expressions.html#comprehensions" />

## Set comprehension (`{expr for x in it}`) {#setcomp}

Builds a `set` from a loop. Duplicates collapse.

| Form | Meaning |
|---|---|
| `{e for x in it}` | One item `e` for each `x` |
| `{e for x in it if c}` | With a filter |
| `{e for x in a for y in b}` | Nested loops |
| `{*e for x in it}` | Merge the iterables `e` into one set <SinceBadge v="3.15" /> |

```pycon
>>> sorted({n % 3 for n in range(10)})
[0, 1, 2]
>>> sorted({c.lower() for c in 'AbBa'})
['a', 'b']
```

**Watch out:** `{}` makes a dictionary. A set comprehension always has a single expression before `for`, without a colon.

<DocLink href="https://docs.python.org/3.15/reference/expressions.html#comprehensions" />

## Dictionary comprehension (`{k: v for x in it}`) {#dictcomp}

Builds a `dict` from a loop. Later pairs replace earlier ones with the same key.

| Form | Meaning |
|---|---|
| `{k: v for x in it}` | One pair for each `x` |
| `{k: v for k, v in pairs}` | Rebuild from pairs |
| `{k: v for x in it if c}` | With a filter |
| `{v: k for k, v in d.items()}` | Invert a dictionary |
| `{**d for d in ds}` | Merge the mappings `d` into one dictionary <SinceBadge v="3.15" /> |

```pycon
>>> {c: ord(c) for c in 'ab'}
{'a': 97, 'b': 98}
>>> d = {'x': 1, 'y': 2}
>>> {v: k for k, v in d.items()}
{1: 'x', 2: 'y'}
>>> {k: v for k, v in d.items() if v > 1}
{'y': 2}
```

**Watch out:** If two items give the same key, the last one wins. The dictionary keeps the position of the first key.

<DocLink href="https://docs.python.org/3.15/reference/expressions.html#comprehensions" />

## Generator expression (`(expr for x in it)`) {#genexp}

Makes a lazy iterator. It computes each item when you ask for it, one time only.

| Form | Meaning |
|---|---|
| `(e for x in it)` | Generator of `e` |
| `(e for x in it if c)` | With a filter |
| `f(e for x in it)` | As the only argument of a call, no extra parentheses |
| `f((e for x in it), y)` | With other arguments, parentheses are required |
| `(*e for x in it)` | Flatten the iterables `e` <SinceBadge v="3.15" /> |
| `(e async for x in ait)` | Async generator expression |
| `(await e for x in it)` | `await` in the item, inside `async def` |

```pycon
>>> sum(n * n for n in range(4))
14
>>> g = (n for n in range(3))
>>> list(g), list(g)
([0, 1, 2], [])
>>> max((len(w) for w in ['a', 'bcd']), default=0)
3
```

**Watch out:** A generator expression is used up after one pass. `f(x for x in a, 1)` is a `SyntaxError`.

<DocLink href="https://docs.python.org/3.15/reference/expressions.html#genexpr" />

## Comprehension clauses (`for`, `if`, `async for`) {#comprehension-clauses}

Every comprehension and generator expression has one or more `for` clauses. Each can have `if` filters.

| Form | Meaning |
|---|---|
| `for x in it` | Loop variable `x` takes each item of `it` |
| `for x, y in it` | Unpack each item into several targets |
| `for x in a for y in b` | Several loops. The first is outermost. |
| `for x in it if c` | Keep the item only if `c` is true |
| `for x in it if c if d` | Several filters: all must be true |
| `for x in a if c for y in x` | A filter between two loops |
| `async for x in ait` | Async loop, inside `async def` |
| `for x in [e for y in z]` | A comprehension as the iterable |

```pycon
>>> [(i, j) for i in range(3) if i for j in range(i)]
[(1, 0), (2, 0), (2, 1)]
>>> [x for x in range(10) if x > 3 if x % 2 == 0]
[4, 6, 8]
>>> [c for row in ['ab', 'cd'] for c in row]
['a', 'b', 'c', 'd']
```

**Watch out:** Read several `for` clauses in the same order as nested `for` statements. The result item goes first, but runs last.

<DocLink href="https://docs.python.org/3.15/reference/expressions.html#comprehensions" />

## Unpacking in comprehensions (`[*x for x in xs]`, `{**d for d in ds}`) {#comprehension-unpacking}

Flattens many iterables or mappings into one result. The item expression starts with `*` or `**`.

| Form | Meaning |
|---|---|
| `[*x for x in xs]` | One list with all items of each `x` |
| `{*x for x in xs}` | One set with all items of each `x` |
| `(*x for x in xs)` | A generator that yields all items of each `x` |
| `{**d for d in ds}` | One dictionary merged from each mapping `d`. Later keys win. |
| `[*x for x in xs if c]` | With a filter |

```pycon
>>> xs = [[1, 2], [3], []]
>>> [*x for x in xs]
[1, 2, 3]
>>> list((*x for x in xs))
[1, 2, 3]
>>> {**d for d in [{'a': 1}, {'a': 2, 'b': 3}]}
{'a': 2, 'b': 3}
```

**Watch out:** Before 3.15, `[*x for x in xs]` is a `SyntaxError`. Use `[i for x in xs for i in x]` for older code.

<SinceBadge v="3.15" />

<DocLink href="https://docs.python.org/3.15/reference/expressions.html#unpacking-comprehensions" />

## Assignment expression in a comprehension (`:=`) {#comprehension-walrus}

A `:=` inside a comprehension binds its name in the enclosing scope, not in the comprehension.

| Form | Meaning |
|---|---|
| `[y for x in xs if (y := f(x))]` | Keep the computed value `y` and filter on it |
| `[(y := f(x), y ** 2) for x in xs]` | Use `y` twice in the item |
| `any((m := x) > 2 for x in xs)` | After the call, `m` holds the last tested value |
| `[x for x in (y := xs)]` | Error: not allowed in the iterable expression |
| `[(x := 1) for x in xs]` | Error: cannot rebind the loop variable |

```pycon
>>> xs = [1, 2, 3]
>>> [y for x in xs if (y := x * 2) > 2]
[4, 6]
>>> y
6
>>> any((m := x) > 1 for x in xs), m
(True, 2)
```

**Watch out:** In a class body, `:=` in a comprehension is a `SyntaxError`. The name leaks out of the comprehension, unlike the loop variable.

<SinceBadge v="3.8" />

<DocLink href="https://docs.python.org/3.15/reference/expressions.html#assignment-expressions" />

## Comprehension scope rules (loop variable, class body) {#comprehension-scope}

A comprehension has its own scope. Its loop variable does not leak. The first iterable is evaluated outside.

| Form | Meaning |
|---|---|
| `[x for x in r]` | `x` exists only inside. An outer `x` stays unchanged. |
| `[e for x in outer_it]` | `outer_it` is evaluated in the enclosing scope, once |
| `[e for x in a for y in b]` | `b` and `e` are evaluated in the comprehension scope |
| Closure over outer names | Allowed: the comprehension reads enclosing function variables |
| Class body | Names of the class are visible only in the first iterable |
| `(e for x in it)` | A generator expression also has its own scope. It runs later. |

```pycon
>>> x = 10
>>> [x for x in range(3)], x
([0, 1, 2], 10)
>>> class C:
...     xs = [1, 2]
...     first = [n for n in xs]
...     try:
...         both = [a + b for a in xs for b in xs]
...     except NameError as e:
...         both = str(e)
>>> C.first, C.both
([1, 2], "name 'xs' is not defined")
```

**Watch out:** A generator expression reads names when it runs, not when you write it. A later change to an outer variable changes the result.

<DocLink href="https://docs.python.org/3.15/reference/expressions.html#comprehensions" />
