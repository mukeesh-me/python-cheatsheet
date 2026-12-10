---
title: 'Exceptions'
---

# Exceptions

The `try` statement handles errors. The `raise` and `assert` statements signal them.

## Try and except (`try`, `except`) {#try-except}

Runs a block and catches exceptions of a named type. Other exceptions pass through.

| Form | Meaning |
|---|---|
| `try:⏎    ...⏎except E:⏎    ...` | Catch `E` and its subclasses |
| `except E as e:` | Also bind the exception object to `e` |
| `except E1:⏎ ...⏎except E2:⏎ ...` | Several clauses; the first match runs |
| `except (E1, E2):` | One clause for several types |
| `except:` | Catch every exception |
| `try: ... finally: ...` | No `except` clause; see `finally` |

```pycon
>>> try:
...     int('x')
... except ValueError:
...     print('not a number')
not a number
```

**Watch out:** Python tests clauses from top to bottom. Put a subclass before its base class, or the subclass clause never runs.

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#try" />

## Multiple except clauses (`except (A, B)`) {#except-multiple}

Handles different exception types in different ways, or several types in the same way.

| Form | Meaning |
|---|---|
| `except (A, B):` | Parenthesized tuple of types |
| `except (A, B) as e:` | Tuple with a name |
| `except A:⏎except B:` | Separate handlers for each type |
| `except E:` where `E` is a variable | Any expression that gives a class or tuple |

```pycon
>>> def parse(s):
...     try:
...         return int(s)
...     except (TypeError, ValueError):
...         return None
...     except OverflowError:
...         return -1
>>> parse('7'), parse('x'), parse(None)
(7, None, None)
```

**Watch out:** Only one `except` clause runs for one exception. A list is not a tuple: `except [A, B]` fails when it runs.

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#except" />

## Except without parentheses (`except A, B:`) {#except-no-parens}

Lists several exception types with no parentheses. The form cannot bind a name.

| Form | Meaning |
|---|---|
| `except A, B:` | Same as `except (A, B):` |
| `except A, B, C:` | Any number of types |
| `except A, B as e:` | Syntax error: add parentheses |
| `except (A, B) as e:` | Correct form with `as` |
| `except* A, B:` | Allowed with `except*` too |

```pycon
>>> try:
...     {}['k']
... except KeyError, IndexError:
...     print('missing')
missing
```

```pycon
>>> compile("try: pass\nexcept A, B as e: pass", "s", "exec")
Traceback (most recent call last):
  ...
SyntaxError: multiple exception types must be parenthesized when using 'as'
```

**Watch out:** In Python 3.13 and earlier, `except A, B:` is a syntax error. Use parentheses in code that must run there.

<SinceBadge v="3.14" />

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#except" />

## Bind the exception (`except E as e`) {#except-as}

Binds the caught exception object to a name, for the length of the `except` block.

| Form | Meaning |
|---|---|
| `except E as e:` | Name `e` holds the exception |
| `e.args` | Tuple of the constructor arguments |
| `str(e)` | Message text |
| `e.__traceback__` | Traceback object |
| `e.__cause__`, `e.__context__` | Linked exceptions |

```pycon
>>> try:
...     [][1]
... except IndexError as e:
...     print(e.args)
('list index out of range',)
>>> e
Traceback (most recent call last):
  ...
NameError: name 'e' is not defined
```

**Watch out:** Python deletes `e` when the block ends. Copy it to another name to keep it.

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#except" />

## Bare except (`except:`) {#bare-except}

Catches every exception, also `KeyboardInterrupt` and `SystemExit`. It must be the last clause.

| Form | Meaning |
|---|---|
| `except:` | Catch all, no name |
| `except BaseException as e:` | Same, with a name |
| `except Exception as e:` | Normal errors only (best choice) |

```pycon
>>> try:
...     raise KeyboardInterrupt
... except Exception:
...     print('no')
... except:
...     print('bare clause caught it')
bare clause caught it
```

**Watch out:** `except Exception` does not catch `KeyboardInterrupt`, `SystemExit`, or `GeneratorExit`. A bare `except:` before another clause is a syntax error.

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#except" />

## Else clause (`try`/`else`) {#else}

