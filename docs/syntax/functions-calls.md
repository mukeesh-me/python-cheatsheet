---
title: 'Functions: calls'
---

# Functions: calls

A call passes arguments to a function by position, by keyword, or by unpacking an iterable or a mapping.

## Positional and keyword arguments (`f(a, b=1)`) {#positional-keyword}

Passes arguments by position, or by parameter name with `name=value`.

| Form | Meaning |
|---|---|
| `f()` | No arguments |
| `f(1, 2)` | Positional arguments, matched left to right |
| `f(a=1, b=2)` | Keyword arguments, matched by name, in any order |
| `f(1, b=2)` | Positional first, then keyword |
| `f(1, 2,)` | Trailing comma is allowed |
| `f(x for x in data)` | A generator expression as the only argument |
| `f(y := 10)` | Assignment expression as an argument |
| `obj.method(1)` | Method call; `obj` becomes the first parameter |

```pycon
>>> def box(w, h, label='box'):
...     return f'{label}:{w}x{h}'
>>> box(2, 3), box(h=3, w=2, label='A'), box(2, h=5)
('box:2x3', 'A:2x3', 'box:2x5')
>>> sum(n * n for n in range(4))
14
>>> box(2)
Traceback (most recent call last):
  ...
TypeError: box() missing 1 required positional argument: 'h'
```

**Watch out:** A parameter cannot get a value twice. `box(2, w=1)` raises `TypeError`. Positional-only parameters reject keyword arguments.

<DocLink href="https://docs.python.org/3.15/reference/expressions.html#calls" />

## Star unpacking (`*iterable`) {#star-unpacking}

Prefix an iterable with `*` to pass each of its items as a separate positional argument.

| Form | Meaning |
|---|---|
| `f(*args)` | Items of `args` become positional arguments |
| `f(1, *args)` | Fixed arguments, then unpacked items |
| `f(*a, *b)` | Several unpackings in one call |
| `f(*a, 9, *b)` | Unpacking and plain arguments in any order |
| `f(*range(3))` | Any iterable works: `range`, string, generator |
| `f(*args, key=1)` | Keyword argument after the unpacking |

```pycon
>>> def show(*items):
...     return items
>>> show(*[1, 2], 3, *'ab')
(1, 2, 3, 'a', 'b')
>>> show(*range(3), *{'k': 0})
(0, 1, 2, 'k')
>>> list(map(pow, *zip((2, 3), (4, 2))))
[8, 16]
```

**Watch out:** Python reads the whole iterable before the call starts. A generator is used up after that. A non-iterable raises `TypeError`.

<DocLink href="https://docs.python.org/3.15/reference/expressions.html#calls" />

## Double star unpacking (`**mapping`) {#double-star-unpacking}

Prefix a mapping with `**` to pass each key and value as a keyword argument.

| Form | Meaning |
|---|---|
| `f(**kw)` | Each key of `kw` becomes a keyword argument |
| `f(a=1, **kw)` | Keyword arguments, then unpacked mapping |
| `f(**kw, a=1)` | Unpacked mapping, then keyword argument |
| `f(**a, **b)` | Several mappings in one call |
| `f(1, *args, **kw)` | Positional, star unpacking, and double star unpacking |

```pycon
>>> def link(url, text='', **attrs):
...     return url, text, attrs
>>> opts = {'text': 'home', 'id': 'a1'}
>>> link('/', **opts)
('/', 'home', {'id': 'a1'})
>>> link('/', **opts, **{'class': 'nav'})
('/', 'home', {'id': 'a1', 'class': 'nav'})
>>> dict(**{'a': 1}, a=2)
Traceback (most recent call last):
  ...
TypeError: dict() got multiple values for keyword argument 'a'
```

**Watch out:** Keys must be strings. A key that repeats a keyword argument raises `TypeError`, even across two mappings.

<DocLink href="https://docs.python.org/3.15/reference/expressions.html#calls" />

## Mixed argument forms (`f(1, *a, k=2, **d)`) {#mixed}

One call can combine all four kinds of argument. Python collects them into one positional list and one keyword dictionary.

| Form | Meaning |
|---|---|
| `f(1, 2, k=3)` | Positional, then keyword |
| `f(1, *a, k=2)` | Positional, unpacking, keyword |
| `f(*a, k=2, *b)` | A star unpacking can follow a keyword argument |
| `f(k=2, *a, **d)` | Keyword, unpacking, double star unpacking |
| `f(**d, k=2)` | Keyword argument after `**` |
| `f(*a, **d)` | Forward all arguments to another function |

```pycon
>>> def f(*args, **kwargs):
...     return args, kwargs
>>> f(1, *[2, 3], k=4, **{'m': 5})
((1, 2, 3), {'k': 4, 'm': 5})
>>> f(k=1, *[7, 8])
((7, 8), {'k': 1})
```

```pycon
>>> def log(*args, **kwargs):
...     return print(*args, **kwargs)
>>> log('a', 'b', sep='-')
a-b
```

**Watch out:** `f(k=1, *a)` is valid, but Python still places the unpacked items before the keyword arguments. Avoid it for clarity.

<DocLink href="https://docs.python.org/3.15/reference/expressions.html#calls" />

## Argument order rules (positional before keyword) {#argument-order}

Plain positional arguments cannot follow keyword arguments. No `*` unpacking can follow a `**` unpacking.

| Form | Meaning |
|---|---|
| `f(1, 2, a=3)` | Valid: positional before keyword |
| `f(a=3, 1)` | `SyntaxError`: positional argument follows keyword argument |
| `f(**d, 1)` | `SyntaxError`: positional argument follows keyword argument unpacking |
| `f(**d, *a)` | `SyntaxError`: iterable argument unpacking follows keyword argument unpacking |
| `f(*a, k=1, **d)` | Valid: `*`, then keyword, then `**` |
| `f(**d, k=1)` | Valid: keyword argument after `**` |

```pycon
>>> compile('f(a=1, 2)', '<s>', 'eval')
Traceback (most recent call last):
  ...
SyntaxError: positional argument follows keyword argument
>>> compile('f(**{}, *[])', '<s>', 'eval')
Traceback (most recent call last):
  ...
SyntaxError: iterable argument unpacking follows keyword argument unpacking
```

**Watch out:** Python checks order at compile time. Python evaluates arguments left to right, and does not check names against parameters until the call.

<DocLink href="https://docs.python.org/3.15/reference/expressions.html#calls" />
