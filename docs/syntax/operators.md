---
title: Operators
---

# Operators

Operators combine values into expressions. This page lists every operator, its precedence, and the related expression forms.

## Arithmetic operators (`+`, `-`, `*`, `/`, `//`, `%`, `**`) {#arithmetic}

Combines two numbers. The result type depends on the operand types.

| Form | Meaning |
|---|---|
| `a + b` | Addition. Also joins sequences of the same type. |
| `a - b` | Subtraction |
| `a * b` | Multiplication. Also repeats a sequence: `'ab' * 3`. |
| `a / b` | True division. The result is always a `float` for `int` operands. |
| `a // b` | Floor division. Rounds toward negative infinity. |
| `a % b` | Remainder. The result has the sign of `b`. Also string formatting. |
| `a ** b` | Power. Right-associative. |
| `pow(a, b, m)` | Modular power. A function, not an operator. |

```pycon
>>> 7 / 2, 7 // 2, -7 // 2, -7 % 3
(3.5, 3, -4, 2)
>>> 2 ** 3 ** 2, 2 ** -1
(512, 0.5)
>>> 'ab' * 3, [0] * 2 + [1]
('ababab', [0, 0, 1])
```

**Watch out:** `-2 ** 2` is `-4`, because `**` binds tighter than unary minus. Division by zero raises `ZeroDivisionError`.

<DocLink href="https://docs.python.org/3.15/reference/expressions.html#binary" />

## Unary operators (`+x`, `-x`, `~x`) {#unary}

Applies to one operand. `not` is a logical operator and has its own entry.

| Form | Meaning |
|---|---|
| `+x` | Unary plus. Calls `__pos__()`. |
| `-x` | Negation. Calls `__neg__()`. |
| `~x` | Bitwise inverse: `-(x + 1)` for an `int`. Calls `__invert__()`. |
| `not x` | Logical negation. Always gives a `bool`. |
| `- -x` | Unary operators can stack. Write a space between them. |

```pycon
>>> x = 5
>>> +x, -x, ~x, - -x
(5, -5, -6, 5)
>>> -True, ~5, ~-1
(-1, -6, 0)
>>> 2 ** -2
0.25
```

**Watch out:** `~` works on `int`, not on `float`. `~True` is deprecated since 3.12 and gives `-2`. Use `not`.

<DocLink href="https://docs.python.org/3.15/reference/expressions.html#unary" />

## Comparison operators (`==`, `!=`, `<`, `>`, `<=`, `>=`, chained) {#comparison}

Compares values and gives a result. Several comparisons in a row form a chain.

| Form | Meaning |
|---|---|
| `a == b` | Equal |
| `a != b` | Not equal |
| `a < b` | Less than |
| `a <= b` | Less than or equal |
| `a > b` | Greater than |
| `a >= b` | Greater than or equal |
| `a < b < c` | Chain: the same as `a < b and b < c`. `b` is evaluated once. |
| `a == b != c` | Any comparison operators can chain, including `is` and `in`. |

```pycon
>>> 1 < 2 < 3, 1 < 3 < 2
(True, False)
>>> 'a' < 'b', [1, 2] < [1, 3], (1, 2) == (1, 2)
(True, True, True)
>>> 1 == 1.0, 0.1 + 0.2 == 0.3
(True, False)
```

**Watch out:** `a < b > c` does not compare `a` with `c`. Ordering comparisons between unrelated types raise `TypeError`.

<DocLink href="https://docs.python.org/3.15/reference/expressions.html#comparisons" />

## Identity operators (`is`, `is not`) {#identity}

Tests whether two names refer to the same object. It does not compare values.

| Form | Meaning |
|---|---|
| `a is b` | True if both are the same object |
| `a is not b` | True if they are different objects |
| `x is None` | The standard test for `None` |
| `id(a) == id(b)` | The same test as `a is b` |

```pycon
>>> a = [1]
>>> b = a
>>> a is b, a is [1], a == [1]
(True, False, True)
>>> None is None, a is not None
(True, True)
```

**Watch out:** Do not use `is` with numbers or strings. Python may or may not reuse equal objects. This is a CPython detail.

<DocLink href="https://docs.python.org/3.15/reference/expressions.html#is-not" />

## Membership operators (`in`, `not in`) {#membership}

Tests whether a value is in a container.

| Form | Meaning |
|---|---|
| `x in s` | True if `x` is in `s` |
| `x not in s` | The same as `not (x in s)` |
| `sub in 'text'` | For `str`, tests for a substring |
| `k in d` | For `dict`, tests keys, not values |
| `x in s` (fallback) | Without `__contains__()`, Python uses iteration, then `__getitem__()` |

```pycon
>>> 3 in [1, 2, 3], 'at' in 'cat', 4 not in (1, 2)
(True, True, True)
>>> d = {'a': 1}
>>> 'a' in d, 1 in d, 1 in d.values()
(True, False, True)
```

**Watch out:** `in` on a list checks each item. It is slow for large lists. Use a `set` or `dict` for fast tests.

<DocLink href="https://docs.python.org/3.15/reference/expressions.html#in" />

