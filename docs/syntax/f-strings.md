---
title: f-strings and template strings
---

# f-strings and template strings

An f-string puts expressions inside a string literal. A template string (t-string) keeps those parts separate.

## f-string syntax (`f"{expr}"`, formatted string literal) {#f-string}

Writes a string with replacement fields in braces. Python evaluates each field when the line runs.

| Form | Meaning |
|---|---|
| `f"text {expr} text"` | Replace `{expr}` with `format(expr, '')` |
| `f'...'`, `F"..."` | Single quotes. The `f` is not case-sensitive. |
| `f"""..."""` | Triple-quoted f-string |
| `rf"..."`, `fr"..."`, `Rf"..."` | Raw f-string: backslashes in the literal text stay as they are |
| `{expr}` | Replacement field with an expression |
| `{expr=}` | Field with the debugging specifier |
| `{expr!r}` | Field with a conversion |
| `{expr:spec}` | Field with a format specifier |
| `{expr=!r:spec}` | All parts together, in this order |
| `f"a" "b" f"{c}"` | Adjacent literals join. The result is one `str`. |

```pycon
>>> name, n = "Ada", 3
>>> f"{name} has {n} items"
'Ada has 3 items'
>>> f"{name}" "!" f" {n + 1}"
'Ada! 4'
>>> type(f"{n}")
<class 'str'>
```

**Watch out:** An f-string is an expression, not a constant. A `u`, `b`, or `t` prefix cannot combine with `f`.

<DocLink href="https://docs.python.org/3.15/reference/lexical_analysis.html#formatted-string-literals" />

## Expressions in fields (any expression, `lambda`, `:=`) {#expressions}

Puts a Python expression between the braces. Names are looked up where the f-string runs.

| Form | Meaning |
|---|---|
| `{a + b}` | Arithmetic and other operators |
| `{d['k']}`, `{obj.attr}`, `{f(x)}` | Subscript, attribute, call |
| `{x if c else y}` | Conditional expression |
| `{*args,}` | Starred expression in a tuple: shows a tuple. `{*args}` alone is an error. |
| `{(lambda: 1)()}` | `lambda` needs parentheses, because `:` starts the format specifier |
| `{(y := 5)}` | Assignment expression needs parentheses |
| `{ {1, 2} }` | Add a space so `{{` is not read as an escaped brace |
| `{x:{w}}` | Fields can nest in the format specifier (see nested fields) |

```pycon
>>> x, d = 7, {"k": 1}
>>> f"{x * 2} {d['k']} {'big' if x > 5 else 'small'}"
'14 1 big'
>>> f"{(lambda: 1)()} {(y := 5)} {y}"
'1 5 5'
>>> f"{ {1, 2} }"
'{1, 2}'
```

**Watch out:** An empty field `f"{}"` is a `SyntaxError`. Spaces around the expression are allowed.

<DocLink href="https://docs.python.org/3.15/reference/lexical_analysis.html#formatted-string-literals" />

## Debugging specifier (`=`, self-documenting f-string) {#debug-specifier}

Adds the expression text and an equals sign before its value. Useful for quick debugging output.

| Form | Meaning |
|---|---|
| `{x=}` | Shows `x=` and then `repr(x)` |
| `{x = }` | Spaces around `=` stay in the output |
| `{x+1=}` | Works for any expression |
| `{x=!s}` | Explicit conversion replaces the default `repr()` |
| `{x=:.2f}` | A format specifier alone keeps the default `format()` conversion |
| `{x=!r:>8}` | Conversion and format specifier |

```pycon
>>> x, name, pi = 10, "Ada", 3.14159
>>> f"{x=} {x + 1=} {x = }"
'x=10 x + 1=11 x = 10'
>>> f"{name=} {name=!s}"
"name='Ada' name=Ada"
>>> f"{pi=:.2f}"
'pi=3.14'
```

**Watch out:** Without a format specifier or conversion, `=` uses `repr()`, not `str()`. The text before the value is the source text, including spaces.

