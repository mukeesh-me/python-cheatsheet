---
title: 'Type hint syntax'
---

# Type hint syntax

Annotations, type aliases, and type parameters. Python stores type hints but does not enforce them.

## Variable annotations (`name: type`) {#variable-annotations}

Records the expected type of a variable, with or without a value.

| Form | Meaning |
|---|---|
| `x: int` | Annotation only; no value is bound |
| `x: int = 0` | Annotation and assignment |
| `self.x: int = 0` | Annotated attribute target |
| `x: 'Node'` | String annotation (forward reference) |
| `x: ClassVar[int] = 0` | Class variable (from `typing`) |
| `x: Final = 1` | Constant, for type checkers (from `typing`) |
| `__annotations__` | Dictionary of annotations of a module or class |

```pycon
>>> class Config:
...     debug: bool
...     level: int = 1
>>> Config.__annotations__
{'debug': <class 'bool'>, 'level': <class 'int'>}
>>> hasattr(Config, 'debug')
False
```

**Watch out:** Python does not store annotations of local variables in functions. A bare annotation makes no attribute.

<DocLink href="https://docs.python.org/3.15/reference/simple_stmts.html#annassign" />

## Parameter and return annotations (`->`) {#function-annotations}

Annotates each parameter after a colon and the return value after an arrow.

| Form | Meaning |
|---|---|
| `def f(x: int):` | Annotated parameter |
| `def f(x: int = 0):` | Annotated parameter with a default |
| `def f(*args: int, **kw: str):` | Annotate extra arguments by element type |
| `def f() -> str:` | Return annotation |
| `def f() -> None:` | Returns nothing useful |
| `f.__annotations__` | Dictionary of the annotations |
| `lambda` | Cannot carry annotations |

```pycon
>>> def scale(x: float, k: int = 2) -> float:
...     return x * k
>>> scale.__annotations__
{'x': <class 'float'>, 'k': <class 'int'>, 'return': <class 'float'>}
```

**Watch out:** Python does not check the annotations. A call with wrong types still runs.

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#annotations" />

## Union types (`X | Y`) {#union-syntax}

Writes "either type" with the `|` operator. `X | None` marks an optional value.

| Form | Meaning |
|---|---|
| `int \| str` | Either type |
| `int \| None` | A value or `None` |
| `list[int] \| None` | Works with generic types |
| `'A' \| 'B'` | Fails: strings do not support `\|` |
| `typing.Union[int, str]` | Older form, same meaning |
| `typing.Optional[int]` | Older form of `int \| None` |
| `isinstance(x, int \| str)` | A union also works in `isinstance()` |

```pycon
>>> def parse(s: str) -> int | None:
...     return int(s) if s.isdigit() else None
>>> parse('7'), parse('x')
(7, None)
>>> isinstance(3, int | str), isinstance(3.5, int | str)
(True, False)
>>> (int | str).__args__
(<class 'int'>, <class 'str'>)
```

**Watch out:** `A | B` needs real objects at run time. Put a forward reference in quotes as a whole: `'A | B'`.

<SinceBadge v="3.10" />

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#types-union" />

## Generic subscripts (`list[int]`) {#generic-subscripts}

Subscripting a class gives a generic alias that names the type of its items.

| Form | Meaning |
|---|---|
| `list[int]` | List of `int` |
| `dict[str, int]` | Dictionary with `str` keys and `int` values |
| `set[str]`, `frozenset[int]` | Sets |
| `tuple[int, str]` | Fixed-length tuple |
| `tuple[int, ...]` | Tuple of any length |
| `tuple[()]` | Empty tuple |
| `type[C]` | The class `C` or a subclass |
| `Callable[[int], str]` | Callable (from `collections.abc`) |
| `Callable[..., int]` | Callable with any parameters |
| `Iterable[int]`, `Mapping[str, int]` | Abstract collections (from `collections.abc`) |

```pycon
>>> from collections.abc import Callable
>>> list[int], dict[str, list[int]]
(list[int], dict[str, list[int]])
>>> Callable[[int], str].__args__
(<class 'int'>, <class 'str'>)
>>> list[int]([1, 2])
[1, 2]
```

