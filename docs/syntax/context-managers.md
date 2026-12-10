---
title: 'Context managers'
---

# Context managers

The `with` statement runs set-up and clean-up code around a block, even when the block raises an exception.

## With statement (`with`) {#with}

Enters a context manager, runs the block, then exits the manager, also after an exception.

| Form | Meaning |
|---|---|
| `with expr:⏎    ...` | Enter `expr`, run the block, exit |
| `with expr as name:` | Also bind the result of `__enter__()` |
| `with a, b:` | Several items; see the next entries |
| `with (a, b):` | Parenthesized items |
| `async with expr:` | Asynchronous form |

```pycon
>>> import io
>>> with io.StringIO('text') as f:
...     print(f.read())
text
>>> f.closed
True
```

**Watch out:** A name from `with` stays alive after the block. The object is closed, not deleted.

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#with" />

## With and as (`with ... as`) {#with-as}

Binds the value that `__enter__()` returns. That value is often, but not always, the manager itself.

| Form | Meaning |
|---|---|
| `with expr as name:` | Name bound to the result of `__enter__()` |
| `with expr as (a, b):` | Unpack the result |
| `with expr as obj.attr:` | Attribute target |
| `with expr as d[k]:` | Subscript target |

```pycon
>>> class CM:
...     def __enter__(self):
...         return 'entered'
...     def __exit__(self, *exc):
...         return False
>>> with CM() as value:
...     print(value)
entered
```

**Watch out:** `as` binds the result of `__enter__()`, not the object after `with`. Without a return value, `name` is `None`.

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#as" />

## Multiple items (`with a, b`) {#with-multiple}

Enters several managers in one `with`. Python enters them left to right and exits them in reverse.

| Form | Meaning |
|---|---|
| `with a, b:` | Same as two nested `with` statements |
| `with a as x, b as y:` | Names for each item |
| `with a, b as y:` | Mixed: only `b` is bound |
| `with a(), b(x):` | Later items can use earlier names |

```pycon
>>> from contextlib import nullcontext
>>> with nullcontext(1) as x, nullcontext(x + 1) as y:
...     print(x, y)
1 2
```

**Watch out:** If the second item fails during entry, Python still exits the first one.

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#with" />

## Parenthesized items (`with (a as x, b as y)`) {#with-parenthesized}

Parentheses let you split a long `with` over several lines. A trailing comma is allowed.

| Form | Meaning |
|---|---|
| `with (a as x, b as y):` | Items in parentheses |
| `with (a as x, b as y,):` | Trailing comma |
| `with (a, b):` | Two items, not a tuple |
| `with (a, b) as t:` | One item: the tuple `(a, b)` (a `TypeError`) |

```pycon
>>> from contextlib import nullcontext
>>> with (
...     nullcontext(1) as x,
...     nullcontext(2) as y,
... ):
...     print(x + y)
3
```

**Watch out:** Parentheses around the whole list work as a grouping. Parentheses before `as`, as in `(a, b) as t`, make a tuple.

<SinceBadge v="3.10" />

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#with" />

## Nested with (`with` inside `with`) {#with-nested}

A `with` block inside another one. The inner manager exits first.

| Form | Meaning |
|---|---|
| `with a:⏎    with b:⏎        ...` | Nested; `b` can depend on `a` |
| `with a, b:` | Same order, one level |
| `with a:⏎    ...⏎    with b:⏎        ...` | Code between the two |

```pycon
>>> class CM:
...     def __init__(self, n): self.n = n
...     def __enter__(self): print('in', self.n)
...     def __exit__(self, *exc): print('out', self.n)
>>> with CM('a'):
...     with CM('b'):
...         pass
in a
in b
out b
out a
```

**Watch out:** Use nesting when you need code between the two `with` lines, or one `with` per scope.

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#with" />

## Context manager protocol (`__enter__`, `__exit__`) {#protocol}

A context manager is an object with `__enter__()` and `__exit__()` methods.

| Form | Meaning |
|---|---|
| `__enter__(self)` | Run at the start; the result goes to `as` |
| `__exit__(self, exc_type, exc, tb)` | Run at the end; get the exception, or three `None` values |
| `return True` from `__exit__` | Suppress the exception |
| `return False` or `None` | Let the exception go on |
| `contextlib.contextmanager` | Decorator that makes a manager from a generator ([docs](https://docs.python.org/3.15/library/contextlib.html#contextlib.contextmanager)) |

```pycon
>>> class Quiet:
...     def __enter__(self):
...         return self
...     def __exit__(self, exc_type, exc, tb):
...         return exc_type is ValueError
>>> with Quiet():
...     raise ValueError('hidden')
>>> with 1:
...     pass
Traceback (most recent call last):
  ...
TypeError: 'int' object does not support the context manager protocol (missed __exit__ method)
```

**Watch out:** Python does not call `__exit__()` if `__enter__()` itself raises. Do not re-raise the exception inside `__exit__()`.

<DocLink href="https://docs.python.org/3.15/reference/datamodel.html#object.__enter__" />

## Asynchronous with (`async with`) {#async-with}

Awaits `__aenter__()` and `__aexit__()`. It works only inside an `async def` function.

| Form | Meaning |
|---|---|
| `async with expr:` | Await enter and exit |
| `async with expr as name:` | Bind the awaited result of `__aenter__()` |
| `async with a, b:` | Several items |
| `async with (a as x, b as y):` | Parenthesized items |
| `async def __aenter__(self)` | Coroutine method for the start |
| `async def __aexit__(self, exc_type, exc, tb)` | Coroutine method for the end |

```pycon
>>> import asyncio
>>> class Conn:
...     async def __aenter__(self):
...         return 'open'
...     async def __aexit__(self, *exc):
...         print('closed')
>>> async def main():
...     async with Conn() as c:
...         print(c)
>>> asyncio.run(main())
open
closed
```

**Watch out:** A plain `with` on an async manager fails with `TypeError`. Use the matching form for each manager.

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#async-with" />
