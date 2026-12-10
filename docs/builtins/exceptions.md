---
title: 'Built-in exceptions'
---

# Built-in exceptions

Every built-in exception, in its place in the class hierarchy, with one line of purpose for each.

## Exception hierarchy {#hierarchy}

All exceptions inherit from `BaseException`. User code normally catches `Exception` or a subclass.

| Form | Meaning |
|---|---|
| `except ValueError:` | Catch `ValueError` and its subclasses |
| `except (KeyError, IndexError):` | Catch any class in the tuple |
| `except Exception:` | Catch almost all errors; not `SystemExit`, `KeyboardInterrupt`, or `GeneratorExit` |
| `except BaseException:` | Catch everything, including exit requests; re-raise it |
| `except* ValueError:` <SinceBadge v="3.11" /> | Catch matching members of an exception group |
| `raise` | Re-raise the exception that the handler caught |

```text
BaseException
 +-- BaseExceptionGroup
 |    +-- ExceptionGroup                (also a subclass of Exception)
 +-- GeneratorExit
 +-- KeyboardInterrupt
 +-- SystemExit
 +-- Exception
      +-- ArithmeticError
      |    +-- FloatingPointError
      |    +-- OverflowError
      |    +-- ZeroDivisionError
      +-- AssertionError
      +-- AttributeError
      +-- BufferError
      +-- EOFError
      +-- ExceptionGroup                [see BaseExceptionGroup]
      +-- ImportError
      |    +-- ImportCycleError          (3.15)
      |    +-- ModuleNotFoundError
      +-- LookupError
      |    +-- IndexError
      |    +-- KeyError
      +-- MemoryError
      +-- NameError
      |    +-- UnboundLocalError
      +-- OSError                        (aliases: EnvironmentError, IOError, WindowsError)
      |    +-- BlockingIOError
      |    +-- ChildProcessError
      |    +-- ConnectionError
      |    |    +-- BrokenPipeError
      |    |    +-- ConnectionAbortedError
      |    |    +-- ConnectionRefusedError
      |    |    +-- ConnectionResetError
      |    +-- FileExistsError
      |    +-- FileNotFoundError
      |    +-- InterruptedError
      |    +-- IsADirectoryError
      |    +-- NotADirectoryError
      |    +-- PermissionError
      |    +-- ProcessLookupError
      |    +-- TimeoutError
      +-- ReferenceError
      +-- RuntimeError
      |    +-- NotImplementedError
      |    +-- PythonFinalizationError
      |    +-- RecursionError
      +-- StopAsyncIteration
      +-- StopIteration
      +-- SyntaxError
      |    +-- IndentationError
      |         +-- TabError
      +-- SystemError
      +-- TypeError
      +-- ValueError
      |    +-- UnicodeError
      |         +-- UnicodeDecodeError
      |         +-- UnicodeEncodeError
      |         +-- UnicodeTranslateError
      +-- Warning
           +-- BytesWarning
           +-- DeprecationWarning
           +-- EncodingWarning
           +-- FutureWarning
           +-- ImportWarning
           +-- PendingDeprecationWarning
           +-- ResourceWarning
           +-- RuntimeWarning
           +-- SyntaxWarning
           +-- UnicodeWarning
           +-- UserWarning
```

```pycon
>>> ZeroDivisionError.__mro__[1:4]
(<class 'ArithmeticError'>, <class 'Exception'>, <class 'BaseException'>)
>>> issubclass(KeyboardInterrupt, Exception), issubclass(KeyError, LookupError)
(False, True)
```

**Watch out:** A bare `except:` catches `BaseException`. Python also has an internal `_IncompleteInputError`, a `SyntaxError` subclass that you do not use directly.

<DocLink href="https://docs.python.org/3.15/builtins/exceptions.html#bltin-exceptions" />

## Base classes and exit requests (`BaseException`, `Exception`) {#base}

The root classes, and the exceptions that ask the program or a generator to stop.

| Form | Meaning |
|---|---|
| `BaseException` | Root of all exceptions; has `args`, `add_note()`, and `with_traceback()` |
| `Exception` | Base of all normal errors; derive your own exceptions from it |
| `SystemExit` | Raised by `sys.exit()`; the `code` attribute is the exit status |
| `KeyboardInterrupt` | Raised when the user presses Ctrl+C |
| `GeneratorExit` | Raised inside a generator when Python closes it |