**Watch out:** The alias does not check item types. `list[int](['a'])` works.

<SinceBadge v="3.9" />

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#types-genericalias" />

## Type statement (`type`) {#type-statement}

Defines a type alias. The value is evaluated only when you read `__value__`, so forward references work.

| Form | Meaning |
|---|---|
| `type Name = int` | Simple alias |
| `type Name = list[int] \| None` | Alias for a compound type |
| `type Name[T] = list[T]` | Generic alias |
| `type Name[T: int, *Ts, **P] = ...` | With bounds, `*Ts`, and `**P` |
| `type Tree = list[Tree]` | Recursive alias |
| `Name.__value__` | The aliased type |
| `Name.__type_params__` | Tuple of type parameters |
| `Name[int]` | Specialize a generic alias |

```pycon
>>> type Number = int | float
>>> Number.__value__
int | float
>>> type Pair[T] = tuple[T, T]
>>> Pair[int].__origin__ is Pair
True
>>> type Tree = list[Tree]
>>> Tree.__value__.__args__[0] is Tree
True
```

**Watch out:** `type` is a soft keyword. A statement that starts with `type` and a name is a type alias; `type = 3` still works. A `type` alias is not a class: `isinstance(x, Number)` fails.

<SinceBadge v="3.12" />

<DocLink href="https://docs.python.org/3.15/reference/simple_stmts.html#type" />

## Type parameters (`def f[T]`, `class C[T]`) {#type-parameters}

Declares type variables in square brackets after the name of a function, class, or alias.

| Form | Meaning |
|---|---|
| `def f[T](x: T) -> T:` | Generic function |
| `class C[T]:` | Generic class |
| `type A[T] = list[T]` | Generic alias |
| `def f[T, U](a: T, b: U):` | Several type parameters |
| `class C[T](Base[T]):` | Use the parameter in the bases |
| `f.__type_params__` | Tuple of the type parameter objects |
| `class C(Generic[T]):` | Older form with `typing.TypeVar` |

```pycon
>>> def first[T](items: list[T]) -> T:
...     return items[0]
>>> first([3, 4])
3
>>> first.__type_params__
(T,)
>>> class Stack[T]:
...     def __init__(self): self.items: list[T] = []
>>> Stack[int].__origin__ is Stack
True
```

**Watch out:** The type parameter exists only in the annotation scope of that definition. You cannot use `T` outside it.

<SinceBadge v="3.12" />

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#type-params" />

## Bounds and constraints (`T: int`, `T: (int, str)`) {#bounds-constraints}

Limits a type parameter to a subtype of one type, or to one of several exact types.

| Form | Meaning |
|---|---|
| `def f[T: int]():` | Bound: `T` is `int` or a subclass |
| `def f[T: (int, str)]():` | Constraints: `T` is exactly `int` or `str` |
| `class C[T: Hashable]:` | Bound on a class parameter |
| `type A[T: int] = list[T]` | Bound on an alias parameter |
| `T.__bound__` | The bound, or `None` |
| `T.__constraints__` | Tuple of constraints, or `()` |

```pycon
>>> def biggest[T: (int, str)](a: T, b: T) -> T:
...     return max(a, b)
>>> T = biggest.__type_params__[0]
>>> T.__constraints__, T.__bound__
((<class 'int'>, <class 'str'>), None)
>>> def clip[N: float](x: N) -> N: return x
>>> clip.__type_params__[0].__bound__
<class 'float'>
```

**Watch out:** Python reads bounds only when you access `__bound__`. A type checker enforces them, Python does not.

<SinceBadge v="3.12" />

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#generic-functions" />

## Type parameter defaults (`T = int`) {#type-param-defaults}

Gives a type parameter a default type, used when a checker or caller supplies no argument.

| Form | Meaning |
|---|---|
| `def f[T = int]():` | Default for a type variable |
| `class C[T: int = int]:` | Bound and default |
| `class C[*Ts = *tuple[int, str]]:` | Default for a type variable tuple |
| `class C[**P = [int, str]]:` | Default for a parameter specification |
| `type A[T = int] = list[T]` | Default in an alias |
| `T.__default__` | The default |
| `T.has_default()` | Test for a default |

