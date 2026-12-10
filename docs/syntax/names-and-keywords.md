---
title: 'Names and keywords'
---

# Names and keywords

How to spell a name, which words Python reserves, and what special names mean.

## Identifier rules (names) {#identifier-rules}

An identifier is a name for a variable, function, class, module, or attribute. Names are case-sensitive.

| Form | Meaning |
|---|---|
| `name`, `Name`, `NAME` | Three different names |
| `_x`, `x_1`, `x2` | Letters, digits, and `_`; the first character is not a digit |
| `1x`, `a-b`, `a b` | Invalid: starts with a digit, has `-`, has a space |
| `if`, `None` | Invalid as names: they are reserved keywords |
| `str.isidentifier()` | Tests the spelling rules; does not test keywords |
| `keyword.iskeyword(s)` | Tests whether `s` is a reserved keyword |

```pycon
>>> "x_1".isidentifier(), "1x".isidentifier(), "if".isidentifier()
(True, False, True)
>>> import keyword
>>> keyword.iskeyword("if")
True
>>> Name = 1; name = 2
>>> Name == name
False
```

**Watch out:** `"if".isidentifier()` is `True`. Always test keywords with `keyword.iskeyword()`.

<DocLink href="https://docs.python.org/3.15/reference/lexical_analysis.html#identifiers" />

## Unicode identifiers {#unicode-identifiers}

A name can use letters from any language. Python normalizes names with NFKC.

| Form | Meaning |
|---|---|
| `café = 1` | Non-ASCII letters are valid |
| `变量 = 1` | Any Unicode letter or digit (after the first character) |
| `ﬁ = 1` | Compatibility characters fold: `ﬁ` and `fi` are the same name |
| `x² = 1` | Invalid: `²` is not a letter or digit |
| `😀 = 1` | Invalid: emoji are not identifier characters |

```pycon
>>> café = 1
>>> "café".isidentifier()
True
>>> ﬁ = 5
>>> fi
5
>>> "x²".isidentifier()
False
```

**Watch out:** Look-alike letters from other scripts make names that look the same but differ. Prefer ASCII in shared code.

<DocLink href="https://docs.python.org/3.15/reference/lexical_analysis.html#lexical-names-nonascii" />

## Reserved keywords (full list) {#keywords}

A keyword has a fixed meaning. You cannot use it as a name. Python 3.15 has 35.

| Form | Meaning |
|---|---|
| `False` `None` `True` | Constants |
| `and` `or` `not` `in` `is` | Operators |
| `if` `elif` `else` | Conditionals; `else` also ends loops and `try` |
| `for` `while` `break` `continue` | Loops |
| `try` `except` `finally` `raise` `assert` | Exceptions and checks |
| `def` `class` `lambda` `return` `yield` | Functions and classes |
| `global` `nonlocal` `del` `pass` | Scope and other statements |
| `import` `from` `as` `with` | Imports, aliases, and context managers |
| `async` `await` | Coroutines |

```pycon
>>> import keyword
>>> len(keyword.kwlist)
35
>>> keyword.kwlist[:5]
['False', 'None', 'True', 'and', 'as']
>>> keyword.iskeyword("lambda")
True
```

**Watch out:** `print` and `exec` are not keywords in Python 3. `__debug__` also cannot be assigned.

<DocLink href="https://docs.python.org/3.15/reference/lexical_analysis.html#keywords" />

## Soft keywords (full list) {#soft-keywords}

A soft keyword is reserved only in some places. Elsewhere it is a normal name.

| Form | Meaning |
|---|---|
| `match` | Starts a `match` statement <SinceBadge v="3.10" /> |
| `case` | Starts a `case` block inside `match` <SinceBadge v="3.10" /> |
| `_` | Wildcard pattern inside `case` <SinceBadge v="3.10" /> |
| `type` | Starts a `type` alias statement <SinceBadge v="3.12" /> |
| `lazy` | Marks a lazy `import` or `from` import <SinceBadge v="3.15" /> |

```pycon
>>> import keyword
>>> keyword.softkwlist
['_', 'case', 'lazy', 'match', 'type']
>>> match = 1; type = 2; lazy = 3
>>> match + type + lazy
6
```

```python
lazy import json
lazy from os import path
```

**Watch out:** Old code that uses `match`, `type`, or `lazy` as a name still works. Avoid new uses.

<DocLink href="https://docs.python.org/3.15/reference/lexical_analysis.html#soft-keywords" />

## Special names (`_`, `__dunder__`, `__private`) {#special-names}

Leading and trailing underscores give a name a special role. Most roles come from convention.

| Form | Meaning |
|---|---|
| `_` | Throwaway name; in the interactive prompt, the last result |
| `_name` | Internal use by convention; `from m import *` skips it |
| `name_` | Avoids a clash with a keyword, for example `class_` |
| `__name` | Private name: Python renames it to `_Class__name` inside a class |
| `__name__` | Dunder name: reserved for Python (special methods, module attributes) |
| `__debug__` | Constant, `True` unless Python runs with `-O` |

```pycon
>>> class A:
...     def __init__(self):
...         self.__x = 1
>>> A().__dict__
{'_A__x': 1}
>>> 2 + 3
5
>>> _
5
```

**Watch out:** Do not invent new `__dunder__` names. A future Python version can give them a meaning.

<DocLink href="https://docs.python.org/3.15/reference/lexical_analysis.html#id-classes" />

## Naming conventions (PEP 8) {#naming-conventions}

Python does not enforce these styles. Most projects follow them, so tools and readers expect them.

| Form | Meaning |
|---|---|
| `snake_case` | Variables, functions, methods, modules |
| `CapWords` | Classes and type names, including exceptions |
| `UPPER_CASE` | Constants |
| `_internal` | Internal name: not part of the public interface |
| `self`, `cls` | First parameter of an instance method, and of a class method |
| `T`, `KT`, `P` | Short names for type parameters |

```python
MAX_SIZE = 10

class ShortQueue:
    def add_item(self, new_item):
        self._items = [new_item]
```

**Watch out:** A name that follows the style can still shadow a built-in, for example `list` or `id`.

<DocLink href="https://docs.python.org/3.15/reference/lexical_analysis.html#identifiers" />
