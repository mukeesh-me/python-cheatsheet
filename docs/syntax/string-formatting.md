---
title: Other string formatting
---

# Other string formatting

Two older ways to format strings: the `str.format()` method and the `%` operator.

## `str.format()` replacement fields (`{}`, `{0}`, `{name}`) {#format-method}

Replaces each `{...}` in a string with an argument. The field can pick the argument by position or name.

| Form | Meaning |
|---|---|
| `"{}".format(a)` | Automatic numbering: first field takes the first argument, and so on |
| `"{0} {1} {0}".format(a, b)` | Manual numbering: pick by position, use one argument many times |
| `"{name}".format(name=v)` | Keyword argument |
| `"{!r}"`, `"{0!s}"`, `"{x!a}"` | Conversion, as in f-strings |
| `"{:>8.2f}"`, `"{0:,}"`, `"{x:%Y}"` | Format specifier after the colon |
| `"{:{w}}".format(a, w=8)` | Nested field in the format specifier |
| `"{}".format(*args)`, `"{k}".format(**d)` | Unpack arguments |

```pycon
>>> "{} is {}".format("pi", 3.14)
'pi is 3.14'
>>> "{1} {0} {1}".format("a", "b")
'b a b'
>>> "{name}: {v:>6.2f}".format(name="x", v=3.14159)
'x:   3.14'
>>> "{:{w}}|".format("ab", w=5)
'ab   |'
```

**Watch out:** Do not mix automatic and manual numbering in one string. That is a `ValueError`. Too few arguments give `IndexError` or `KeyError`.

<DocLink href="https://docs.python.org/3.15/library/string.html#formatstrings" />

## Index and attribute fields (`{0[1]}`, `{p.x}`) {#index-attribute}

Reads an item or an attribute of an argument inside the field.

| Form | Meaning |
|---|---|
| `{0[1]}`, `{[1]}` | Item by integer index of a list, tuple, or string |
| `{d[key]}` | Item by key. The key is a string without quotes. |
| `{0.attr}`, `{p.real}` | Attribute |
| `{0.a.b}`, `{0[1].x}` | Chain of attributes and indexes |
| `{0[1]!r:>8}` | With conversion and format specifier |

```pycon
>>> "{0[1]} {1[a]} {2.real}".format([5, 6], {"a": 7}, 3 + 4j)
'6 7 3.0'
>>> "{p.real}+{p.imag}j".format(p=3 + 4j)
'3.0+4.0j'
>>> "{0[1]}".format("abc")
'b'
```

**Watch out:** Digits in brackets are an integer index. Other text is a string key. Negative indexes and slices do not work: `{0[-1]}` is a `TypeError` for a list.

<DocLink href="https://docs.python.org/3.15/library/string.html#formatstrings" />

## Literal braces in `str.format()` (`{{`, `}}`) {#braces}

Writes a literal brace character. Double the brace.

| Form | Meaning |
|---|---|
| `{{` | A literal `{` |
| `}}` | A literal `}` |
| `{{{}}}` | A literal brace, a field, a literal brace |

```pycon
>>> "{{}} and {}".format(1)
'{} and 1'
>>> "{{{}}}".format(1)
'{1}'
>>> "{{name}}".format(name="x")
'{name}'
```

**Watch out:** `"{{name}}"` is plain text, not a field. A single unmatched brace is a `ValueError`.

<DocLink href="https://docs.python.org/3.15/library/string.html#formatstrings" />

## `str.format_map()` (format from a mapping) {#format-map}

Formats with one mapping object. The method does not copy the mapping, so `__missing__()` works.

| Form | Meaning |
|---|---|
| `s.format_map(m)` | Look up each field name in `m` |
| `"{a} {b[0]}".format_map(m)` | Index and attribute fields work too |
| `s.format(**m)` | Similar, but copies `m` into a new `dict` first |

```pycon
>>> "{a} {b}".format_map({"a": 1, "b": 2})
'1 2'
>>> class Safe(dict):
...     def __missing__(self, key):
...         return "?"
>>> "{a} {zz}".format_map(Safe(a=1))
'1 ?'
```

**Watch out:** Positional fields such as `{0}` and auto-numbered `{}` are not allowed. The keys must be names.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#str.format_map" />

## Percent formatting (`%`, printf-style) {#percent}

Formats with the `%` operator. The left side is a format string. The right side holds the values.