## Logical operators (`and`, `or`, `not`, short-circuit) {#logical}

Combines conditions. `and` and `or` return one of their operands, not always a `bool`.

| Form | Meaning |
|---|---|
| `a or b` | `a` if `a` is true, else `b`. Does not evaluate `b` if `a` is true. |
| `a and b` | `a` if `a` is false, else `b`. Does not evaluate `b` if `a` is false. |
| `not a` | `True` if `a` is false, else `False` |
| `a or b or c` | The first true operand, or the last operand |
| `a and b and c` | The first false operand, or the last operand |
| `x or default` | Common idiom for a fallback value |

```pycon
>>> 0 or 'x', '' or [], 1 and 2, 0 and 1
('x', [], 2, 0)
>>> not 0, not [1]
(True, False)
>>> n = 0
>>> n != 0 and 10 / n
False
```

**Watch out:** `x or default` also replaces `0`, `''`, and `[]`. Use `x if x is not None else default` to replace only `None`.

<DocLink href="https://docs.python.org/3.15/reference/expressions.html#booleans" />

## Bitwise operators and shifts (`&`, `|`, `^`, `~`, `<<`, `>>`) {#bitwise}

Works on the binary digits of integers. `&`, `|`, and `^` also work on `bool` values.

| Form | Meaning |
|---|---|
| `a & b` | Bitwise AND |
| `a \| b` | Bitwise OR |
| `a ^ b` | Bitwise XOR (exclusive OR) |
| `~a` | Bitwise inverse |
| `a << n` | Shift left by `n` bits: `a * 2 ** n` |
| `a >> n` | Shift right by `n` bits: `a // 2 ** n` |

```pycon
>>> 6 & 3, 6 | 3, 6 ^ 3, ~6
(2, 7, 5, -7)
>>> 1 << 4, -16 >> 2
(16, -4)
>>> True & False, True ^ True
(False, False)
```

**Watch out:** A negative shift count raises `ValueError`. Shifts bind tighter than `&`, and `&` binds tighter than `^` and `\|`.

<DocLink href="https://docs.python.org/3.15/reference/expressions.html#bitwise" />

## Matrix multiplication (`@`) {#matmul}

Calls `__matmul__()`. No built-in type supports it. Libraries such as NumPy use it.

| Form | Meaning |
|---|---|
| `a @ b` | Matrix multiplication. Calls `a.__matmul__(b)`, then `b.__rmatmul__(a)`. |
| `a @= b` | In-place form. Calls `__imatmul__()` first. |

```pycon
>>> class V:
...     def __init__(self, *v): self.v = v
...     def __matmul__(self, o):
...         return sum(x * y for x, y in zip(self.v, o.v))
>>> V(1, 2) @ V(3, 4)
11
```

**Watch out:** `@` also starts a decorator, but only at the start of a line. In an expression it means matrix multiplication.

<DocLink href="https://docs.python.org/3.15/reference/expressions.html#binary" />

## Conditional expression (`x if c else y`, ternary) {#conditional-expression}

Picks one of two values. The condition is evaluated first.

| Form | Meaning |
|---|---|
| `a if c else b` | `a` if `c` is true, else `b`. Only one branch runs. |
| `a if c else b if d else e` | Chain: reads as `a if c else (b if d else e)` |
| `(a if c else b) + 1` | Use parentheses to apply an operator to the result |
| `lambda: a if c else b` | In a `lambda` body, the whole expression is the body |

```pycon
>>> n = 5
>>> 'odd' if n % 2 else 'even'
'odd'
>>> 'neg' if n < 0 else 'zero' if n == 0 else 'pos'
'pos'
>>> 1 if 0 else 2 + 10
12
```

**Watch out:** The `else` branch takes the whole `2 + 10`. Add parentheses to make the grouping clear.

<DocLink href="https://docs.python.org/3.15/reference/expressions.html#if-expr" />

## Assignment expression (`:=`, walrus) {#assignment-expression}

Assigns a value to a name inside an expression, and gives that value.

| Form | Meaning |
|---|---|
| `(n := expr)` | Assign `expr` to `n`, and give the value |
| `if (n := len(a)) > 3:` | Use in a condition |
| `while chunk := f.read(8):` | Use as a loop test. No parentheses needed here. |
| `[y for x in xs if (y := f(x))]` | In a comprehension, the name binds in the enclosing scope |
| `f(x := 1)` | Allowed as an argument without parentheses |
| `x := 1` | Error at statement level. Use `x = 1`, or add parentheses. |

```pycon
>>> data = [1, 5, 9]
>>> if (n := len(data)) > 2:
...     print(n)
3
>>> [y for x in data if (y := x * 2) > 5]
[10, 18]
>>> y
18
```

**Watch out:** The target must be a plain name, not `a.b` or `a[i]`. Without parentheses, `:=` is an error in many places, such as `x = y := 1`.

<SinceBadge v="3.8" />

<DocLink href="https://docs.python.org/3.15/reference/expressions.html#assignment-expressions" />

## Set and dictionary operators (`|`, `&`, `-`, `^`, dict merge) {#set-dict-operators}

