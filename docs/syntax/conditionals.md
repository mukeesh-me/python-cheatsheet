---
title: 'Conditionals'
---

# Conditionals

Choose between code paths with `if`, `elif`, `else`, and the conditional expression.

## If statement (`if`) {#if}

Runs a block only when the condition is true. The condition can be any expression.

| Form | Meaning |
|---|---|
| `if cond:⏎    block` | Runs the block when `cond` is true |
| `if cond: stmt` | One-line form: simple statements only |
| `if a and b:`, `if a or b:`, `if not a:` | Combine conditions with logical operators |
| `if 0 < x < 10:` | Chained comparison |
| `if x in items:`, `if x is None:` | Membership and identity tests |
| `if (n := len(s)) > 3:` | Assignment expression: test and keep the value <SinceBadge v="3.8" /> |

```pycon
>>> x = 5
>>> if 0 < x < 10:
...     print("small")
small
>>> if (n := len("abcd")) > 3:
...     print(n)
4
```

**Watch out:** `if x = 1:` is a `SyntaxError`. Use `==` to compare. The condition ends with `:`.

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#if" />

## If with else (`if`/`else`) {#if-else}

Runs the `else` block when the condition is false. Exactly one of the two blocks runs.

| Form | Meaning |
|---|---|
| `if cond:⏎    a⏎else:⏎    b` | Runs `a` if `cond` is true, otherwise `b` |
| `if cond: a⏎else: b` | One-line blocks |

```pycon
>>> n = 3
>>> if n % 2 == 0:
...     print("even")
... else:
...     print("odd")
odd
```

**Watch out:** `else` has no condition. A line `else n > 0:` is a `SyntaxError`.

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#if" />

## If with elif and else (`if`/`elif`/`else`) {#if-elif-else}

Tests several conditions in order. The first true branch runs. The others are skipped.

| Form | Meaning |
|---|---|
| `if a:⏎    x⏎elif b:⏎    y` | Runs `y` if `a` is false and `b` is true |
| `if a:⏎    x⏎elif b:⏎    y⏎else:⏎    z` | `else` runs when no condition is true |
| `... elif c: ... elif d: ...` | Any number of `elif` clauses |

```pycon
>>> def grade(score):
...     if score >= 90:
...         return "A"
...     elif score >= 80:
...         return "B"
...     else:
...         return "C"
>>> grade(85)
'B'
```

**Watch out:** Order matters. Put the most specific test first. `else if` is not valid: write `elif`.

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#elif" />

## Nested if (`if` inside `if`) {#nested-if}

An `if` statement inside a block of another `if`. Indentation shows which `else` belongs to which `if`.

| Form | Meaning |
|---|---|
| `if a:⏎    if b:⏎        x` | Inner test runs only when `a` is true |
| `if a:⏎    if b:⏎        x⏎    else:⏎        y` | `else` belongs to the inner `if` |
| `if a:⏎    if b:⏎        x⏎else:⏎    y` | `else` belongs to the outer `if` |
| `if a and b:` | Flat form of a nested test with no extra branches |

```pycon
>>> a, b = True, False
>>> if a:
...     if b:
...         print("both")
...     else:
...         print("only a")
only a
```

**Watch out:** Deep nesting is hard to read. Use `and`, `elif`, or an early `return`.

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#if" />

## Conditional expression (ternary, `a if cond else b`) {#conditional-expression}

An expression that picks one of two values. Also called the ternary operator or inline if.

| Form | Meaning |
|---|---|
| `a if cond else b` | `a` if `cond` is true, otherwise `b` |
| `a if c1 else b if c2 else d` | Chain: groups as `a if c1 else (b if c2 else d)` |
| `(a if c else b) + 1` | Use parentheses when you combine it with other operators |
| `f(a if c else b)` | Works as an argument, a default value, or a return value |
| `x = [a if c else b for ...]` | Inside a comprehension, before `for` |

```pycon
>>> age = 20
>>> label = "adult" if age >= 18 else "minor"
>>> label
'adult'
>>> n = 0
>>> "neg" if n < 0 else "zero" if n == 0 else "pos"
'zero'
>>> 1, 2 if n else 3
(1, 3)
```

**Watch out:** Python evaluates `cond` first and only one of `a` and `b`. `a if c` without `else` is a `SyntaxError`.

<DocLink href="https://docs.python.org/3.15/reference/expressions.html#if-expr" />

## Truth value rules (truthiness, `bool()`) {#truth-values}

Any object works as a condition. Python tests it as true or false. Empty and zero values are false.

| Form | Meaning |
|---|---|
| `None`, `False` | False |
| `0`, `0.0`, `0j`, `Decimal(0)`, `Fraction(0)` | False: numeric zero of any type |
| `""`, `b""`, `[]`, `()`, `{}`, `set()`, `range(0)` | False: empty string or container |
| `obj.__bool__()` returns `False` | False: a class can define it |
| `obj.__len__()` returns `0` | False: used only if `__bool__` is missing |
| everything else | True, including `"0"`, `[0]`, and `" "` |

```pycon
>>> [bool(x) for x in (0, 0.0, "", [], None)]
[False, False, False, False, False]
>>> [bool(x) for x in ("0", [0], " ")]
[True, True, True]
>>> items = []
>>> "empty" if not items else "full"
'empty'
```

**Watch out:** `[] == False` is `False`, although `[]` is falsy. Write `if not items`, not `items == False`.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#truth" />
