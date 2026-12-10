---
title: 'Loops'
---

# Loops

Repeat code with `while` and `for`. Control a loop with `break`, `continue`, and `else`.

## While loop (`while`) {#while}

Repeats a block as long as the condition is true. Python tests the condition before each pass.

| Form | Meaning |
|---|---|
| `while cond:⏎    block` | Repeats while `cond` is true |
| `while cond: stmt` | One-line form: simple statements only |
| `while True:⏎    ...⏎    if done: break` | Loop forever until `break` (or `return`, or an exception) |
| `while (line := read()):` | Assignment expression: test and keep the value <SinceBadge v="3.8" /> |

```pycon
>>> n = 3
>>> while n > 0:
...     print(n)
...     n -= 1
3
2
1
```

**Watch out:** If the condition never becomes false and no `break` runs, the loop never ends.

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#while" />

## While with else (`while`/`else`) {#while-else}

The `else` block runs when the condition becomes false. It does not run after `break`.

| Form | Meaning |
|---|---|
| `while cond:⏎    a⏎else:⏎    b` | `b` runs when `cond` is false and no `break` ran |
| `while cond:⏎    if x: break⏎else:⏎    b` | `b` is skipped after `break` |

```pycon
>>> n = 0
>>> while n < 2:
...     n += 1
... else:
...     print("done", n)
done 2
```

**Watch out:** `else` here means "no `break`", not "otherwise". Read it as "completed".

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#while" />

## For loop (`for`) {#for}

Runs a block once for each item of an iterable. The target name takes each item in turn.

| Form | Meaning |
|---|---|
| `for x in iterable:⏎    block` | One pass per item |
| `for x in iterable: stmt` | One-line form: simple statements only |
| `for x in a, b, c:` | The iterable can be a tuple display without parentheses |
| `for x in *a, *b:` | Unpacking in the iterable: loops over `a`, then `b` |
| `for obj.attr in it:`, `for d[k] in it:` | Any assignment target works |
| `async for x in aiterable:` | Async loop, only inside `async def` |

```pycon
>>> for ch in "ab":
...     print(ch)
a
b
>>> for x in 1, 2:
...     print(x)
1
2
```

**Watch out:** The target name stays bound after the loop. If the iterable is empty, the name stays unbound.

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#for" />

## For with else (`for`/`else`) {#for-else}

The `else` block runs after the last item, unless a `break` ended the loop. A common search pattern.

| Form | Meaning |
|---|---|
| `for x in it:⏎    a⏎else:⏎    b` | `b` runs when the loop ends with no `break` |
| `for x in it:⏎    if t(x): break⏎else:⏎    b` | `b` runs only if no item passed the test |
| `for x in []:⏎    a⏎else:⏎    b` | An empty iterable still runs `b` |

```pycon
>>> for n in [1, 3, 5]:
...     if n % 2 == 0:
...         print("even found")
...         break
... else:
...     print("all odd")
all odd
```

**Watch out:** `return` and exceptions also skip `else`. A `continue` does not.

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#for" />

## For with unpacking (`for a, b in ...`) {#for-unpacking}

The target can unpack each item into several names. The rules are the same as in assignment.

| Form | Meaning |
|---|---|
| `for a, b in pairs:` | Unpacks each item into two names |
| `for a, (b, c) in it:` | Nested unpacking |
| `for first, *rest in it:` | Starred target collects the remaining values as a list |
| `for k, v in d.items():` | Keys and values of a dictionary |
| `for i, x in enumerate(it):` | Index and item |

```pycon
>>> for k, v in {"a": 1}.items():
...     print(k, v)
a 1
>>> for first, *rest in ["abc", "de"]:
...     print(first, rest)
a ['b', 'c']
d ['e']
```

**Watch out:** Each item must have the right length. If not, Python raises `ValueError`.

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#for" />

## Counting items (`enumerate()`, index and item) {#enumerate}

Pairs each item of an iterable with a counter. It avoids `range(len(x))`.

| Form | Meaning |
|---|---|
| `for i, x in enumerate(it):` | `i` counts from 0 |
| `for i, x in enumerate(it, 1):` | Counts from 1 |
| `for i, x in enumerate(it, start=1):` | The same, with a keyword argument |
| `list(enumerate(it))` | A list of `(index, item)` tuples |

```pycon
>>> for i, ch in enumerate("ab", 1):
...     print(i, ch)
1 a
2 b
>>> list(enumerate("ab"))
[(0, 'a'), (1, 'b')]
```

**Watch out:** With `enumerate(it, 1)`, the counter starts at 1, but the iterable still starts at its first item.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#enumerate" />

## Parallel iteration (`zip()`, pairs from several iterables) {#zip}