Sets support algebra operators. Dictionaries support merge with `|` and `|=`.

| Form | Meaning |
|---|---|
| `s \| t` | Set union |
| `s & t` | Set intersection |
| `s - t` | Set difference: items in `s` not in `t` |
| `s ^ t` | Symmetric difference: items in exactly one set |
| `s \|= t`, `s &= t`, `s -= t`, `s ^= t` | In-place forms. Change `s`. |
| `d \| e` | Dict merge: a new dictionary. Keys in `e` win. <SinceBadge v="3.9" /> |
| `d \|= e` | Update `d` in place. `e` can be any mapping or iterable of pairs. <SinceBadge v="3.9" /> |

```pycon
>>> {1, 2} | {2, 3}, {1, 2} & {2, 3}
({1, 2, 3}, {2})
>>> {1, 2, 3} - {2}, {1, 2} ^ {2, 3}
({1, 3}, {1, 3})
>>> d = {'a': 1}
>>> d | {'a': 2, 'b': 3}
{'a': 2, 'b': 3}
>>> d |= [('c', 4)]; d
{'a': 1, 'c': 4}
```

**Watch out:** `set | list` raises `TypeError`. Use the `.union()` method for any iterable. `d | e` needs two dictionaries.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#types-set" />

## Primaries (attribute `.`, subscription `[]`, call `()`) {#primaries}

Primaries bind tighter than any operator. They chain from left to right.

| Form | Meaning |
|---|---|
| `x.name` | Attribute reference |
| `x[i]` | Subscription: item `i` of `x`. See indexing and slicing. |
| `x[i:j]` | Slicing |
| `x(a, b=1)` | Call with arguments |
| `x(a for a in xs)` | Call with one generator expression as the only argument |
| `x()` | Call without arguments |
| `x.f(1)[0].g` | Chain of primaries |

```pycon
>>> s = 'a,b'
>>> s.upper().split(',')[0]
'A'
>>> sum(n * n for n in range(4))
14
>>> (1).bit_length(), 1 .real
(1, 1)
```

**Watch out:** `1.real` is a syntax error, because `1.` is a float. Write `(1).real` or `1 .real`.

<DocLink href="https://docs.python.org/3.15/reference/expressions.html#primaries" />

## Parentheses and grouping (`( )`, tuples with commas) {#grouping}

Parentheses group an expression. A comma makes a tuple, not the parentheses.

| Form | Meaning |
|---|---|
| `(a + b) * c` | Group to change the order |
| `(x)` | The same as `x`. Not a tuple. |
| `x,` or `(x,)` | A tuple with one item |
| `a, b` or `(a, b)` | A tuple with two items |
| `()` | The empty tuple |
| `(yield)` | A parenthesized `yield` expression |
| `(a, *rest)` | Tuple with unpacking |

```pycon
>>> type((1)), type((1,)), type(())
(<class 'int'>, <class 'tuple'>, <class 'tuple'>)
>>> t = 1, 2
>>> t, (*t, 3)
((1, 2), (1, 2, 3))
```

**Watch out:** A trailing comma creates a tuple: `x = 1,` gives `(1,)`. This often happens by mistake.

<DocLink href="https://docs.python.org/3.15/reference/expressions.html#parenthesized" />

## Operator precedence (table, associativity) {#precedence}

Lists operators from the lowest to the highest precedence. Operators in the same row have the same precedence.

| Form | Meaning |
|---|---|
| `:=` | Lowest. Assignment expression. Needs parentheses in most places. |
| `lambda` | Lambda expression |
| `x if c else y` | Conditional expression. Right-to-left. |
| `or` | Boolean OR |
| `and` | Boolean AND |
| `not x` | Boolean NOT |
| `in`, `not in`, `is`, `is not`, `<`, `<=`, `>`, `>=`, `!=`, `==` | Comparisons. They chain. |
| `\|` | Bitwise OR |
| `^` | Bitwise XOR |
| `&` | Bitwise AND |
| `<<`, `>>` | Shifts |
| `+`, `-` | Addition and subtraction |
| `*`, `@`, `/`, `//`, `%` | Multiplication, matrix multiplication, division, floor division, remainder |
| `+x`, `-x`, `~x` | Unary operators |
| `**` | Power. Right-to-left. It binds less tightly than a unary operator on its right. |
| `await x` | Await expression |
| `x[i]`, `x[i:j]`, `x(...)`, `x.attr` | Subscription, slicing, call, attribute |
| `(...)`, `[...]`, `{...}` | Highest. Groups, displays, and comprehensions. |
| Associativity | Left to right, except `**`, `if`/`else`, and comparison chains |

```pycon
>>> 2 + 3 * 4, (2 + 3) * 4
(14, 20)
>>> not 1 == 2, 1 or 0 and 0
(True, 1)
>>> -2 ** 2, 2 ** -1, 2 ** 3 ** 2
(-4, 0.5, 512)
```

**Watch out:** `not x == y` means `not (x == y)`. `a or b and c` means `a or (b and c)`.

<DocLink href="https://docs.python.org/3.15/reference/expressions.html#operator-precedence" />