```pycon
>>> class Box[T = int]: pass
>>> T = Box.__type_params__[0]
>>> T.__default__, T.has_default()
(<class 'int'>, True)
>>> def f[T = int, U](): pass
Traceback (most recent call last):
  ...
SyntaxError: non-default type parameter 'U' follows default type parameter
```

**Watch out:** Parameters with a default must come after all parameters without one.

<SinceBadge v="3.13" />

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#type-params" />

## Variadic type parameters (`*Ts`, `**P`) {#variadic-type-parameters}

`*Ts` stands for any number of types. `**P` stands for the parameters of a callable.

| Form | Meaning |
|---|---|
| `def f[*Ts](*args: *Ts):` | Type variable tuple for `*args` |
| `class C[*Ts]:` | Generic class over several types |
| `tuple[int, *Ts]` | Unpack `Ts` inside a subscript |
| `def f[**P, R](fn: Callable[P, R]) -> Callable[P, R]:` | Keep the parameters of a callable |
| `def f(*args: P.args, **kwargs: P.kwargs):` | Forward the arguments of `P` |
| `Callable[Concatenate[int, P], R]` | Add a leading parameter (from `typing`) |

```pycon
>>> from collections.abc import Callable
>>> def logged[**P, R](fn: Callable[P, R]) -> Callable[P, R]:
...     def inner(*args: P.args, **kwargs: P.kwargs) -> R:
...         return fn(*args, **kwargs)
...     return inner
>>> logged(len)([1, 2])
2
>>> type(logged.__type_params__[0]).__name__
'ParamSpec'
```

**Watch out:** `*Ts` is `typing.TypeVarTuple`. `**P` is `typing.ParamSpec`. At run time both are plain objects.

<SinceBadge v="3.12" />

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#type-params" />

## Annotation evaluation (`annotationlib`, lazy annotations) {#annotation-evaluation}

Since Python 3.14, Python evaluates annotations only when code reads them. It does not evaluate them at definition time.

| Form | Meaning |
|---|---|
| `def f(x: Later):` | No error at definition, even if `Later` is undefined |
| `f.__annotations__` | Evaluates now; raises `NameError` for an undefined name |
| `annotationlib.get_annotations(f)` | Read annotations in a chosen format |
| `format=Format.VALUE` | Real objects (the default) |
| `format=Format.FORWARDREF` | `ForwardRef` objects for undefined names |
| `format=Format.STRING` | Source text of each annotation |
| `from __future__ import annotations` | Store all annotations as strings (older, still accepted) |
| `typing.get_type_hints(f)` | Resolve annotations, including strings |

```pycon
>>> import annotationlib
>>> def f(x: Later) -> int: ...
>>> annotationlib.get_annotations(f, format=annotationlib.Format.STRING)
{'x': 'Later', 'return': 'int'}
>>> f.__annotations__
Traceback (most recent call last):
  ...
NameError: name 'Later' is not defined
```

```pycon
>>> class Node:
...     def next(self) -> Node: ...
>>> Node.next.__annotations__['return'] is Node
True
```

**Watch out:** Quotes around forward references are no longer needed in 3.14 and later. Older versions still need them.

<SinceBadge v="3.14" />

<DocLink href="https://docs.python.org/3.15/library/annotationlib.html#annotationlib.get_annotations" />

## Common names from `typing` (`typing`) {#typing-names}

The `typing` module holds names that type checkers read. Most are plain objects at run time.

