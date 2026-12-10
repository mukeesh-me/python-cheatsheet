---
title: 'Functions: definition'
---

# Functions: definition

The `def` statement makes a function object and binds it to a name.

## Function definition (`def`) {#def}

Makes a function object from a parameter list and a body, and binds it to a name.

| Form | Meaning |
|---|---|
| `def name():` | No parameters |
| `def name(a, b):` | Positional-or-keyword parameters |
| `def name(...) -> type:` | With a return annotation |
| `def name[T](...):` | Generic function with type parameters |
| `@decorator⏎def name(...):` | Decorated definition |
| `async def name(...):` | Coroutine function |
| `def name(): ...` | One-line body |

```pycon
>>> def add(a, b):
...     return a + b
>>> add(2, 3)
5
>>> def nothing():
...     pass
>>> print(nothing())
None
```

**Watch out:** A function without a `return` statement returns `None`. The body runs only when you call the function.

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#function" />

## Docstring (`"""..."""`) {#docstring}

A string literal as the first statement of the body becomes the function's documentation.

| Form | Meaning |
|---|---|
| `"""One line."""` | One-line docstring |
| `"""Summary.⏎⏎Details."""` | Summary line, blank line, details |
| `f.__doc__` | The docstring, or `None` |
| `help(f)` | Shows the signature and the docstring |

```pycon
>>> def area(r):
...     """Return the area of a circle.
...
...     r is the radius.
...     """
...     return 3.14159 * r * r
>>> area.__doc__
'Return the area of a circle.\n\nr is the radius.\n'
```

**Watch out:** An f-string is not a docstring. Since Python 3.13, the compiler removes common leading indentation from docstrings.

<DocLink href="https://docs.python.org/3.15/glossary.html#term-docstring" />

## Return annotation (`->`, arrow) {#return-annotation}

Records the expected type of the return value after `->`.

| Form | Meaning |
|---|---|
| `def f() -> int:` | Returns an `int` |
| `def f() -> None:` | Returns nothing useful |
| `def f() -> list[str]:` | Generic type |
| `def f() -> int \| None:` | Union type |
| `def f() -> 'Node':` | A string annotation (forward reference) |

```pycon
>>> def half(x: float) -> float:
...     return x / 2
>>> half.__annotations__
{'x': <class 'float'>, 'return': <class 'float'>}
```

**Watch out:** Python does not check annotations at run time. Use a type checker for that.

<DocLink href="https://docs.python.org/3.15/glossary.html#term-function-annotation" />

## Parameter annotations (`param: type`) {#parameter-annotations}

Records the expected type of each parameter after a colon.

| Form | Meaning |
|---|---|
| `def f(x: int):` | Annotated parameter |
| `def f(x: int = 0):` | Annotated parameter with a default (spaces around `=`) |
| `def f(*args: int):` | Type of each extra positional argument |
| `def f(**kwargs: str):` | Type of each extra keyword argument's value |
| `def f(*args: *Ts):` | Unpacked type variable tuple |

```pycon
>>> def greet(name: str, times: int = 1) -> str:
...     return name * times
>>> greet.__annotations__
{'name': <class 'str'>, 'times': <class 'int'>, 'return': <class 'str'>}
```

```pycon
>>> import annotationlib
>>> def later(x: NotDefinedYet): pass
>>> annotationlib.get_annotations(later, format=annotationlib.Format.STRING)
{'x': 'NotDefinedYet'}
```

**Watch out:** Since Python 3.14, Python evaluates annotations only when code reads them. Undefined names fail at that time.

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#annotations" />

## Default parameter values (`param=value`) {#defaults}

Gives a parameter a value to use when the caller does not pass an argument.

| Form | Meaning |
|---|---|
| `def f(a, b=2):` | `b` is optional |
| `def f(a=1, b=2):` | All parameters are optional |
| `def f(a, /, b=1):` | Default for a positional-or-keyword parameter |
| `def f(*, key=None):` | Default for a keyword-only parameter |
| `f.__defaults__` | Tuple of positional defaults |
| `f.__kwdefaults__` | Dictionary of keyword-only defaults |

```pycon
>>> def power(base, exp=2):
...     return base ** exp
>>> power(3), power(3, 3)
(9, 27)
>>> power.__defaults__
(2,)
```

**Watch out:** Python evaluates each default once, at `def` time. A positional parameter without a default cannot follow one with a default.

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#function" />

## Mutable default problem (`def f(x=[])`) {#mutable-default}

A mutable default object is shared by all calls, so changes stay between calls.

| Form | Meaning |
|---|---|
| `def f(items=[]):` | Problem: one list for all calls |
| `def f(items=None):` | Fix: use `None` as a marker |
| `if items is None: items = []` | Make a new object in each call |

```pycon
>>> def add(x, items=[]):
...     items.append(x)
...     return items
>>> add(1), add(2)
([1, 2], [1, 2])
```

```pycon
>>> def add(x, items=None):
...     if items is None:
...         items = []
...     items.append(x)
...     return items
>>> add(1), add(2)
([1], [2])
```

**Watch out:** The same problem occurs with `{}`, `set()`, and other mutable objects.

<DocLink href="https://docs.python.org/3.15/tutorial/controlflow.html#tut-defaultargs" />

## Positional-only parameters (`/`, slash) {#positional-only}

Parameters before `/` accept positional arguments only. Callers cannot use their names.