| Form | Meaning |
|---|---|
| `"%s" % v` | One value |
| `"%s %d" % (a, b)` | Tuple of values, one per conversion |
| `"%(name)s" % {"name": v}` | Dictionary: fields pick values by key |
| `"%%"` | A literal percent sign |
| `"%*d" % (w, v)` | Width from the argument list |
| `"%.*f" % (p, v)` | Precision from the argument list |
| `%[(key)][flags][width][.precision]type` | Full order of a conversion |

```pycon
>>> "%s is %d years" % ("Ada", 36)
'Ada is 36 years'
>>> "%(n)s=%(v).1f" % {"n": "pi", "v": 3.14159}
'pi=3.1'
>>> "%d%%" % 50, "%*d|" % (5, 42)
('50%', '   42|')
```

**Watch out:** The right side is a tuple, a dictionary, or one value. A one-element tuple needs the comma. A tuple value needs a tuple wrapper.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#old-string-formatting" />

## Percent conversion types (`%d`, `%s`, `%r`, `%x`, `%f`, `%e`, `%g`, `%c`) {#percent-types}

Chooses how a value appears in a percent format.

| Form | Meaning |
|---|---|
| `%d`, `%i`, `%u` | Signed integer in decimal. A float is cut toward zero. |
| `%o` | Octal |
| `%x`, `%X` | Hexadecimal, lowercase or uppercase |
| `%e`, `%E` | Exponent form |
| `%f`, `%F` | Fixed point. Default precision is 6. |
| `%g`, `%G` | General: fixed or exponent form |
| `%c` | One character: an `int` code point or a one-character string |
| `%s` | `str(value)` |
| `%r` | `repr(value)` |
| `%a` | `ascii(value)` |
| `%%` | A literal `%` |

```pycon
>>> "%d %x %X %o" % (255, 255, 255, 8)
'255 ff FF 10'
>>> "%e %g %.3g" % (0.000123, 0.000012345, 1234.5)
'1.230000e-04 1.2345e-05 1.23e+03'
>>> "%c%c %s %r" % (72, "i", "x", "x")
"Hi x 'x'"
```

**Watch out:** `%d` truncates `3.9` to `3`. There is no binary type in `%`. Use `format(n, 'b')`.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#old-string-formatting" />

## Percent flags, width, and precision (`#`, `0`, `-`, space, `+`) {#percent-flags}

Controls padding, sign, and alternate form of a percent conversion.

| Form | Meaning |
|---|---|
| `%#x`, `%#o` | Alternate form: prefix `0x` or `0o` |
| `%05d` | Pad with zeros |
| `%-5d` | Left-align in the width |
| `% d` | Space before positive numbers |
| `%+d` | Always show the sign |
| `%8.2f` | Width 8, two decimals |
| `%.3s` | String cut to three characters |
| `%5s` | Right-align in width 5. Strings default to right. |

```pycon
>>> "%5d|%-5d|%05d|%+d|% d" % (42, 42, 42, 42, 42)
'   42|42   |00042|+42| 42'
>>> "%#x %#o %08.3f" % (255, 8, 3.14159)
'0xff 0o10 0003.142'
>>> "%.3s|%5.2s|%-6s|" % ("abcdef", "abc", "ab")
'abc|   ab|ab    |'
```

**Watch out:** Percent formatting aligns strings right by default. The `format()` mini-language aligns them left. The `-` flag overrides `0`.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#old-string-formatting" />

## Percent with a tuple or a dictionary (argument rules) {#percent-args}

Selects how `%` reads its right side. A tuple gives positional values and a mapping gives named values.

| Form | Meaning |
|---|---|
| `"%s" % x` | One non-tuple value |
| `"%s" % (x,)` | Safe form: one-element tuple |
| `"%s" % ((1, 2),)` | Format a tuple value |
| `"%s %s" % (a, b)` | Count must match the conversions |
| `"%(a)s" % {"a": 1}` | Dictionary: every conversion needs a key |
| `"%(a)s %s"` | Mixing key and non-key conversions is an error |

```pycon
>>> "%s" % (1, 2)
Traceback (most recent call last):
  ...
TypeError: not all arguments converted during string formatting (required 1, got 2)
>>> "%s" % ((1, 2),), "%s" % [1, 2]
('(1, 2)', '[1, 2]')
>>> "%(a)s" % {"a": 1}
'1'
```

**Watch out:** `"%s" % some_tuple` fails or prints wrong text. Always write `% (value,)` when `value` might be a tuple.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#old-string-formatting" />