| Form | Meaning |
|---|---|
| [`Any`](https://docs.python.org/3.15/library/typing.html#typing.Any) | Any type; checkers allow every operation |
| [`Optional[X]`](https://docs.python.org/3.15/library/typing.html#typing.Optional) | Older form of `X \| None` |
| [`Union[X, Y]`](https://docs.python.org/3.15/library/typing.html#typing.Union) | Older form of `X \| Y` |
| [`Literal['a', 1]`](https://docs.python.org/3.15/library/typing.html#typing.Literal) | Only the listed values |
| [`Final`](https://docs.python.org/3.15/library/typing.html#typing.Final) | Name must not be rebound |
| [`ClassVar[X]`](https://docs.python.org/3.15/library/typing.html#typing.ClassVar) | Attribute belongs to the class, not instances |
| [`Annotated[X, meta]`](https://docs.python.org/3.15/library/typing.html#typing.Annotated) | Type `X` with extra metadata |
| [`TypedDict`](https://docs.python.org/3.15/library/typing.html#typing.TypedDict) | Dictionary with fixed string keys |
| [`NamedTuple`](https://docs.python.org/3.15/library/typing.html#typing.NamedTuple) | Tuple subclass with named, typed fields |
| [`Protocol`](https://docs.python.org/3.15/library/typing.html#typing.Protocol) | Structural type: matches by methods |
| [`Generic[T]`](https://docs.python.org/3.15/library/typing.html#typing.Generic) | Base class for generics, older form of `class C[T]` |
| [`TypeVar`](https://docs.python.org/3.15/library/typing.html#typing.TypeVar) | Type variable object, made by `[T]` syntax |
| [`ParamSpec`](https://docs.python.org/3.15/library/typing.html#typing.ParamSpec) | Parameter specification, made by `[**P]` |
| [`TypeVarTuple`](https://docs.python.org/3.15/library/typing.html#typing.TypeVarTuple) | Variadic type variable, made by `[*Ts]` |
| [`TypeAlias`](https://docs.python.org/3.15/library/typing.html#typing.TypeAlias) | Marks an alias; the `type` statement replaces it |
| [`Self`](https://docs.python.org/3.15/library/typing.html#typing.Self) | The class of the current instance |
| [`Never`](https://docs.python.org/3.15/library/typing.html#typing.Never) | A type with no values |
| [`NoReturn`](https://docs.python.org/3.15/library/typing.html#typing.NoReturn) | A function that never returns |
| [`LiteralString`](https://docs.python.org/3.15/library/typing.html#typing.LiteralString) | A `str` made from literals |
| [`Required`](https://docs.python.org/3.15/library/typing.html#typing.Required), [`NotRequired`](https://docs.python.org/3.15/library/typing.html#typing.NotRequired), [`ReadOnly`](https://docs.python.org/3.15/library/typing.html#typing.ReadOnly) | Key markers inside a `TypedDict` |
| [`TypeGuard`](https://docs.python.org/3.15/library/typing.html#typing.TypeGuard), [`TypeIs`](https://docs.python.org/3.15/library/typing.html#typing.TypeIs) | Return types of functions that narrow a type |
| [`Unpack`](https://docs.python.org/3.15/library/typing.html#typing.Unpack) | Long form of `*Ts` in a subscript |
| [`Concatenate`](https://docs.python.org/3.15/library/typing.html#typing.Concatenate) | Prepend parameters to a `ParamSpec` |
| [`NewType`](https://docs.python.org/3.15/library/typing.html#typing.NewType) | Distinct type for checkers, based on another type |
| [`cast(T, x)`](https://docs.python.org/3.15/library/typing.html#typing.cast) | Tell a checker the type of `x`; returns `x` |
| [`overload`](https://docs.python.org/3.15/library/typing.html#typing.overload) | Decorator that declares several signatures |
| [`override`](https://docs.python.org/3.15/library/typing.html#typing.override) | Decorator that marks a method as overriding a base method |
| [`final`](https://docs.python.org/3.15/library/typing.html#typing.final) | Decorator that blocks overriding or subclassing |
| [`TYPE_CHECKING`](https://docs.python.org/3.15/library/typing.html#typing.TYPE_CHECKING) | `False` at run time, `True` for checkers |
| [`get_type_hints()`](https://docs.python.org/3.15/library/typing.html#typing.get_type_hints) | Resolve the annotations of an object |

```pycon
>>> from typing import Literal, Optional, TYPE_CHECKING
>>> def mode(m: Literal['r', 'w']) -> Optional[int]: ...
>>> mode.__annotations__['m']
typing.Literal['r', 'w']
>>> TYPE_CHECKING
False
```

**Watch out:** `List`, `Dict`, `Tuple`, and `Set` from `typing` are old aliases. Use `list`, `dict`, `tuple`, and `set` instead.

<DocLink href="https://docs.python.org/3.15/library/typing.html#module-typing" />
