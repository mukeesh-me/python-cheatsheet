---
title: 'Other statements'
---

# Other statements

Small statements that do not fit another page: `del`, `pass`, `global`, `nonlocal`, `return`, `break`, `continue`, and expression statements.

## Delete statement (`del`) {#del}

Removes a name binding, an item, a slice, or an attribute. It does not delete the object itself.

| Form | Meaning |
|---|---|
| `del x` | Unbinds the name `x` |
| `del a, b` | Deletes each target from left to right |
| `del a,` | Trailing comma is allowed |
| `del (a, b)`, `del [a, b]` | Targets in parentheses or brackets: same as `del a, b` |
| `del (a)`, `del ()` | Parenthesized target; empty target list does nothing |
| `del seq[i]`, `del d[key]` | Removes an item |
| `del seq[i:j]`, `del seq[::2]` | Removes a slice (mutable sequences) |
| `del obj.attr` | Removes an attribute |

```pycon
>>> a, b = 1, 2
>>> del a, b
>>> a
Traceback (most recent call last):
  ...
NameError: name 'a' is not defined
>>> items = [0, 1, 2, 3, 4, 5]
>>> del items[1:3], items[::2]
>>> items
[3, 5]
```

**Watch out:** `del x` unbinds the name only. The object lives on while another reference exists. `del *a` and `del f()` are invalid.

<DocLink href="https://docs.python.org/3.15/reference/simple_stmts.html#del" />

## Pass statement (`pass`, no-op) {#pass}

Does nothing. Use it where Python needs a statement and you have no code yet.

| Form | Meaning |
|---|---|
| `pass` | A statement with no effect |
| `class E(Exception): pass` | Empty class body |
| `def f(): pass` | Function stub |
| `...` | Ellipsis expression: also a placeholder, often used in stubs |
| `except E: pass` | Ignore an exception |

```pycon
>>> class Marker: pass
>>> def todo(): pass
>>> todo() is None
True
>>> if True:
...     pass
```

**Watch out:** `except: pass` hides every error, including real bugs. Name the exception type.

<DocLink href="https://docs.python.org/3.15/reference/simple_stmts.html#pass" />

## Global statement (`global`) {#global}

Makes names in this function refer to module-level variables. Full rules: see Functions: other forms.

| Form | Meaning |
|---|---|
| `global x` | `x` is a module-level name in this block |
| `global x, y` | Several names in one statement |

```pycon
>>> count = 0
>>> def bump():
...     global count
...     count += 1
>>> bump(); bump()
>>> count
2
```

**Watch out:** Declare `global` before the first use of the name in the function. Otherwise Python raises `SyntaxError`.

<DocLink href="https://docs.python.org/3.15/reference/simple_stmts.html#global" />

## Nonlocal statement (`nonlocal`) {#nonlocal}

Makes names in an inner function refer to variables of the nearest enclosing function.

| Form | Meaning |
|---|---|
| `nonlocal x` | `x` is a variable of an enclosing function |
| `nonlocal x, y` | Several names in one statement |

```pycon
>>> def counter():
...     n = 0
...     def inc():
...         nonlocal n
...         n += 1
...         return n
...     return inc
>>> c = counter()
>>> c(), c()
(1, 2)
```

**Watch out:** The name must already exist in an enclosing function. `nonlocal` cannot reach module-level names.

<DocLink href="https://docs.python.org/3.15/reference/simple_stmts.html#nonlocal" />

## Return statement (`return`) {#return}

Ends a function call and gives a value to the caller. Full rules: see Functions: other forms.

| Form | Meaning |
|---|---|
| `return` | Returns `None` |
| `return expr` | Returns one value |
| `return a, b` | Returns one tuple `(a, b)` |
| `return *a, b` | Returns a tuple with unpacking |
| falling off the end | Same as `return None` |

```pycon
>>> def f(x):
...     if x:
...         return x, x
>>> f(2)
(2, 2)
>>> f(0) is None
True
```

**Watch out:** `return` outside a function is a `SyntaxError`. In a generator it ends the iteration.

<DocLink href="https://docs.python.org/3.15/reference/simple_stmts.html#return" />

## Break and continue statements (`break`, `continue`) {#break-continue}

Control the innermost loop. `break` leaves it. `continue` skips to the next iteration. Loop examples: see Loops.

| Form | Meaning |
|---|---|
| `break` | Leaves the innermost `for` or `while` loop |
| `continue` | Goes to the next iteration of the innermost loop |
| `if c: break` | The usual form: inside a condition in the loop body |

```pycon
>>> compile("break", "<s>", "exec")
Traceback (most recent call last):
  ...
SyntaxError: 'break' outside loop
>>> for i in range(5):
...     if i == 1: continue
...     if i == 3: break
...     print(i)
0
2
```

**Watch out:** They affect only the innermost loop. A `break`, `continue`, or `return` that leaves a `finally` block raises a `SyntaxWarning` since 3.14.

<DocLink href="https://docs.python.org/3.15/reference/simple_stmts.html#break" />

## Expression statement (call, bare expression) {#expression-statement}

An expression on its own line. Python evaluates it and drops the value, for its side effect.

| Form | Meaning |
|---|---|
| `f(x)`, `obj.method()` | A call: the most common expression statement |
| `await coro()` | Awaits a coroutine, drops the result |
| `x`, `1 + 2` | Legal, no effect in a file |
| `"text"` | A string: as the first statement, it is a docstring |
| `a, b` | A tuple expression: legal, no effect |
| `x == 1` | A comparison: legal, no effect (probably a bug) |

```pycon
>>> items = []
>>> items.append(1)
>>> items
[1]
>>> 1 + 2
3
```

**Watch out:** The interactive prompt prints the value of an expression statement, except `None`. A file prints nothing.

<DocLink href="https://docs.python.org/3.15/reference/simple_stmts.html#exprstmts" />