<SinceBadge v="3.8" />

<DocLink href="https://docs.python.org/3.15/reference/lexical_analysis.html#formatted-string-literals" />

## Conversion (`!r`, `!s`, `!a`, exclamation mark) {#conversion}

Applies `repr()`, `str()`, or `ascii()` to the value before the format specifier.

| Form | Meaning |
|---|---|
| `{x!s}` | `str(x)` |
| `{x!r}` | `repr(x)` |
| `{x!a}` | `ascii(x)`: like `repr()`, but escapes non-ASCII characters |
| `{x!r:>8}` | Conversion first, then the format specifier |
| `{x}` | No conversion: `format(x, '')` |

```pycon
>>> s = "café"
>>> f"{s} {s!s} {s!r}"
"café café 'café'"
>>> f"{s!a}"
"'caf\\xe9'"
>>> f"{s!r:>9}|"
"   'café'|"
```

**Watch out:** Only `s`, `r`, and `a` are valid. Any other letter is a `SyntaxError`. No space is allowed between `!` and the letter.

<DocLink href="https://docs.python.org/3.15/reference/lexical_analysis.html#formatted-string-literals" />

## Format specifier in a field (`:spec`, colon) {#format-specifier}

Passes the text after the colon to `format()` for the value. The type decides what it means.

| Form | Meaning |
|---|---|
| `{x:.2f}` | Float with two decimals |
| `{x:>10}` | Right-align in a width of 10 |
| `{n:,}` | Group digits with commas |
| `{n:#x}` | Hexadecimal with `0x` prefix |
| `{when:%Y-%m-%d}` | Types such as `datetime` define their own spec |
| `{x:{w}.{p}f}` | Spec with nested fields |

```pycon
>>> from datetime import date
>>> pi, n = 3.14159, 1234567
>>> f"{pi:.2f} {pi:>8.1f}| {n:,} {n:#x}"
'3.14      3.1| 1,234,567 0x12d687'
>>> f"{date(2026, 12, 10):%d %b %Y}"
'10 Dec 2026'
```

**Watch out:** A bad spec fails at run time with `ValueError`, not when the code is compiled. See the format specification page for all parts.

<DocLink href="https://docs.python.org/3.15/reference/lexical_analysis.html#formatted-string-literals" />

## Nested fields (`{x:{width}}`) {#nested-fields}

Uses a replacement field inside a format specifier. The inner value fills part of the spec.

| Form | Meaning |
|---|---|
| `{x:{w}}` | Width from variable `w` |
| `{x:.{p}f}` | Precision from variable `p` |
| `{x:{fill}^{w}}` | Fill character, align, and width together |
| `{x:{w}.{p}}` | Width and precision |
| `{x:{w:{inner}}}` | Nesting deeper than one level is allowed since 3.12 |

```pycon
>>> pi, w, p = 3.14159, 10, 3
>>> f"{pi:{w}.{p}f}|"
'     3.142|'
>>> fill = "*"
>>> f"{'hi':{fill}^{w}}"
'****hi****'
```

**Watch out:** A nested field can have its own conversion and format specifier. Before 3.12, only one level was allowed.

<DocLink href="https://docs.python.org/3.15/reference/lexical_analysis.html#formatted-string-literals" />

## Quotes, backslashes, and comments in fields (PEP 701) {#quotes}

Reuses the outer quote character inside a field. Backslashes and comments are also allowed there.

| Form | Meaning |
|---|---|
| `f"{d["k"]}"` | Same quote as the outer string |
| `f"{'\n'.join(xs)}"` | Backslash inside a field |
| `f"{x # note⏎}"` | Comment inside a multi-line field |
| `f"{f"{x}"}"` | An f-string inside an f-string, to any depth |
| `f'{d['k']}'` | Same quote rule with single quotes |

```pycon
>>> d, xs = {"k": 1}, ["a", "b"]
>>> f"{d["k"]}"
'1'
>>> f"{"\n".join(xs)!r}"
"'a\\nb'"
>>> f"{f"{d["k"] + 1}"}"
'2'
```

