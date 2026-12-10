---
title: 'Pattern matching'
---

# Pattern matching

The `match` statement compares a subject value with patterns and runs the block of the first pattern that fits.

## Match statement (`match`, `case`) {#match}

Tests a subject against `case` patterns in order. The first pattern that fits runs its block.

| Form | Meaning |
|---|---|
| `match x:⏎    case pattern:⏎        ...` | One subject, one or more `case` blocks |
| `case pattern if cond:` | `case` block with a guard |
| `match a, b:` | Subject is the tuple `(a, b)` |
| `match *a, b:` | Subject is a tuple with unpacking |
| `match (y := f()):` | Subject can be an assignment expression |
| `case _:` | Last block that catches every subject |
| `case p1, p2:` | Open sequence pattern, no brackets |

```pycon
>>> def kind(v):
...     match v:
...         case 0:
...             return 'zero'
...         case 1 | 2:
...             return 'small'
...         case _:
...             return 'other'
>>> kind(0), kind(2), kind(9)
('zero', 'small', 'other')
```

**Watch out:** If no `case` fits, Python does nothing and goes on. `match` and `case` are soft keywords: they stay valid as names elsewhere.

<SinceBadge v="3.10" />

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#match" />

## Literal patterns (`1`, `'a'`, `None`) {#literal-patterns}

Matches a subject that equals a number or string, or that is `None`, `True`, or `False`.

| Form | Meaning |
|---|---|
| `case 42:` | Integer, matched with `==` |
| `case -1.5:` | Signed float |
| `case 1+2j:` | Complex number: real part, sign, imaginary part |
| `case 'a' 'b':` | String, adjacent strings join |
| `case b'ab':` | Bytes |
| `case None:` | Matched with `is` |
| `case True:`, `case False:` | Matched with `is` |

```pycon
>>> def f(v):
...     match v:
...         case True: return 'true'
...         case 1: return 'one'
...         case 'a' 'b': return 'ab'
...         case -2.5: return 'neg'
>>> f(True), f(1), f(1.0), f('ab'), f(-2.5)
('true', 'one', 'one', 'ab', 'neg')
```

**Watch out:** F-strings and expressions such as `1+2` are not valid patterns. `1` also matches `1.0` and `True`, because `==` is used.

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#literal-patterns" />

## Capture pattern (`name`) {#capture-patterns}

A bare name always matches and binds the subject to that name.

| Form | Meaning |
|---|---|
| `case x:` | Matches anything, binds `x` |
| `case [x, y]:` | Binds each item to a name |
| `case (1, y):` | Mixes a literal and a capture |
| `case {'k': v}:` | Binds the value of a key |

```pycon
>>> match (1, 2):
...     case (1, y):
...         print(y)
2
```

**Watch out:** A bare name is a capture, not a comparison. To compare with a constant, write a dotted name such as `Color.RED`.

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#capture-patterns" />

## Wildcard pattern (`_`, underscore) {#wildcard}

Matches anything and binds no name. Use it as a default case or to skip a part.

| Form | Meaning |
|---|---|
| `case _:` | Default case |
| `case (_, y):` | Ignore the first item |
| `case [_, _, *rest]:` | Ignore two items |
| `case [*_]:` | Any sequence; discard the items |
| `case P(x=_):` | Require the attribute, ignore its value |

```pycon
>>> match (1, 2, 3):
...     case (_, _, z):
...         print(z)
3
>>> _ = 'old'
>>> match 5:
...     case _: pass
>>> _
'old'
```

**Watch out:** `_` is a pattern here, not a name. It never binds, and `as _` is a syntax error.

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#wildcard-patterns" />

## Value pattern (`Color.RED`, dotted name) {#value-patterns}

A dotted name looks up a value and matches a subject that equals it.

| Form | Meaning |
|---|---|
| `case Color.RED:` | Compare with `==` to an attribute |
| `case mod.CONST:` | Name from a module |
| `case a.b.c:` | Any depth of attributes |
| `case {Color.RED: v}:` | Dotted name as a mapping key |

```pycon
>>> import math
>>> from enum import Enum
>>> class Color(Enum):
...     RED = 1
>>> match Color.RED:
...     case Color.RED: print('red')
red
>>> match math.pi:
...     case math.pi: print('pi')
pi
```