```pycon
>>> try:
...     raise SystemExit(3)
... except SystemExit as e:
...     print(e.code)
3
>>> e = ValueError('bad')
>>> e.add_note('seen in step 2')
>>> e.args, e.__notes__
(('bad',), ['seen in step 2'])
```

**Watch out:** Do not catch `SystemExit` or `KeyboardInterrupt` unless you re-raise them after clean-up.

<DocLink href="https://docs.python.org/3.15/builtins/exceptions.html#BaseException" />

## Lookup errors (`LookupError`, `IndexError`, `KeyError`) {#lookup}

Errors for a missing key or an index outside a sequence.

| Form | Meaning |
|---|---|
| `LookupError` | Base class for key and index errors |
| `IndexError` | Sequence index is out of range |
| `KeyError` | Mapping key is not found; the argument is the key |

```pycon
>>> [1, 2][5]
Traceback (most recent call last):
  ...
IndexError: list index out of range
>>> try: {}['k']
... except LookupError as e: print(repr(e))
KeyError('k')
```

**Watch out:** `str(KeyError('k'))` shows the quoted key, not a message. Use `e.args[0]` to get the key.

<DocLink href="https://docs.python.org/3.15/builtins/exceptions.html#LookupError" />

## Arithmetic errors (`ArithmeticError`) {#arithmetic}

Errors from number operations that have no valid result.

| Form | Meaning |
|---|---|
| `ArithmeticError` | Base class for the errors below |
| `ZeroDivisionError` | Division or modulo by zero |
| `OverflowError` | Result is too large for the type, for example `float(10 ** 400)` |
| `FloatingPointError` | Float operation failed; Python raises it only when an extension enables it |

```pycon
>>> 1 / 0
Traceback (most recent call last):
  ...
ZeroDivisionError: division by zero
>>> float(10 ** 400)
Traceback (most recent call last):
  ...
OverflowError: int too large to convert to float
```

**Watch out:** Integers do not overflow. `OverflowError` mostly comes from floats and from conversions.

<DocLink href="https://docs.python.org/3.15/builtins/exceptions.html#ArithmeticError" />

## Names and attributes (`NameError`, `AttributeError`) {#names}

Errors for a name or attribute that does not exist.

| Form | Meaning |
|---|---|
| `NameError` | A local or global name is not defined; has a `name` attribute |
| `UnboundLocalError` | A local variable is used before it gets a value |
| `AttributeError` | Attribute reference or assignment failed; has `name` and `obj` attributes |

```pycon
>>> def g():
...     print(v)
...     v = 1
>>> g()
Traceback (most recent call last):
  ...
UnboundLocalError: cannot access local variable 'v' where it is not associated with a value
```

**Watch out:** `UnboundLocalError` is a subclass of `NameError`. `except NameError` catches both.

<DocLink href="https://docs.python.org/3.15/builtins/exceptions.html#NameError" />

## Type and value errors (`TypeError`, `ValueError`) {#type-value}

The two most common errors: a wrong type of argument, and a right type with a wrong value.

| Form | Meaning |
|---|---|
| `TypeError` | An operation or function gets an object of the wrong type |
| `ValueError` | An argument has the right type but an unsuitable value |
| `AssertionError` | An `assert` statement failed |
| `EOFError` | `input()` reached end of file without data |
| `BufferError` | A buffer operation failed |
| `MemoryError` | Python ran out of memory |
| `ReferenceError` | A weak reference proxy points to an object that no longer exists |
| `SystemError` | Internal error in the interpreter; report it as a bug |

```pycon
>>> 'a' + 1
Traceback (most recent call last):
  ...
TypeError: can only concatenate str (not "int") to str
>>> int('x')
Traceback (most recent call last):
  ...
ValueError: invalid literal for int() with base 10: 'x'
```

<DocLink href="https://docs.python.org/3.15/builtins/exceptions.html#TypeError" />

## Iteration (`StopIteration`, `StopAsyncIteration`) {#iteration}

Exceptions that end a loop over an iterator.

| Form | Meaning |
|---|---|
| `StopIteration` | `next()` has no more items; the `value` attribute holds a generator return value |
| `StopAsyncIteration` | `anext()` or `async for` has no more items |

