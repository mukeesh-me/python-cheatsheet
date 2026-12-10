---
title: 'Async syntax'
---

# Async syntax

The keywords `async` and `await` define and run coroutines, which an event loop such as `asyncio` schedules.

## Coroutine function (`async def`) {#async-def}

Defines a coroutine function. A call returns a coroutine object and runs no code until it is awaited.

| Form | Meaning |
|---|---|
| `async def f(): ...` | Coroutine function |
| `async def f(a, *args, k=1, **kw): ...` | Same parameter forms as `def` |
| `@deco⏎async def f(): ...` | Decorated coroutine function |
| `async def f[T](x: T): ...` | Generic coroutine function |
| `async def f(): yield x` | Async generator function (see below) |
| `asyncio.run(f())` | Run a coroutine from sync code |

```pycon
>>> import asyncio
>>> async def double(x):
...     return x * 2
>>> coro = double(4)
>>> type(coro).__name__
'coroutine'
>>> asyncio.run(coro)
8
```

**Watch out:** A coroutine that nobody awaits never runs. Python warns `coroutine ... was never awaited`.

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#async-def" />

## Await expression (`await`) {#await}

Suspends the current coroutine until an awaitable finishes, then gives its result.

| Form | Meaning |
|---|---|
| `await coro()` | Wait for a coroutine |
| `x = await awaitable` | Use the result |
| `await asyncio.sleep(0)` | Give control to the event loop |
| `await asyncio.gather(a(), b())` | Wait for several awaitables |
| `await task` | Wait for a `Task` or `Future` |
| `(await x).attr` | Parentheses for attribute access on the result |

```pycon
>>> import asyncio
>>> async def one():
...     return 1
>>> async def main():
...     a = await one()
...     b, c = await asyncio.gather(one(), one())
...     return a + b + c
>>> asyncio.run(main())
3
```

**Watch out:** `await` works only inside `async def`. It needs an awaitable: `await 5` raises `TypeError`. A coroutine object can be awaited once.

<DocLink href="https://docs.python.org/3.15/reference/expressions.html#await" />

## Async for (`async for`) {#async-for}

Loops over an asynchronous iterable. Each step can await.

| Form | Meaning |
|---|---|
| `async for x in aiter: ...` | Loop over an asynchronous iterable |
| `async for x in aiter: ...⏎else: ...` | `else` runs if the loop does not `break` |
| `async for a, b in aiter:` | Unpacking in the target |
| `__aiter__()`, `__anext__()` | Protocol methods |
| `raise StopAsyncIteration` | Signal the end from `__anext__()` |
| `await anext(it)` | Get one item by hand |

```pycon
>>> import asyncio
>>> class Count:
...     def __init__(self, n): self.i, self.n = 0, n
...     def __aiter__(self): return self
...     async def __anext__(self):
...         if self.i >= self.n: raise StopAsyncIteration
...         self.i += 1
...         return self.i
>>> async def main():
...     async for x in Count(3): print(x, end=' ')
>>> asyncio.run(main())
1 2 3 
```

**Watch out:** `async for` works only inside `async def`. A plain `for` fails on an async iterable with `TypeError`.

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#async-for" />

## Async with (`async with`) {#async-with}

Uses an asynchronous context manager. Entry and exit can await.

| Form | Meaning |
|---|---|
| `async with cm: ...` | Enter and exit `cm` |
| `async with cm as x: ...` | Bind the entry result to `x` |
| `async with a as x, b as y: ...` | Several items |
| `async with (a as x,⏎b as y): ...` | Parenthesized items |
| `__aenter__()`, `__aexit__()` | Protocol methods (coroutines) |

```pycon
>>> import asyncio
>>> class Session:
...     async def __aenter__(self):
...         print('open'); return 'S'
...     async def __aexit__(self, *exc):
...         print('close')
>>> async def main():
...     async with Session() as s: print(s)
>>> asyncio.run(main())
open
S
close
```

**Watch out:** A class with only `__enter__()` and `__exit__()` does not work with `async with`. Use `contextlib.asynccontextmanager` for a generator form.

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#async-with" />

## Async generators (`async def` with `yield`) {#async-generators}

An `async def` that contains `yield` makes an asynchronous generator. Use `async for` to read it.

| Form | Meaning |
|---|---|
| `async def g(): yield x` | Async generator function |
| `async for x in g():` | Read all values |
| `await g.asend(v)` | Send a value, get the next item |
| `await g.athrow(exc)` | Raise an exception at the `yield` |
| `await g.aclose()` | Stop the generator |
| `await anext(g)` | Get the next item |

```pycon
>>> import asyncio
>>> async def ticks(n):
...     for i in range(n):
...         await asyncio.sleep(0)
...         yield i
>>> async def main():
...     return [t async for t in ticks(3)]
>>> asyncio.run(main())
[0, 1, 2]
```

**Watch out:** An async generator cannot use `return value` or `yield from`. Close it with `aclose()` if you stop early.

<DocLink href="https://docs.python.org/3.15/reference/expressions.html#asynchronous-generator-functions" />

## Async comprehensions (`[x async for x in a]`) {#async-comprehensions}

A comprehension can use `async for` and `await` inside an `async def`.

| Form | Meaning |
|---|---|
| `[x async for x in a]` | List comprehension |
| `{x async for x in a}` | Set comprehension |
| `{k: v async for k, v in a}` | Dictionary comprehension |
| `(x async for x in a)` | Asynchronous generator expression |
| `[x async for x in a if x]` | With a condition |
| `[await f(x) for x in it]` | `await` in a comprehension |
| `[y async for x in a for y in b(x)]` | Several `for` clauses |

```pycon
>>> import asyncio
>>> async def src():
...     for i in (1, 2, 3):
...         yield i
>>> async def main():
...     evens = [x async for x in src() if x % 2 == 0]
...     squares = {x: x * x async for x in src()}
...     return evens, squares
>>> asyncio.run(main())
([2], {1: 1, 2: 4, 3: 9})
```

**Watch out:** Outside an `async def`, `async for` in a comprehension is a `SyntaxError`. A generator expression with `async for` is an asynchronous generator.

<DocLink href="https://docs.python.org/3.15/reference/expressions.html#comprehensions" />