**Watch out:** Python reads the dotted name when the case runs. A name without a dot is a capture.

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#value-patterns" />

## Group pattern (`(pattern)`) {#group-patterns}

Parentheses group a pattern. They change precedence and add no meaning of their own.

| Form | Meaning |
|---|---|
| `case (1 \| 2):` | Group around an OR pattern |
| `case (x):` | Same as `case x:` |
| `case ((a, b) as pair):` | Group around an AS pattern |
| `case (1, 2):` | Not a group: a sequence pattern |

```pycon
>>> match 2:
...     case (1 | 2) as n:
...         print(n)
2
```

**Watch out:** A group has no comma. `(x)` is a group; `(x,)` is a sequence of one item.

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#group-patterns" />

## Sequence pattern (`[a, *rest]`) {#sequence-patterns}

Matches a sequence of a given length and tests each item. A star name takes the rest.

| Form | Meaning |
|---|---|
| `case [a, b]:` | Sequence with exactly two items |
| `case (a, b):` | Same, with parentheses |
| `case a, b:` | Same, without brackets |
| `case []:`, `case ():` | Empty sequence |
| `case [a,]:` | One item (trailing comma) |
| `case [first, *rest]:` | At least one item; `rest` is a list |
| `case [*_, last]:` | Last item; one star only |
| `case [a, [b, c]]:` | Nested patterns |

```pycon
>>> match [1, 2, 3, 4]:
...     case [first, *mid, last]:
...         print(first, mid, last)
1 [2, 3] 4
>>> for v in ([1, 2], (1, 2), 'ab', {1: 2}):
...     match v:
...         case [_, _]: print(type(v).__name__)
list
tuple
```

**Watch out:** `str`, `bytes`, and `bytearray` never match a sequence pattern. A pattern can have only one star.

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#sequence-patterns" />

## Mapping pattern (`{'k': p, **rest}`) {#mapping-patterns}

Matches a mapping that has the listed keys. Extra keys are allowed.

| Form | Meaning |
|---|---|
| `case {}:` | Any mapping, also an empty one |
| `case {'a': 1}:` | Key `'a'` exists and its value is `1` |
| `case {'a': x, 'b': y}:` | Several keys; binds values |
| `case {'a': x, **rest}:` | `rest` is a `dict` with the other keys |
| `case {**rest}:` | `rest` is a copy of the whole mapping |
| `case {Color.RED: v}:` | Key from a dotted name |

```pycon
>>> match {'a': 1, 'b': 2, 'c': 3}:
...     case {'a': x, **rest}:
...         print(x, rest)
1 {'b': 2, 'c': 3}
```

**Watch out:** Keys must be literals or dotted names, not captures. `**rest` must come last, and `**_` is not allowed.

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#mapping-patterns" />

## Class pattern (`Point(x=0)`) {#class-patterns}

Matches an instance of a class, then tests its attributes with sub-patterns.

| Form | Meaning |
|---|---|
| `case C():` | Instance of `C` (`isinstance`) |
| `case C(p1, p2):` | Positional: uses `__match_args__` |
| `case C(a=p):` | Keyword: tests attribute `a` |
| `case C(p1, a=p2):` | Positional first, then keyword |
| `case mod.C(...):` | Class from a dotted name |
| `case int(n):` | Built-in type: one positional pattern fits the whole subject |

```pycon
>>> from dataclasses import dataclass
>>> @dataclass
... class P:
...     x: int
...     y: int
>>> match P(0, 5):
...     case P(x=0, y=y): print('on y axis', y)
...     case P(a, b): print(a, b)
on y axis 5
```

**Watch out:** A class without `__match_args__` rejects positional patterns with `TypeError`. Dataclasses and named tuples set it for you.

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#class-patterns" />

## OR pattern (`p1 | p2`) {#or-patterns}

Matches when any alternative matches. Python tries them from left to right.

| Form | Meaning |
|---|---|
| `case 1 \| 2 \| 3:` | Any of several literals |
| `case [x] \| [x, _]:` | Alternatives bind the same names |
| `case str() \| bytes():` | Alternatives of classes |
| `case (1 \| 2) as n:` | OR pattern with AS |

```pycon
>>> def f(v):
...     match v:
...         case [x] | [x, _]: return x
...         case 'a' | 'b': return 'ab'
>>> f([7]), f([7, 8]), f('b')
(7, 7, 'ab')
```

