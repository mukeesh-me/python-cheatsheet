---
title: 'Decorators'
---

# Decorators

A decorator is a callable written with `@` above a definition. It takes the function or class and returns a replacement.

## Function decorators (`@decorator`) {#function-decorators}

Passes the function to the decorator and binds the result to the function name.

| Form | Meaning |
|---|---|
| `@deco⏎def f(): ...` | Same as `f = deco(f)` after the `def` |
| `@pkg.deco⏎def f(): ...` | Dotted name as decorator |
| `@deco⏎async def f(): ...` | Decorate a coroutine function |
| `@deco⏎def f[T](x: T): ...` | Decorate a generic function |
| `@functools.wraps(fn)` | Copy name and docstring to the wrapper (see link) |

```pycon
>>> def shout(fn):
...     def wrapper(*args, **kwargs):
...         return fn(*args, **kwargs).upper()
...     return wrapper
>>> @shout
... def hello(name):
...     return f'hello {name}'
>>> hello('ann')
'HELLO ANN'
```

**Watch out:** Without `functools.wraps`, the wrapper hides the original `__name__` and `__doc__`. See [`functools.wraps`](https://docs.python.org/3.15/library/functools.html#functools.wraps).

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#function" />

## Decorators with arguments (`@deco(arg)`) {#with-arguments}

A call after `@` returns the real decorator. This needs three nested functions.

| Form | Meaning |
|---|---|
| `@deco(3)⏎def f(): ...` | Same as `f = deco(3)(f)` |
| `def deco(n):⏎    def decorate(fn): ...` | Outer function takes the arguments |
| `@deco()` | Parentheses are required, even with no arguments |

```pycon
>>> def repeat(times):
...     def decorate(fn):
...         def wrapper(*args):
...             return [fn(*args) for _ in range(times)]
...         return wrapper
...     return decorate
>>> @repeat(2)
... def ping(x):
...     return x
>>> ping('a')
['a', 'a']
```

**Watch out:** `@repeat` without parentheses passes the function as `times`. The error shows up only when you call it.

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#function" />

## Stacked decorators (order) {#stacked}

Several decorators apply from the bottom one up. The top decorator runs last.

| Form | Meaning |
|---|---|
| `@a⏎@b⏎def f(): ...` | Same as `f = a(b(f))` |
| `@a⏎@b⏎@c⏎def f(): ...` | Same as `f = a(b(c(f)))` |

```pycon
>>> def tag(name):
...     def decorate(fn):
...         return lambda: f'<{name}>{fn()}</{name}>'
...     return decorate
>>> @tag('b')
... @tag('i')
... def text():
...     return 'hi'
>>> text()
'<b><i>hi</i></b>'
```

**Watch out:** Decorators apply bottom to top. At call time, the outermost wrapper (top decorator) runs first.

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#function" />

## Class decorators (`@deco` on `class`) {#class-decorators}

Passes the new class to the decorator and binds the result to the class name.

| Form | Meaning |
|---|---|
| `@deco⏎class C: ...` | Same as `C = deco(C)` after the `class` |
| `@deco(arg)⏎class C: ...` | Decorator with arguments |
| `@dataclass⏎class C: ...` | Standard library example |

```pycon
>>> def register(cls):
...     cls.registered = True
...     return cls
>>> @register
... class Plugin:
...     pass
>>> Plugin.registered
True
```

**Watch out:** A class decorator usually returns the same class after changing it. It can return any object.

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#class" />

## Any expression as decorator (`@expr`) {#any-expression}

Since Python 3.9, a decorator can be any expression: a subscript, a lambda in parentheses, or an assignment expression.

| Form | Meaning |
|---|---|
| `@handlers[0]` | Subscript |
| `@(lambda f: f)` | Lambda in parentheses |
| `@obj.method(1).other` | Attribute and call chain |
| `@(d := make())` | Assignment expression in parentheses |
| `@a if flag else b` | Conditional expression |

```pycon
>>> hooks = [lambda f: f, str]
>>> @hooks[0]
... def f():
...     return 1
>>> f()
1
>>> @(lambda fn: lambda: fn() * 2)
... def g():
...     return 21
>>> g()
42
```

**Watch out:** Before Python 3.9, only dotted names with an optional call were valid. The grammar uses `named_expression`.

<SinceBadge v="3.9" />

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#function" />
