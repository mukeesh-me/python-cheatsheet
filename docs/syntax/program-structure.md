---
title: 'Program structure'
---

# Program structure

How Python reads source text: statements, blocks, comments, line joining, encoding, and the script entry point.

## Statements (simple and compound) {#statements}

A program is a list of statements: simple ones fit on one line, compound ones own a block.

| Form | Meaning |
|---|---|
| `expr` | Expression statement: a call or other expression, value dropped |
| `x = 1`, `x += 1`, `x: int = 1` | Assignment, augmented assignment, annotated assignment |
| `pass`, `del x`, `assert c`, `global x`, `nonlocal x` | Simple statements with a keyword |
| `return`, `raise`, `yield`, `break`, `continue` | Simple statements that change the flow |
| `import m`, `from m import n`, `type T = int` | Import and type alias statements |
| `if`, `while`, `for`, `try`, `with`, `match` | Compound statements that end with `:` and a block |
| `def`, `class`, `async def`, `@decorator` | Compound statements that define a function or class |

```pycon
>>> x = 1; y = 2
>>> if x < y:
...     print("less")
less
>>> x + y
3
```

**Watch out:** An assignment is a statement, not an expression. Use `:=` where an expression is needed.

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#compound" />

## Indentation and blocks (`:` then indent) {#indentation}

A block is a group of statements. A compound header ends with `:`, and the block is indented below it.

| Form | Meaning |
|---|---|
| `if c:⏎    stmt⏎    stmt` | Indented block: every line uses the same indentation |
| `if c: stmt` | One-line block with one simple statement |
| `if c: a; b` | One-line block with several simple statements |
| `if c:⏎    if d:⏎        stmt` | A deeper level adds one more indent |
| `pass` | Fills a block that needs a statement but does no work |

```pycon
>>> exec("if 1:\npass")
Traceback (most recent call last):
  ...
IndentationError: expected an indented block after 'if' statement on line 1
>>> if True: print("a"); print("b")
a
b
```

**Watch out:** Use four spaces. Mixing tabs and spaces can raise `TabError`. A block cannot be empty.

<DocLink href="https://docs.python.org/3.15/reference/lexical_analysis.html#indentation" />

## Comments (`#`, hash) {#comments}

A comment starts at `#` outside a string and ends at the end of the line. Python ignores it.

| Form | Meaning |
|---|---|
| `# text` | Comment on its own line |
| `x = 1  # text` | Trailing comment |
| `#!/usr/bin/env python3` | Shebang line: a comment that a Unix shell reads |
| `"# not a comment"` | A `#` inside a string literal is text |
| `"""text"""` | A string, not a comment: use `#` on each line for block comments |

```pycon
>>> x = 5  # a comment
>>> s = "a # b"
>>> s
'a # b'
```

**Watch out:** Python has no block comment syntax. A bare triple-quoted string still runs as an expression.

<DocLink href="https://docs.python.org/3.15/reference/lexical_analysis.html#comments" />

## Docstrings (`"""text"""`, documentation string) {#docstrings}

A string literal as the first statement of a module, class, or function sets its `__doc__` attribute.

| Form | Meaning |
|---|---|
| `"""text"""` first in a file | Module docstring: `module.__doc__` |
| `def f():⏎    """text"""` | Function docstring: `f.__doc__` |
| `class C:⏎    """text"""` | Class docstring: `C.__doc__` |
| `async def f():⏎    """text"""` | Async function docstring |
| `'text'`, `"text"`, `r"""text"""` | Any plain string literal works; f-strings and `t""` do not |
| `help(obj)` | Shows the docstring in a formatted page |

```pycon
>>> def area(r):
...     """Return the area of a circle."""
...     return 3.14159 * r * r
>>> area.__doc__
'Return the area of a circle.'
>>> def g():
...     """
...     Two
...       lines
...     """
>>> g.__doc__
'\nTwo\n  lines\n'
```

**Watch out:** The compiler removes common leading indentation from the docstring (since 3.13). With `-OO`, `__doc__` is `None`.

<DocLink href="https://docs.python.org/3.15/reference/datamodel.html#function.__doc__" />

## Explicit line continuation (`\`, backslash) {#explicit-line-continuation}

A backslash at the end of a line joins it with the next line into one logical line.

| Form | Meaning |
|---|---|
| `x = 1 + \⏎    2` | Joins two lines |
| `assert a, \⏎    "message"` | Works in any statement |
| `with a as x, \⏎     b as y:` | Common for long `with` and `assert` lines |
| `"text \⏎more"` | Inside a string literal, the newline is removed from the string |