```pycon
>>> next(iter([]))
Traceback (most recent call last):
  ...
StopIteration
>>> next(iter([]), 'done')
'done'
```

**Watch out:** A `StopIteration` that leaves a generator body turns into `RuntimeError`.

<DocLink href="https://docs.python.org/3.15/builtins/exceptions.html#StopIteration" />

## Runtime errors (`RuntimeError`) {#runtime}

Errors that fit no other class, and some that mark a state of the interpreter.

| Form | Meaning |
|---|---|
| `RuntimeError` | General error that fits no other class |
| `NotImplementedError` | An abstract method must be overridden |
| `RecursionError` | The call stack exceeded the recursion limit |
| `PythonFinalizationError` <SinceBadge v="3.13" /> | An operation is blocked while the interpreter shuts down |

```pycon
>>> def f(): f()
>>> try: f()
... except RecursionError as e: print(e)
maximum recursion depth exceeded
```

**Watch out:** `NotImplementedError` is not `NotImplemented`. A binary method returns `NotImplemented`; it does not raise the error.

<DocLink href="https://docs.python.org/3.15/builtins/exceptions.html#RuntimeError" />

## OS errors (`OSError`) {#os}

Errors from the operating system: files, sockets, and processes. `OSError(errno, msg)` picks the subclass from the error number.

| Form | Meaning |
|---|---|
| `OSError` | Base class; has `errno`, `strerror`, `filename`, `filename2` |
| `EnvironmentError`, `IOError` | Aliases of `OSError` |
| `WindowsError` | Alias of `OSError`; exists only on Windows, with the extra `winerror` attribute |
| `BlockingIOError` | Operation would block on a non-blocking object (`EAGAIN`, `EALREADY`, `EWOULDBLOCK`, `EINPROGRESS`) |
| `ChildProcessError` | A child process operation failed (`ECHILD`) |
| `ConnectionError` | Base class for connection errors |
| `BrokenPipeError` | Write to a closed pipe or socket (`EPIPE`, `ESHUTDOWN`) |
| `ConnectionAbortedError` | The peer aborted the connection (`ECONNABORTED`) |
| `ConnectionRefusedError` | The peer refused the connection (`ECONNREFUSED`) |
| `ConnectionResetError` | The peer reset the connection (`ECONNRESET`) |
| `FileExistsError` | File or directory already exists (`EEXIST`) |
| `FileNotFoundError` | File or directory does not exist (`ENOENT`) |
| `InterruptedError` | A system call was interrupted by a signal (`EINTR`) |
| `IsADirectoryError` | A file operation got a directory (`EISDIR`) |
| `NotADirectoryError` | A directory operation got a non-directory (`ENOTDIR`) |
| `PermissionError` | Not enough access rights (`EACCES`, `EPERM`, `ENOTCAPABLE`) |
| `ProcessLookupError` | The process does not exist (`ESRCH`) |
| `TimeoutError` | A system call timed out (`ETIMEDOUT`) |

```pycon
>>> import errno
>>> e = OSError(errno.ENOENT, 'No such file', 'a.txt')
>>> type(e).__name__, e.errno, e.filename
('FileNotFoundError', 2, 'a.txt')
>>> EnvironmentError is OSError, IOError is OSError
(True, True)
```

**Watch out:** Catch the subclass, such as `FileNotFoundError`, instead of checking `errno` by hand.

<DocLink href="https://docs.python.org/3.15/builtins/exceptions.html#OSError" />

## Import errors (`ImportError`) {#import-errors}

Errors from the import system.

| Form | Meaning |
|---|---|
| `ImportError` | An import failed; has `name` and `path` attributes |
| `ModuleNotFoundError` | Python cannot find the module |
| `ImportCycleError` <SinceBadge v="3.15" /> | A lazy import tried to import itself, directly or through others |

```pycon
>>> import no_such_module
Traceback (most recent call last):
  ...
ModuleNotFoundError: No module named 'no_such_module'
>>> issubclass(ModuleNotFoundError, ImportError)
True
```

**Watch out:** `from os import nope` raises `ImportError`, not `ModuleNotFoundError`.

<DocLink href="https://docs.python.org/3.15/builtins/exceptions.html#ImportError" />

## Syntax errors (`SyntaxError`) {#syntax}

Errors found while Python parses source code.

