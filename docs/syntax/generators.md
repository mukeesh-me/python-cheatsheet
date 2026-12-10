---
title: 'Generators and iterators'
---

# Generators and iterators

A function with `yield` makes a generator, which produces values one at a time. The iterator protocol defines how `for` reads them.

## Yield statement (`yield`) {#yield}

Pauses the function, hands a value to the caller, and resumes at the same place on the next request.

| Form | Meaning |
|---|---|
| `yield value` | Produce one value |
| `yield` | Produce `None` |
| `yield a, b` | Produce a tuple |
| `yield *items, last` | Produce a tuple with a starred item |
| `gen = f()` | Call a generator function: it returns a generator, and runs no code yet |
| `next(gen)` | Run to the next `yield` |

```pycon
>>> def countdown(n):
...     while n > 0:
...         yield n
...         n -= 1
>>> g = countdown(2)
>>> next(g), next(g)
(2, 1)
>>> next(g)
Traceback (most recent call last):
  ...
StopIteration
```

**Watch out:** A generator runs once. After it ends, it stays empty. A function with `yield` anywhere in its body is a generator function.

<DocLink href="https://docs.python.org/3.15/reference/expressions.html#yieldexpr" />

## Yield expression (`x = yield`) {#yield-expression}

A `yield` is an expression. Its value is what the caller sends in with `send()`, or `None`.

| Form | Meaning |
|---|---|
| `x = yield` | Receive a value, produce `None` |
| `x = yield value` | Produce `value`, then receive a value |
| `x = (yield value)` | Same, with parentheses |
| `f((yield))` | Parentheses are required inside a call |
| `print((yield))` | Parentheses are required in most other places |

```pycon
>>> def acc():
...     total = 0
...     while True:
...         x = yield total
...         total += x
>>> a = acc()
>>> next(a), a.send(5), a.send(2)
(0, 5, 7)
```

**Watch out:** Start the generator with `next()` before the first `send()`. A plain `next()` sends `None`, so `total += None` fails.

<DocLink href="https://docs.python.org/3.15/reference/expressions.html#yieldexpr" />

## Yield from (`yield from`) {#yield-from}

Passes every value of a sub-iterable to the caller, and gives the sub-generator's return value.

| Form | Meaning |
|---|---|
| `yield from iterable` | Produce each item of the iterable |
| `result = yield from gen()` | Also get the return value of `gen()` |
| `yield from gen()` | Pass `send()`, `throw()`, and `close()` to the sub-generator |

```pycon
>>> def inner():
...     yield 1
...     yield 2
...     return 'done'
>>> def outer():
...     result = yield from inner()
...     yield result
>>> list(outer())
[1, 2, 'done']
```

**Watch out:** `yield from` works only in a function body. It is not allowed in an `async def`.

<DocLink href="https://docs.python.org/3.15/reference/expressions.html#yieldexpr" />

## Return in a generator (`return value`) {#generator-return}

A `return` ends the generator. The value goes into the `value` attribute of `StopIteration`.

| Form | Meaning |
|---|---|
| `return` | End the generator |
| `return value` | End, and attach `value` to `StopIteration` |
| `e.value` | Read the value in `except StopIteration as e` |
| `x = yield from gen()` | Receive the value of a sub-generator |

```pycon
>>> def two():
...     yield 1
...     return 'end'
>>> g = two()
>>> next(g)
1
>>> try:
...     next(g)
... except StopIteration as e:
...     print(e.value)
end
```

**Watch out:** A `for` loop and `list()` drop the return value (`list(two())` is `[1]`). A `StopIteration` raised inside a generator body becomes a `RuntimeError`.

<DocLink href="https://docs.python.org/3.15/builtins/exceptions.html#StopIteration.value" />

## Generator expression (`(x for x in it)`) {#generator-expression}

Makes a lazy generator from a single expression with `for` and optional `if` clauses.

| Form | Meaning |
|---|---|
| `(x * 2 for x in it)` | Generator of doubled items |
| `(x for x in it if x)` | With a filter |
| `(a + b for a in p for b in q)` | Nested `for` clauses |
| `f(x for x in it)` | Parentheses of the call are enough |
| `sum(x for x in it)` | Common use with a reducing function |