The `else` block runs when the `try` block ends with no exception.

| Form | Meaning |
|---|---|
| `try: ...⏎except E: ...⏎else: ...` | `else` after all `except` clauses |
| `try: ...⏎except E: ...⏎else: ...⏎finally: ...` | `else` before `finally` |

```pycon
>>> try:
...     n = int('5')
... except ValueError:
...     print('bad')
... else:
...     print('ok', n)
ok 5
```

**Watch out:** Exceptions in the `else` block are not caught by the same `try`. An `else` clause needs at least one `except` clause.

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#except-else" />

## Finally clause (`finally`) {#finally}

The `finally` block always runs, after an exception, a `return`, `break`, or normal end.

| Form | Meaning |
|---|---|
| `try: ...⏎finally: ...` | Clean-up with no `except` clause |
| `try: ...⏎except E: ...⏎finally: ...` | Handle, then clean up |
| `try: ...⏎except: ...⏎else: ...⏎finally: ...` | All four clauses, in this order |

```pycon
>>> def f():
...     try:
...         return 'try'
...     finally:
...         print('cleanup')
>>> f()
cleanup
'try'
```

```python norun
# A SyntaxWarning since 3.14 (PEP 765): return in finally hides the exception
def f():
    try:
        raise ValueError
    finally:
        return 1   # also: break, continue
```

**Watch out:** `return`, `break`, or `continue` in `finally` discards any active exception. Since Python 3.14 this gives a `SyntaxWarning`.

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#finally" />

## Exception group handling (`except*`, exception group) {#except-star}

Handles the members of an exception group by type. Several `except*` clauses can run for one group.

| Form | Meaning |
|---|---|
| `except* E:` | Handle members that match `E` |
| `except* (A, B):` | Handle members of several types |
| `except* E as eg:` | `eg` is a group of the matching members |
| `ExceptionGroup('msg', [e1, e2])` | Make a group of `Exception` objects |
| `BaseExceptionGroup('msg', [e1, e2])` | Make a group that can hold any `BaseException` |
| `eg.exceptions` | Tuple of the members |

```pycon
>>> try:
...     raise ExceptionGroup('g', [ValueError(1), TypeError(2)])
... except* ValueError as eg:
...     print('V', eg.exceptions)
... except* TypeError as eg:
...     print('T', eg.exceptions)
V (ValueError(1),)
T (TypeError(2),)
```

**Watch out:** `except*` needs a type. It cannot mix with `except` in one `try`, and the block cannot use `return`, `break`, or `continue`. A plain exception also matches, wrapped in a group.

<SinceBadge v="3.11" />

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#except-star" />

## Raise statement (`raise`) {#raise}

Signals an exception. Give a class, which Python calls with no arguments, or an instance.

| Form | Meaning |
|---|---|
| `raise E` | Raise a new `E()` |
| `raise E('message')` | Raise an instance with arguments |
| `raise e` | Raise an existing instance |
| `raise` | Re-raise the active exception |

```pycon
>>> raise ValueError('bad value')
Traceback (most recent call last):
  ...
ValueError: bad value
>>> raise 1
Traceback (most recent call last):
  ...
TypeError: exceptions must derive from BaseException
```

**Watch out:** Only `BaseException` subclasses and their instances can be raised. Python links a new exception to the one that it handles, as `__context__`.

<DocLink href="https://docs.python.org/3.15/reference/simple_stmts.html#raise" />

## Exception chaining (`raise X from Y`) {#raise-from}

Sets `Y` as the cause of `X`. The traceback shows both exceptions.

| Form | Meaning |
|---|---|
| `raise X from Y` | `X.__cause__` is `Y` |
| `raise X from e` | Cause is an exception that you caught |
| `raise X from None` | See the next entry |
| `x.__cause__` | Explicit cause, or `None` |
| `x.__context__` | Exception that Python was handling |

```pycon
>>> try:
...     try:
...         1 / 0
...     except ZeroDivisionError as e:
...         raise ValueError('bad') from e
... except ValueError as v:
...     print(repr(v.__cause__))
ZeroDivisionError('division by zero')
```

**Watch out:** The traceback text changes from "During handling..." to "The above exception was the direct cause...".