Combines several iterables item by item into tuples. It stops at the shortest iterable.

| Form | Meaning |
|---|---|
| `for a, b in zip(x, y):` | Walk two iterables together |
| `zip(x, y, z)` | Any number of iterables |
| `zip(x, y, strict=True)` | Raises `ValueError` if the lengths differ <SinceBadge v="3.10" /> |
| `dict(zip(keys, values))` | Build a dictionary from two iterables |
| `zip(*rows)` | Transpose: columns from rows |
| `itertools.zip_longest(x, y, fillvalue=0)` | Keep going to the longest iterable |

```pycon
>>> list(zip("ab", [1, 2, 3]))
[('a', 1), ('b', 2)]
>>> dict(zip("ab", [1, 2]))
{'a': 1, 'b': 2}
>>> list(zip(*[(1, 2), (3, 4)]))
[(1, 3), (2, 4)]
>>> list(zip("ab", [1, 2, 3], strict=True))
Traceback (most recent call last):
  ...
ValueError: zip() argument 2 is longer than argument 1
```

**Watch out:** Without `strict=True`, `zip` drops extra items without a warning. A `zip` object is an iterator: one pass only.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#zip" />

## Counting loops (`range()`) {#range}

A sequence of integers for counted loops. It stores only the start, stop, and step.

| Form | Meaning |
|---|---|
| `range(stop)` | `0` up to `stop - 1` |
| `range(start, stop)` | `start` up to `stop - 1` |
| `range(start, stop, step)` | Every `step`th number; a negative `step` counts down |
| `for i in range(n):` | Repeat `n` times |
| `for i in range(len(s)):` | Index loop; prefer `enumerate(s)` |

```pycon
>>> list(range(3))
[0, 1, 2]
>>> list(range(1, 4))
[1, 2, 3]
>>> list(range(10, 0, -3))
[10, 7, 4, 1]
>>> list(range(0))
[]
```

**Watch out:** The stop value is excluded. `step` cannot be `0`: that raises `ValueError`.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#range" />

## Break statement (`break`) {#break}

Leaves the innermost loop at once. It also skips the loop's `else` block.

| Form | Meaning |
|---|---|
| `break` | Exits the nearest enclosing `for` or `while` |
| `if cond: break` | The usual form |
| `while True:⏎    ...⏎    if done: break` | Loop with the exit test in the middle |

```pycon
>>> for n in range(10):
...     if n * n > 10:
...         break
>>> n
4
```

**Watch out:** `break` outside a loop is a `SyntaxError`. In nested loops, it leaves only the inner loop.

<DocLink href="https://docs.python.org/3.15/reference/simple_stmts.html#break" />

## Continue statement (`continue`) {#continue}

Skips the rest of the current pass. The loop goes on with the next item or test.

| Form | Meaning |
|---|---|
| `continue` | Jumps to the next iteration of the nearest loop |
| `if cond: continue` | The usual form: skip unwanted items |

```pycon
>>> for n in range(5):
...     if n % 2:
...         continue
...     print(n)
0
2
4
```

**Watch out:** In a `while` loop, update the variable before `continue`. If not, the loop may never end.

<DocLink href="https://docs.python.org/3.15/reference/simple_stmts.html#continue" />

## Pass in a loop body (`pass`) {#loop-pass}

A loop body needs one statement. `pass` fills it when the loop only needs its side effects.

| Form | Meaning |
|---|---|
| `for x in it:⏎    pass` | Empty body: a stub for later code |
| `while not ready(): pass` | Wait loop (busy wait: use it with care) |
| `for _ in it: pass` | Run the iterator to its end |

```pycon
>>> it = iter(range(3))
>>> for _ in it:
...     pass
>>> next(it, "empty")
'empty'
```

**Watch out:** A busy-wait loop uses a full CPU core. Use `time.sleep()` or an event.

<DocLink href="https://docs.python.org/3.15/reference/simple_stmts.html#pass" />

## Nested loops {#nested-loops}

A loop inside another loop. The inner loop runs fully for each pass of the outer loop.

| Form | Meaning |
|---|---|
| `for a in x:⏎    for b in y:⏎        ...` | The inner loop runs `len(x) * len(y)` times |
| `break` in the inner loop | Leaves only the inner loop |
| `for/else` with a flag, or `return` | Ways to leave both loops |
| `itertools.product(x, y)` | One flat loop over all pairs |

```pycon
>>> for a in range(3):
...     for b in range(3):
...         if b > a:
...             break
...         print(a, b)
0 0
1 0
1 1
2 0
2 1
2 2
```

**Watch out:** To leave both loops, move them into a function and use `return`.

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#for" />