```pycon
>>> total = 1 + \
...     2
>>> total
3
>>> "ab\
... cd"
'abcd'
```

**Watch out:** Nothing may follow the backslash, not even a space or a comment. Prefer parentheses.

<DocLink href="https://docs.python.org/3.15/reference/lexical_analysis.html#explicit-joining" />

## Implicit line continuation (brackets) {#implicit-line-continuation}

Inside `()`, `[]`, or `{}`, a line can break anywhere between tokens. Comments are allowed.

| Form | Meaning |
|---|---|
| `f(a,⏎  b)` | Call arguments over several lines |
| `[1,⏎ 2]`, `{1,⏎ 2}`, `{"k":⏎ 1}` | List, set, and dictionary displays |
| `(a +⏎ b)` | Parenthesized expression: the usual way to split a long expression |
| `from m import (a,⏎  b)` | Parenthesized import names |
| `"""line⏎line"""` | A triple-quoted string spans lines |
| `("ab"⏎ "cd")` | Adjacent string literals join into one string |

```pycon
>>> total = (1 +  # first
...          2 +
...          3)
>>> total
6
>>> ("ab"
...  "cd")
'abcd'
```

**Watch out:** A missing comma between two items of a list joins strings or raises `SyntaxError`.

<DocLink href="https://docs.python.org/3.15/reference/lexical_analysis.html#implicit-joining" />

## Semicolons (`;`, statement separator) {#semicolons}

A semicolon separates simple statements on one line. A trailing semicolon is allowed.

| Form | Meaning |
|---|---|
| `a = 1; b = 2` | Two simple statements on one line |
| `a = 1;` | Trailing semicolon: allowed, no effect |
| `if c: a = 1; b = 2` | Both statements belong to the `if` block |
| `a = 1; if c: b = 2` | Invalid: a compound statement cannot follow `;` |
| `;` alone, `a;;b` | Invalid: an empty statement does not exist |

```pycon
>>> a = 1; b = 2;
>>> a + b
3
>>> compile("a = 1; if a: pass", "<s>", "exec")
Traceback (most recent call last):
  ...
SyntaxError: invalid syntax
```

**Watch out:** Style guides discourage `;`. Use one statement per line.

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#compound" />

## Blank lines {#blank-lines}

A blank line (spaces, tab, or comment only) produces no token. Indentation of such a line is not checked.

| Form | Meaning |
|---|---|
| empty line inside a block | Ignored, the block continues |
| line with only a comment | Ignored, its indentation does not matter |
| blank line in the interactive prompt | Ends a compound statement |
| two blank lines before `def` or `class` | PEP 8 style, not a rule |
| blank line inside brackets or a triple-quoted string | Ignored, or part of the string |

```pycon
>>> for i in range(2):
...     print(i)
...
0
1
```

**Watch out:** In the interactive prompt, a blank line ends the block. The same line in a file does not.

<DocLink href="https://docs.python.org/3.15/reference/lexical_analysis.html#blank-lines" />

## Source encoding declaration (`# -*- coding: utf-8 -*-`) {#encoding-declaration}

A special comment in line 1 or 2 names the encoding of the source file. The default is UTF-8.

| Form | Meaning |
|---|---|
| `# -*- coding: utf-8 -*-` | Emacs style |
| `# coding=latin-1` | Short form: `coding:` or `coding=` and a codec name |
| `# vim: set fileencoding=cp1252 :` | Any comment that matches `coding[:=]\s*name` |
| UTF-8 BOM at file start | Allowed; the declaration, if present, must be `utf-8` |
| no declaration | UTF-8 |

```python
#!/usr/bin/env python3
# -*- coding: latin-1 -*-
name = "café"
```

**Watch out:** The declaration must be in the first two lines. A later line has no effect.

<DocLink href="https://docs.python.org/3.15/reference/lexical_analysis.html#encodings" />

## Script entry point (`if __name__ == "__main__":`) {#main-guard}

Runs code only when the file runs as a script, not when another module imports it.

| Form | Meaning |
|---|---|
| `if __name__ == "__main__":` | The guard: `__name__` is `"__main__"` for the top-level file |
| `python file.py` | Runs the file with `__name__ == "__main__"` |
| `python -m package` | Runs `package/__main__.py` with `__name__ == "__main__"` |
| `raise SystemExit(main())` | Common body: use the return value of `main()` as the exit code |
| `import file` | Sets `__name__` to the module name: the guard body does not run |

```python
def main():
    print("start")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
```

**Watch out:** Code outside the guard runs on every import. Put only definitions there.

<DocLink href="https://docs.python.org/3.15/library/__main__.html#name-equals-main" />
