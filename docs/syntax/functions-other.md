---
title: 'Functions: other forms'
---

# Functions: other forms

Return values, lambda expressions, nested functions, closures, scope statements, name lookup, and recursion.

## Return statement (`return`) {#return}

Ends the function and sends a value back to the caller.

| Form | Meaning |
|---|---|
| `return` | Return `None` |
| `return value` | Return one value |
| `return a, b` | Return a tuple of several values |
| `return *items, last` | Return a tuple with a starred item |
| (no `return`) | The function returns `None` at the end of its body |

```pycon
>>> def bounds(items):
...     return min(items), max(items)
>>> low, high = bounds([4, 9, 2])
>>> low, high
(2, 9)
>>> def early(x):
...     if x < 0:
...         return
...     return x
>>> early(-1), early(5)
(None, 5)
```

**Watch out:** `return` inside `try` runs the `finally` block first. A `return` in `finally` replaces the earlier return value.

<DocLink href="https://docs.python.org/3.15/reference/simple_stmts.html#return" />

## Lambda expression (`lambda`) {#lambda}

Makes a small anonymous function from one expression. The expression is the return value.

| Form | Meaning |
|---|---|
| `lambda: 0` | No parameters |
| `lambda x: x + 1` | Positional-or-keyword parameter |
| `lambda a, /, b: a + b` | Positional-only parameter |
| `lambda a, b=2: a + b` | Default value |
| `lambda *args: args` | Variable positional parameter |
| `lambda *, k: k` | Keyword-only parameter |
| `lambda *args, k=0: k` | Keyword-only after `*args` |
| `lambda **kw: kw` | Variable keyword parameter |
| `lambda a, /, b=2, *args, k, **kw: ...` | All forms together |

```pycon
>>> (lambda x, y=2: x * y)(5)
10
>>> (lambda a, /, b=2, *c, d, e=5, **k: (a, b, c, d, e, k))(1, d=3)
(1, 2, (), 3, 5, {})
>>> sorted(['bb', 'a', 'ccc'], key=lambda s: -len(s))
['ccc', 'bb', 'a']
```

**Watch out:** A lambda has no annotations and no statements. Its `__name__` is `<lambda>`. Prefer `def` when you assign the function to a name.

<DocLink href="https://docs.python.org/3.15/reference/expressions.html#lambda" />

## Nested functions (`def` inside `def`) {#nested}

A function defined in another function exists only while the outer function runs, unless you return it.

| Form | Meaning |
|---|---|
| `def outer():⏎    def inner(): ...` | Define a helper inside a function |
| `return inner` | Send the inner function out |
| `inner()` | Call it inside `outer` |

```pycon
>>> def hypot(a, b):
...     def square(n):
...         return n * n
...     return (square(a) + square(b)) ** 0.5
>>> hypot(3, 4)
5.0
>>> square
Traceback (most recent call last):
  ...
NameError: name 'square' is not defined
```

**Watch out:** Python creates the inner function again on each outer call. This costs a little time.

<DocLink href="https://docs.python.org/3.15/tutorial/controlflow.html#tut-functions" />

## Closures (function with free variables) {#closures}

An inner function keeps the variables it reads from the enclosing function, after that function returns.

| Form | Meaning |
|---|---|
| `def make(n):⏎    return lambda x: x + n` | `n` is a free variable of the lambda |
| `f.__closure__` | Tuple of cells, or `None` |
| `f.__code__.co_freevars` | Names of the free variables |
| `lambda i=i: i` | Bind the current value with a default |

```pycon
>>> def make_adder(n):
...     return lambda x: x + n
>>> add5 = make_adder(5)
>>> add5(1), add5.__code__.co_freevars
(6, ('n',))
>>> add5.__closure__[0].cell_contents
5
```

```pycon
>>> late = [lambda: i for i in range(3)]
>>> [f() for f in late]
[2, 2, 2]
>>> bound = [lambda i=i: i for i in range(3)]
>>> [f() for f in bound]
[0, 1, 2]
```

**Watch out:** A closure holds the variable, not its value. It sees later changes. This is why `late` returns `2` three times.

<DocLink href="https://docs.python.org/3.15/glossary.html#term-closure-variable" />

## Global statement (`global`) {#global}

Declares that a name in a function refers to the module-level variable.

| Form | Meaning |
|---|---|
| `global x` | Assignments to `x` change the module variable |
| `global x, y` | Several names |
| (no `global`) | Assignment creates a local variable |

```pycon
>>> count = 0
>>> def bump():
...     global count
...     count += 1
>>> bump(); bump()
>>> count
2
```

```pycon
>>> total = 0
>>> def broken():
...     total += 1
>>> broken()
Traceback (most recent call last):
  ...
UnboundLocalError: cannot access local variable 'total' where it is not associated with a value
```

**Watch out:** You can read a global without `global`. You need `global` only to rebind it. A name used before `global` is a `SyntaxError`.

<DocLink href="https://docs.python.org/3.15/reference/simple_stmts.html#global" />

## Nonlocal statement (`nonlocal`) {#nonlocal}

Declares that a name in an inner function refers to the variable of the nearest enclosing function.

| Form | Meaning |
|---|---|
| `nonlocal x` | Assignments to `x` change the enclosing variable |
| `nonlocal x, y` | Several names |

```pycon
>>> def counter():
...     n = 0
...     def step():
...         nonlocal n
...         n += 1
...         return n
...     return step
>>> c = counter()
>>> c(), c(), c()
(1, 2, 3)
```

**Watch out:** The name must already exist in an enclosing function. Module-level names do not count; use `global` for those.

<DocLink href="https://docs.python.org/3.15/reference/simple_stmts.html#nonlocal" />

## Name lookup order (LEGB) {#legb}

Python looks up a name in four scopes, in this order: Local, Enclosing, Global, Built-in.

| Form | Meaning |
|---|---|
| Local | Names assigned in the current function |
| Enclosing | Names in outer functions, nearest first |
| Global | Names at module level |
| Built-in | Names in the `builtins` module, such as `len` |
| `locals()`, `globals()` | Dictionaries of the local and global names |

```pycon
>>> x = 'global'
>>> def outer():
...     x = 'enclosing'
...     def inner():
...         return x
...     return inner()
>>> outer(), x
('enclosing', 'global')
>>> len = 5
>>> import builtins
>>> builtins.len('ab'), len
(2, 5)
```

**Watch out:** Python decides at compile time that a name is local if the function assigns to it anywhere.

<DocLink href="https://docs.python.org/3.15/reference/executionmodel.html#resolve-names" />

## Recursion (function calls itself) {#recursion}

A function can call itself. Each call needs a base case that stops the calls.

| Form | Meaning |
|---|---|
| `def f(n): return f(n - 1)` | Direct recursion |
| `if n <= 1: return 1` | Base case |
| `sys.getrecursionlimit()` | Maximum call depth |
| `sys.setrecursionlimit(n)` | Change the limit |
| `RecursionError` | Raised when the limit is passed |

```pycon
>>> def fact(n):
...     return 1 if n <= 1 else n * fact(n - 1)
>>> fact(5)
120
>>> def forever(n):
...     return forever(n + 1)
>>> forever(0)
Traceback (most recent call last):
  ...
RecursionError: maximum recursion depth exceeded
```

**Watch out:** Python does not optimize tail calls. The default limit is 1000 calls (CPython detail). Use a loop for deep work.

<DocLink href="https://docs.python.org/3.15/builtins/exceptions.html#RecursionError" />