| Form | Meaning |
|---|---|
| `SyntaxError` | Invalid syntax; has `msg`, `lineno`, `offset`, `text`, `filename` |
| `IndentationError` | Wrong indentation |
| `TabError` | Tabs and spaces mixed in an inconsistent way |

```pycon
>>> try: compile('x =', '<s>', 'exec')
... except SyntaxError as e: print(e.msg, e.lineno)
invalid syntax 1
>>> try: exec('if 1:\nx')
... except SyntaxError as e: print(type(e).__name__)
IndentationError
```

**Watch out:** `eval()`, `exec()`, `compile()`, and `import` raise these errors at run time.

<DocLink href="https://docs.python.org/3.15/builtins/exceptions.html#SyntaxError" />

## Unicode errors (`UnicodeError`) {#unicode}

Errors when text and bytes convert to each other.

| Form | Meaning |
|---|---|
| `UnicodeError` | Base class; a subclass of `ValueError` |
| `UnicodeDecodeError` | Bytes cannot decode to text |
| `UnicodeEncodeError` | Text cannot encode to bytes |
| `UnicodeTranslateError` | A translation of text failed |

```pycon
>>> b'\xff'.decode('utf-8')
Traceback (most recent call last):
  ...
UnicodeDecodeError: 'utf-8' codec can't decode byte 0xff in position 0: invalid start byte
>>> 'é'.encode('ascii')
Traceback (most recent call last):
  ...
UnicodeEncodeError: 'ascii' codec can't encode character '\xe9' in position 0: ordinal not in range(128)
```

**Watch out:** Pass `errors='replace'` or `errors='ignore'` to avoid the error. Both lose data.

<DocLink href="https://docs.python.org/3.15/builtins/exceptions.html#UnicodeError" />

## Exception groups (`ExceptionGroup`) {#groups}

Exceptions that hold a list of other exceptions. Use `except*` to handle them.

| Form | Meaning |
|---|---|
| `BaseExceptionGroup` | Group that can hold any exception; call it as `BaseExceptionGroup(msg, excs)`; it returns an `ExceptionGroup` if all are `Exception` |
| `ExceptionGroup` | Group of `Exception` objects only, built as `ExceptionGroup(msg, excs)`; `except Exception` catches it |
| `eg.exceptions`, `eg.message` | Tuple of members, and the message |
| `eg.subgroup(cond)`, `eg.split(cond)` | Matching members; `split()` also returns the rest |

```pycon
>>> try:
...     raise ExceptionGroup('g', [ValueError(1), TypeError(2)])
... except* ValueError as eg:
...     print(repr(eg))
... except* TypeError:
...     pass
ExceptionGroup('g', [ValueError(1)])
```

**Watch out:** `ExceptionGroup` raises `TypeError` if a member is not an `Exception` object.

<SinceBadge v="3.11" />

<DocLink href="https://docs.python.org/3.15/builtins/exceptions.html#BaseExceptionGroup" />

## Warning categories (`Warning`) {#warnings}

Classes for the `warnings` module. A warning is an exception only when a filter turns it into an error.

| Form | Meaning |
|---|---|
| `Warning` | Base class of all warning categories |
| `UserWarning` | Default category for `warnings.warn()` |
| `DeprecationWarning` | A feature is deprecated; shown to developers, hidden by default |
| `PendingDeprecationWarning` | A feature will be deprecated later; ignored by default |
| `FutureWarning` | A feature changes in the future; shown to end users |
| `SyntaxWarning` | Doubtful syntax |
| `RuntimeWarning` | Doubtful run-time behavior |
| `ImportWarning` | Possible mistake in a module import |
| `UnicodeWarning` | Problem with Unicode text |
| `BytesWarning` | Problem with `bytes` or `bytearray`, mostly mixing them with `str` |
| `EncodingWarning` <SinceBadge v="3.10" /> | A text file opens without an explicit encoding |
| `ResourceWarning` | A resource, such as a file, was not closed |

```pycon
>>> import warnings
>>> with warnings.catch_warnings():
...     warnings.simplefilter('error')
...     try: warnings.warn('old', DeprecationWarning)
...     except DeprecationWarning as e: print('error:', e)
error: old
```

**Watch out:** All warning classes derive from `Exception`. `except Exception` can catch a warning that a filter turned into an error.

<DocLink href="https://docs.python.org/3.15/builtins/exceptions.html#Warning" />