```pycon
>>> g = (n * n for n in range(4))
>>> next(g), sum(g)
(0, 14)
>>> sum(n for n in range(5) if n % 2)
4
```

**Watch out:** Only the first `for` iterable is evaluated at once. A generator expression has its own scope, like a function.

<DocLink href="https://docs.python.org/3.15/reference/expressions.html#genexpr" />

## Generator send (`gen.send(value)`) {#send}

Resumes the generator and makes the paused `yield` expression return `value`. Returns the next produced value.

| Form | Meaning |
|---|---|
| `gen.send(value)` | Send a value, run to the next `yield` |
| `gen.send(None)` | Same as `next(gen)` |
| `next(gen)` | Send `None` |

```pycon
>>> def echo():
...     received = yield 'ready'
...     while True:
...         received = yield f'got {received}'
>>> e = echo()
>>> e.send(None)
'ready'
>>> e.send('a')
'got a'
```

```pycon
>>> (x for x in 'ab').send('x')
Traceback (most recent call last):
  ...
TypeError: can't send non-None value to a just-started generator
```

**Watch out:** The first call must send `None`. If the generator ends, `send()` raises `StopIteration`.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#generator.send" />

## Generator throw (`gen.throw(exc)`) {#throw}

Raises an exception at the paused `yield`. The generator can catch it and go on.

| Form | Meaning |
|---|---|
| `gen.throw(exc)` | Raise the exception instance `exc` at the `yield` |
| `gen.throw(ExcType)` | Raise a new instance of the class |
| `gen.throw(type, value, tb)` | Deprecated in 3.12: use one argument |

```pycon
>>> def guarded():
...     while True:
...         try:
...             yield 'ok'
...         except ValueError:
...             yield 'recovered'
>>> g = guarded()
>>> next(g)
'ok'
>>> g.throw(ValueError('bad'))
'recovered'
```

```pycon
>>> g = (n for n in range(3))
>>> next(g)
0
>>> g.throw(KeyError('k'))
Traceback (most recent call last):
  ...
KeyError: 'k'
```

**Watch out:** If the generator does not catch the exception, it ends and the exception reaches the caller. Python 3.12 gives a `DeprecationWarning` for the multi-argument forms.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#generator.throw" />

## Generator close (`gen.close()`) {#close}

Raises `GeneratorExit` at the paused `yield` to stop the generator and run its cleanup code.

| Form | Meaning |
|---|---|
| `gen.close()` | Stop the generator |
| `try: yield⏎finally: ...` | The `finally` block runs on close |
| `except GeneratorExit:` | Catch the stop request, then return |

```pycon
>>> def reader():
...     try:
...         yield 1
...         yield 2
...     finally:
...         print('cleanup')
>>> r = reader()
>>> next(r)
1
>>> r.close()
cleanup
```

**Watch out:** A `yield` inside `except GeneratorExit` raises `RuntimeError`. Python calls `close()` when it deletes the generator.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#generator.close" />

## Iterator protocol (`__iter__()`, `__next__()`) {#iterator-protocol}

An iterable has `__iter__()`, which returns an iterator. An iterator has `__next__()` and also `__iter__()`.

| Form | Meaning |
|---|---|
| `iter(obj)` | Calls `obj.__iter__()` and returns an iterator |
| `next(it)` | Calls `it.__next__()` for the next item |
| `next(it, default)` | Return `default` at the end |
| `raise StopIteration` | Signal the end from `__next__()` |
| `def __iter__(self): return self` | Iterator returns itself |
| `iter(callable, sentinel)` | Call until the result equals `sentinel` |
| `for x in obj:` | Calls `iter()`, then `next()` until `StopIteration` |

```pycon
>>> class Count:
...     def __init__(self, n):
...         self.i, self.n = 0, n
...     def __iter__(self):
...         return self
...     def __next__(self):
...         if self.i >= self.n:
...             raise StopIteration
...         self.i += 1
...         return self.i
>>> list(Count(3))
[1, 2, 3]
```

```pycon
>>> it = iter('ab')
>>> next(it), next(it), next(it, 'end')
('a', 'b', 'end')
```

**Watch out:** A list is iterable but not an iterator. `iter()` on an iterator returns the same object, so a second loop sees no items.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#iterator.__next__" />
