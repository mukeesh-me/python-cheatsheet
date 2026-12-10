---
title: Built-in constants
---

# Built-in constants

Names that are always available. `True`, `False`, `None`, and `__debug__` are keywords: you cannot assign to them.

## `True` {#true}

The true value of type `bool`. It is a subclass of `int` with value 1.

| Form | Meaning |
|---|---|
| `True` | The true `bool`. It equals `1`. |
| `bool(x)` | Truth value of `x` |
| `True + True` | `2`, because `bool` is an `int` |

```pycon
>>> True == 1, isinstance(True, int)
(True, True)
>>> True + True, sum([True, False, True])
(2, 2)
>>> bool([]), bool('a')
(False, True)
```

**Watch out:** `1 == True` is true, so `{1, True}` has one item. Do not use `x == True` as a test: write `if x:`.

<DocLink href="https://docs.python.org/3.15/builtins/constants.html#True" />

## `False` {#false}

The false value of type `bool`. It is a subclass of `int` with value 0.

| Form | Meaning |
|---|---|
| `False` | The only false `bool` |
| `0`, `0.0`, `''`, `[]`, `{}`, `None` | Other values that count as false in a test |

```pycon
>>> False == 0, False + 1
(True, 1)
>>> [bool(x) for x in (0, 0.0, '', [], {}, None)]
[False, False, False, False, False, False]
```

**Watch out:** `bool` cannot have new subclasses. `True` and `False` are the only two instances.

<DocLink href="https://docs.python.org/3.15/builtins/constants.html#False" />

## `None` {#none}

The single value of type `NoneType`. It means "no value".

| Form | Meaning |
|---|---|
| `None` | Result of a function without `return` |
| `x is None` | Test for `None`. Use `is`, not `==`. |
| `x is not None` | Test that a value exists |

```pycon
>>> def f(): pass
>>> f() is None, bool(None), type(None)
(True, False, <class 'NoneType'>)
>>> print(None)
None
```

**Watch out:** A bare `return`, and a function that ends without `return`, give `None`. Many in-place methods, such as `list.sort()`, also return `None`.

<DocLink href="https://docs.python.org/3.15/builtins/constants.html#None" />

## `NotImplemented` {#notimplemented}

A special value that a binary operator method returns, to say "I do not handle this operand type".

| Form | Meaning |
|---|---|
| `return NotImplemented` | In `__eq__()`, `__add__()`, `__lt__()`, and similar. Python then tries the other operand. |
| `NotImplementedError` | An exception, not this value. Raise it in an abstract method. |
| `bool(NotImplemented)` | Raises `TypeError` <SinceBadge v="3.14" /> |

```pycon
>>> class A:
...     def __eq__(self, other): return NotImplemented
>>> A() == 1, A() == A()
(False, False)
>>> A() < 1
Traceback (most recent call last):
  ...
TypeError: '<' not supported between instances of 'A' and 'int'
>>> bool(NotImplemented)
Traceback (most recent call last):
  ...
TypeError: NotImplemented should not be used in a boolean context
```

**Watch out:** Do not write `raise NotImplemented`: it raises `TypeError`. Boolean use was deprecated in 3.9. It raises `TypeError` since 3.14.

<DocLink href="https://docs.python.org/3.15/builtins/constants.html#NotImplemented" />

## `Ellipsis` {#ellipsis}

A single object of type `ellipsis`. The literal `...` is another way to write it.

| Form | Meaning |
|---|---|
| `...` | The literal for `Ellipsis` |
| `def f(): ...` | Placeholder for a body, like `pass` |
| `a[..., 0]` | Slice marker in NumPy-style indexing |
| `Callable[..., int]` | "Any arguments" in a type hint |

```pycon
>>> ... is Ellipsis, repr(...)
(True, 'Ellipsis')
>>> type(...)
<class 'ellipsis'>
>>> class Base:
...     def run(self): ...
>>> Base().run() is None
True
```

**Watch out:** The built-in types do not give `...` a special meaning. Libraries decide what it means.

<DocLink href="https://docs.python.org/3.15/builtins/constants.html#Ellipsis" />

## `__debug__` {#debug}

A `bool` that is `True` unless Python runs with `-O`. It controls `assert` statements.

| Form | Meaning |
|---|---|
| `__debug__` | `True` in a normal run. `False` with `python -O`. |
| `python -O` | Remove `assert` statements and code under `if __debug__:` |
| `python -OO` | Same as `-O`, and remove docstrings |

```pycon
>>> __debug__
True
>>> __debug__ = False
Traceback (most recent call last):
  ...
SyntaxError: cannot assign to __debug__
```

**Watch out:** The compiler fixes the value at start, so you cannot change it. Do not use `assert` to check user input.

<DocLink href="https://docs.python.org/3.15/builtins/constants.html#debug__" />

## `quit` {#quit}

An object from the `site` module. Calling it raises `SystemExit`. It is for the interactive prompt.

| Form | Meaning |
|---|---|
| `quit()` | Close `sys.stdin`, then raise `SystemExit` |
| `quit(code)` | Same, with an exit code |

```python norun
# closes standard input, so it is not safe to run in a test
quit()
```

**Watch out:** `site` adds `quit` only if it runs. With `python -S`, the name is missing. In programs, use `sys.exit()`.

<DocLink href="https://docs.python.org/3.15/builtins/constants.html#quit" />

## `exit` {#exit}

An object from the `site` module. It is the same kind of object as `quit`, with another name.

| Form | Meaning |
|---|---|
| `exit()` | Close `sys.stdin`, then raise `SystemExit` |
| `exit(code)` | Same, with an exit code |

```python norun
# closes standard input, so it is not safe to run in a test
exit(2)
```

**Watch out:** Use `sys.exit()` in scripts, because it does not depend on `site`.

<DocLink href="https://docs.python.org/3.15/builtins/constants.html#exit" />

## `copyright` {#copyright}

An object from the `site` module. Calling it prints the copyright notice. Printing the object shows a hint.

| Form | Meaning |
|---|---|
| `copyright()` | Print the copyright holders of Python |
| `copyright` | Its repr: the notice text |

```python norun
# prints a long notice
copyright()
```

**Watch out:** `site` adds this name, so it can be missing in an embedded or `-S` run.

<DocLink href="https://docs.python.org/3.15/builtins/constants.html#copyright" />

## `credits` {#credits}

An object from the `site` module. Calling it prints thanks to the people who support Python.

| Form | Meaning |
|---|---|
| `credits()` | Print the credits text |

```python norun
# prints the credits text
credits()
```

**Watch out:** `site` adds this name, so it can be missing in an embedded or `-S` run.

<DocLink href="https://docs.python.org/3.15/builtins/constants.html#credits" />

## `license` {#license}

An object from the `site` module. Calling it shows the full license text of Python in a pager.

| Form | Meaning |
|---|---|
| `license()` | Show the license text, one screen at a time |
| `license` | Its repr: a hint to call `license()` |

```python norun
# opens an interactive pager that waits for keys
license()
```

**Watch out:** `site` adds this name, so it can be missing in an embedded or `-S` run.

<DocLink href="https://docs.python.org/3.15/builtins/constants.html#license" />