**Watch out:** Every alternative must bind the same names. A capture or `_` alternative makes the rest unreachable, which is a syntax error.

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#or-patterns" />

## AS pattern (`pattern as name`) {#as-patterns}

Matches the pattern on the left, then binds the whole subject to the name.

| Form | Meaning |
|---|---|
| `case [a, b] as pair:` | Bind the whole sequence |
| `case 1 \| 2 as n:` | Bind which alternative matched |
| `case {'k': int() as v}:` | Bind a nested part |
| `case P(x=0) as p:` | Bind the object |

```pycon
>>> match [1, 2]:
...     case [a, b] as pair:
...         print(a, b, pair)
1 2 [1, 2]
>>> match 2:
...     case 1 | 2 as n: print(n)
2
```

**Watch out:** `as` covers the whole OR pattern on its left: `1 | 2 as n` means `(1 | 2) as n`. The target cannot be `_`.

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#as-patterns" />

## Guard (`case pattern if cond`) {#guard}

An `if` condition after the pattern. The block runs only when the condition is true.

| Form | Meaning |
|---|---|
| `case p if cond:` | Run when `p` fits and `cond` is true |
| `case [a, b] if a < b:` | Condition uses captured names |
| `case x if (y := f(x)):` | Condition can be an assignment expression |

```pycon
>>> def f(v):
...     match v:
...         case [a, b] if a > b: return 'down'
...         case [a, b]: return 'up'
>>> f([2, 1]), f([1, 2])
('down', 'up')
```

**Watch out:** Python binds the names before it runs the guard. If the guard is false, the names stay bound.

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#case" />

## Match arguments (`__match_args__`) {#match-args}

A class attribute that lists attribute names for positional class patterns.

| Form | Meaning |
|---|---|
| `__match_args__ = ('x', 'y')` | `C(a, b)` tests `x` and `y` |
| `__match_args__ = ()` | No positional patterns allowed |
| `@dataclass` | Sets it from the fields |
| `namedtuple` | Sets it from the field names |

```pycon
>>> class Pt:
...     __match_args__ = ('x', 'y')
...     def __init__(self, x, y):
...         self.x, self.y = x, y
>>> match Pt(3, 4):
...     case Pt(a, b): print(a, b)
3 4
```

**Watch out:** Give more positional patterns than names and Python raises `TypeError`. A built-in type such as `int` takes one positional pattern for the subject.

<DocLink href="https://docs.python.org/3.15/reference/datamodel.html#object.__match_args__" />

## Irrefutable patterns (`case _`, `case x`) {#irrefutable}

A pattern that cannot fail. Only the last `case` block may use one.

| Form | Meaning |
|---|---|
| `case _:` | Irrefutable: wildcard |
| `case name:` | Irrefutable: capture |
| `case (_ as x):` | Irrefutable: AS of an irrefutable pattern |
| `case 1 \| x:` | Error: an OR pattern with a capture must bind the same names |
| `case x if cond:` | Not irrefutable: the guard can fail |

```pycon
>>> match 1:
...     case x: pass
...     case 2: pass
Traceback (most recent call last):
  ...
SyntaxError: name capture 'x' makes remaining patterns unreachable
```

**Watch out:** A guarded `case x if cond:` may come before other blocks. A plain irrefutable block may not.

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#irrefutable-case" />

## Name binding rules (`case x`, scope) {#name-binding}

Capture names are ordinary variables in the enclosing scope. They stay after the `match` statement ends.

| Form | Meaning |
|---|---|
| `case [x, x]:` | Error: a name binds once per pattern |
| `case 1 \| x:` | Error: alternatives bind different names |
| `case x if x > 0:` | Guard sees the bound name |
| `case C.x:` | Dotted name looks up a value; it never binds |
| `case _:` | The wildcard never binds |

```pycon
>>> match [1, 2]:
...     case [a, b]: pass
>>> a, b
(1, 2)
>>> match [1, 1]:
...     case [x, x]: pass
Traceback (most recent call last):
  ...
SyntaxError: multiple assignments to name 'x' in pattern
```

**Watch out:** Do not read names from a `case` block that failed. A failed guard leaves its names bound.

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#capture-patterns" />