| Form | Meaning |
|---|---|
| `def f(a, b, /):` | `a` and `b` are positional-only |
| `def f(a, /, b):` | `a` is positional-only; `b` is positional-or-keyword |
| `def f(a, /, *, b):` | `a` is positional-only; `b` is keyword-only |
| `def f(a=1, /):` | Positional-only with a default |

```pycon
>>> def div(a, b, /):
...     return a / b
>>> div(6, 3)
2.0
>>> div(a=6, b=3)
Traceback (most recent call last):
  ...
TypeError: div() got some positional-only arguments passed as keyword arguments: 'a, b'
```

**Watch out:** At least one parameter must come before `/`. A keyword argument with the same name goes to `**kwargs`.

<SinceBadge v="3.8" />

<DocLink href="https://docs.python.org/3.15/glossary.html#positional-only-parameter" />

## Keyword-only parameters (`*`, bare star) {#keyword-only}

Parameters after `*` or after `*args` accept keyword arguments only.

| Form | Meaning |
|---|---|
| `def f(*, a, b):` | `a` and `b` are keyword-only |
| `def f(x, *, key=None):` | `x` is positional-or-keyword; `key` is keyword-only |
| `def f(*args, sep=' '):` | After `*args`, `sep` is keyword-only |
| `def f(*, a=1, b):` | Keyword-only parameters can have defaults in any order |

```pycon
>>> def connect(host, *, timeout=10):
...     return host, timeout
>>> connect('db', timeout=5)
('db', 5)
>>> connect('db', 5)
Traceback (most recent call last):
  ...
TypeError: connect() takes 1 positional argument but 2 were given
```

**Watch out:** A bare `*` must have at least one named parameter after it. `def f(*):` is a `SyntaxError`.

<DocLink href="https://docs.python.org/3.15/glossary.html#keyword-only-parameter" />

## Variable positional parameter (`*args`) {#args}

Collects all extra positional arguments into a tuple.

| Form | Meaning |
|---|---|
| `def f(*args):` | Any number of positional arguments |
| `def f(a, *args):` | One required, then any number |
| `def f(*args, key):` | `key` is keyword-only |
| `def f(*args: int):` | Annotation for each item |

```pycon
>>> def total(*nums):
...     return sum(nums)
>>> total(), total(1, 2, 3)
(0, 6)
>>> def show(*args):
...     return args
>>> show(1, 'a')
(1, 'a')
```

**Watch out:** The name `args` is a convention only. The `*` makes the parameter variadic.

<DocLink href="https://docs.python.org/3.15/tutorial/controlflow.html#tut-arbitraryargs" />

## Variable keyword parameter (`**kwargs`) {#kwargs}

Collects all extra keyword arguments into a new dictionary.

| Form | Meaning |
|---|---|
| `def f(**kwargs):` | Any number of keyword arguments |
| `def f(a, **kwargs):` | One named parameter, then any keywords |
| `def f(*args, **kwargs):` | Accept all arguments |
| `def f(**kwargs: str):` | Annotation for each value |

```pycon
>>> def tag(name, **attrs):
...     return name, attrs
>>> tag('a', href='/', id='x')
('a', {'href': '/', 'id': 'x'})
```

**Watch out:** `**kwargs` must be the last parameter. The dictionary keeps the order of the arguments in the call.

<DocLink href="https://docs.python.org/3.15/tutorial/controlflow.html#tut-keywordargs" />

## Full parameter order {#parameter-order}

Parameter kinds must appear in a fixed order. Each kind is optional.

| Form | Meaning |
|---|---|
| `def f(pos, /, pos_or_kw, *args, kw, **kwargs):` | All five kinds, in the only valid order |
| `pos` (before `/`) | 1. Positional-only |
| `pos_or_kw` | 2. Positional-or-keyword |
| `*args` or `*` | 3. Variable positional, or a bare `*` marker |
| `kw` (after `*`) | 4. Keyword-only |
| `**kwargs` | 5. Variable keyword |

```pycon
>>> def f(a, b=2, /, c=3, *args, d, e=5, **kwargs):
...     return a, b, c, args, d, e, kwargs
>>> f(1, d=4)
(1, 2, 3, (), 4, 5, {})
>>> f(1, 2, 3, 9, 9, d=4, z=0)
(1, 2, 3, (9, 9), 4, 5, {'z': 0})
```

**Watch out:** Among positional parameters, those with defaults come last. Keyword-only parameters can mix defaults freely.

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#function" />

## Type parameters (`def f[T]`, generic function) {#type-parameters}

Declares type variables in square brackets after the function name.

| Form | Meaning |
|---|---|
| `def f[T](x: T) -> T:` | Type variable `T` |
| `def f[T: Base](x: T):` | Bound: `T` must be a subtype of `Base` |
| `def f[T: (int, str)](x: T):` | Constraints: `T` is exactly one of the listed types |
| `def f[T = int](x: T):` | Default type <SinceBadge v="3.13" /> |
| `def f[*Ts](*args: *Ts):` | Type variable tuple |
| `def f[**P](fn: Callable[P, R]):` | Parameter specification |

```pycon
>>> def first[T](items: list[T]) -> T:
...     return items[0]
>>> first([1, 2])
1
>>> first.__type_params__
(T,)
```

**Watch out:** A type parameter without a default cannot follow one with a default. Python does not check the types at run time.

<SinceBadge v="3.12" />

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#generic-functions" />