**Watch out:** Before 3.12, all of these were errors. Code that must run on 3.11 or older needs a different quote inside the field.

<SinceBadge v="3.12" />

<DocLink href="https://docs.python.org/3.15/reference/lexical_analysis.html#formatted-string-literals" />

## Multi-line fields (line breaks in `{}`) {#multiline}

Allows a line break inside a field, even in a single-quoted f-string.

| Form | Meaning |
|---|---|
| `f"{⏎  x⏎}"` | Line breaks inside the braces, in a one-quote string |
| `f"""a⏎{x}⏎b"""` | Triple-quoted: line breaks in the literal text |
| `f"""{⏎  x +⏎  1⏎}"""` | Multi-line expression in a triple-quoted string |
| `f"a" ⏎ f"b"` | Parenthesized adjacent literals for long lines |

```pycon
>>> x = 4
>>> f"{
...     x
...     + 1
... }"
'5'
>>> f"""x is
... {x}"""
'x is\n4'
```

**Watch out:** A line break in the literal text of a single-quoted f-string is still an error. Only the part inside braces can span lines.

<SinceBadge v="3.12" />

<DocLink href="https://docs.python.org/3.15/reference/lexical_analysis.html#formatted-string-literals" />

## Literal braces (`{{`, `}}`, escaped braces) {#braces}

Writes one brace character. Double the brace to get a literal brace in the output.

| Form | Meaning |
|---|---|
| `{{` | A literal `{` |
| `}}` | A literal `}` |
| `{{{x}}}` | A literal brace, the field, a literal brace |
| `{{x}}` | Literal text `{x}`: not a field |

```pycon
>>> x = 5
>>> f"{{x}} and {x}"
'{x} and 5'
>>> f"{{{x}}}"
'{5}'
```

**Watch out:** A single `}` outside a field is a `SyntaxError`. The `str.format()` method uses the same doubling rule.

<DocLink href="https://docs.python.org/3.15/reference/lexical_analysis.html#formatted-string-literals" />

## Template strings (`t"..."`, t-string, `string.templatelib`) {#template-strings}

Writes a string with fields that make a `Template` object, not a `str`. Code can then process the parts.

| Form | Meaning |
|---|---|
| `t"Hi {name}"` | Template string. The value is a `Template`. |
| `t'...'`, `T"..."`, `t"""..."""` | Other quote forms and case |
| `rt"..."`, `tr"..."` | Raw t-string |
| `{x=}`, `{x!r}`, `{x:spec}` | Same field syntax as f-strings. No code runs the conversion or the spec. |
| `t.strings` | Tuple of the literal text parts |
| `t.interpolations` | Tuple of `Interpolation` objects |
| `t.values` | Tuple of the field values |
| `iter(t)` | Text and `Interpolation` parts in order, with no empty strings |
| `i.value`, `i.expression`, `i.conversion`, `i.format_spec` | Parts of one `Interpolation` |
| `convert(value, conversion)` | Apply `'r'`, `'s'`, `'a'`, or `None` |
| `t1 + t2` | Join two templates. `Template + str` is a `TypeError`. |

```pycon
>>> from string.templatelib import Template, convert
>>> name, n = "Ada", 3
>>> t = t"Hi {name!r}, {n:03d}"
>>> t.strings, t.values
(('Hi ', ', ', ''), ('Ada', 3))
>>> i = t.interpolations[1]
>>> i.expression, i.conversion, i.format_spec
('n', None, '03d')
>>> format(convert(i.value, i.conversion), i.format_spec)
'003'
```

**Watch out:** A `Template` is not a `str`. `str(t)` does not join the parts. Write a function that renders it. A `t` prefix cannot combine with `f`, `b`, or `u`.

<SinceBadge v="3.14" />

<DocLink href="https://docs.python.org/3.15/reference/lexical_analysis.html#template-string-literals" />