<DocLink href="https://docs.python.org/3.15/reference/simple_stmts.html#raise" />

## Suppress context (`raise X from None`) {#raise-from-none}

Hides the exception that Python was handling, so the traceback shows only `X`.

| Form | Meaning |
|---|---|
| `raise X from None` | No cause; context is hidden |
| `x.__cause__` | `None` |
| `x.__suppress_context__` | `True` |
| `x.__context__` | Still holds the old exception |

```pycon
>>> try:
...     try:
...         1 / 0
...     except ZeroDivisionError:
...         raise ValueError('bad') from None
... except ValueError as v:
...     print(v.__cause__, v.__suppress_context__, type(v.__context__).__name__)
None True ZeroDivisionError
```

**Watch out:** Use it to hide internal details from a caller. It also hides the real cause from the person who debugs.

<DocLink href="https://docs.python.org/3.15/reference/simple_stmts.html#raise" />

## Re-raise (`raise` with no argument) {#reraise}

Inside an `except` block, a bare `raise` raises the active exception again, with its traceback.

| Form | Meaning |
|---|---|
| `except E:⏎    raise` | Log or clean up, then pass it on |
| `raise` outside `except` | `RuntimeError: No active exception to reraise` |
| `raise e` | Raises the same object, adds a traceback line |

```pycon
>>> try:
...     try:
...         int('x')
...     except ValueError:
...         print('log')
...         raise
... except ValueError as e:
...     print('outer', e)
log
outer invalid literal for int() with base 10: 'x'
```

**Watch out:** A bare `raise` inside a function that an `except` block calls re-raises that active exception too.

<DocLink href="https://docs.python.org/3.15/reference/simple_stmts.html#raise" />

## Assert statement (`assert`) {#assert}

Raises `AssertionError` when a condition is false. Use it for internal checks.

| Form | Meaning |
|---|---|
| `assert cond` | Raise `AssertionError()` if `cond` is false |
| `assert cond, message` | Raise `AssertionError(message)` |
| `python -O` | Removes `assert` statements |
| `__debug__` | `True` unless `-O` is set |

```pycon
>>> assert 1 + 1 == 2
>>> assert 1 > 2, 'one is not above two'
Traceback (most recent call last):
  ...
AssertionError: one is not above two
```

**Watch out:** Do not use `assert` to check user input. The `-O` option removes it. `assert (cond, 'msg')` tests a non-empty tuple and always passes.

<DocLink href="https://docs.python.org/3.15/reference/simple_stmts.html#assert" />

## Custom exception classes (`class E(Exception)`) {#custom-exceptions}

Subclass `Exception` to make an error type of your own. Callers can catch it by type.

| Form | Meaning |
|---|---|
| `class AppError(Exception): ...` | Base class for a package |
| `class BadInput(AppError): ...` | Subclass for a case |
| `def __init__(self, field):` | Extra data; call `super().__init__(msg)` |
| `class MyError(Exception): pass` | Smallest form |

```pycon
>>> class AppError(Exception):
...     pass
>>> class BadInput(AppError):
...     def __init__(self, field):
...         super().__init__(f'bad {field}')
...         self.field = field
>>> try:
...     raise BadInput('age')
... except AppError as e:
...     print(e, e.field)
bad age age
```

**Watch out:** Derive from `Exception`, not `BaseException`. Name the class with the suffix `Error` for errors.

<DocLink href="https://docs.python.org/3.15/tutorial/errors.html#tut-userexceptions" />

## Exception notes (`add_note()`) {#add-note}

Attaches a text note to an exception. The traceback prints the notes after the message.

| Form | Meaning |
|---|---|
| `e.add_note('text')` | Append a note (a string) |
| `e.__notes__` | List of notes; absent until you add one |

```pycon
>>> e = ValueError('bad')
>>> e.add_note('seen in step 2')
>>> e.__notes__
['seen in step 2']
>>> try:
...     raise e
... except ValueError as v:
...     v.add_note('again')
>>> e.__notes__
['seen in step 2', 'again']
```

**Watch out:** `add_note()` raises `TypeError` for a value that is not a `str`.

<SinceBadge v="3.11" />

<DocLink href="https://docs.python.org/3.15/builtins/exceptions.html#BaseException.add_note" />
