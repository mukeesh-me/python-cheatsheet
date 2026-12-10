---
title: Literals
---

# Literals

Literals write a fixed value directly in the source code.

## Integer literals (`0b`, `0o`, `0x`, underscores) {#integers}

Writes a whole number in base 10, 2, 8, or 16.

| Form | Meaning |
|---|---|
| `42` | Decimal |
| `0` and `00` | Zero. Only zero can have leading zeros. |
| `0b1010` or `0B1010` | Binary (base 2) |
| `0o17` or `0O17` | Octal (base 8) |
| `0xff` or `0XFF` | Hexadecimal (base 16). The digits are not case-sensitive. |
| `1_000_000` | Underscores between digits, for readability |
| `0x_ff_ff` | One underscore is allowed after the base prefix |
| `-5` | Not a literal: unary minus applied to `5` |

```pycon
>>> 0b1010, 0o17, 0xff
(10, 15, 255)
>>> 1_000_000 + 0x_ff
1000255
>>> 2 ** 100
1267650600228229401496703205376
```

**Watch out:** `007` is a `SyntaxError`. Use `0o7` for octal. Two underscores together or a trailing underscore are also errors.

<DocLink href="https://docs.python.org/3.15/reference/lexical_analysis.html#integers" />

## Floating-point literals (decimal point, exponent `e`) {#floats}

Writes a number with a decimal point, an exponent, or both.

| Form | Meaning |
|---|---|
| `3.14` | Decimal point |
| `10.` | Digits before the point only |
| `.5` | Digits after the point only |
| `1e10` or `1E10` | Exponent: 1 × 10¹⁰ |
| `1.5e-3` | Point and negative exponent: 0.0015 |
| `1_000.000_1` | Underscores between digits |
| `1e1_0` | Underscores in the exponent |

```pycon
>>> 10., .5, 1.5e-3, 1E3
(10.0, 0.5, 0.0015, 1000.0)
>>> 0.1 + 0.2
0.30000000000000004
>>> float.fromhex('0x1.8p1')
3.0
```

**Watch out:** There is no hexadecimal float literal. Use `float.fromhex()`. Float values are binary approximations, so `0.1 + 0.2 != 0.3`.

<DocLink href="https://docs.python.org/3.15/reference/lexical_analysis.html#floating" />

## Imaginary literals (`j` suffix) {#imaginary}

Writes the imaginary part of a complex number with a `j` or `J` suffix.

| Form | Meaning |
|---|---|
| `3j` or `3J` | Integer digits with suffix |
| `0.5j` | Float with suffix |
| `1e3j` | Exponent with suffix |
| `1_0j` | Underscores with suffix |
| `1 + 2j` | Not one literal: an integer plus an imaginary literal |

```pycon
>>> 3J, 1e3j
(3j, 1000j)
>>> z = 1 + 2j
>>> z.real, z.imag
(1.0, 2.0)
```

**Watch out:** `j` alone is a name, not `1j`. Write `1j` for the imaginary unit.

<DocLink href="https://docs.python.org/3.15/reference/lexical_analysis.html#imaginary" />

## String literals (quote forms) {#strings}

Writes text in single or double quotes. The two forms give the same `str` value.

| Form | Meaning |
|---|---|
| `'text'` | Single quotes |
| `"text"` | Double quotes |
| `"it's"` | Single quote inside double quotes, no escape needed |
| `'say "hi"'` | Double quotes inside single quotes |
| `'it\'s'` | Escaped quote of the same kind |
| `''` or `""` | Empty string |

```pycon
>>> 'text' == "text"
True
>>> "it's", 'say "hi"', 'it\'s'
("it's", 'say "hi"', "it's")
```

**Watch out:** A single-quoted or double-quoted string cannot contain a raw line break. Use `\n` or a triple-quoted string.

<DocLink href="https://docs.python.org/3.15/reference/lexical_analysis.html#strings" />

## Triple-quoted strings (`'''`, `"""`) {#triple-quoted}

Writes a string that can contain line breaks and both kinds of quotes.

| Form | Meaning |
|---|---|
| `"""text"""` | Triple double quotes |
| `'''text'''` | Triple single quotes |
| `"""line 1⏎line 2"""` | The line break is part of the value |
| `"""\⏎text"""` | A backslash at the end of a line removes that line break |

```pycon
>>> s = """a
... b"""
>>> s
'a\nb'
>>> """\
... no leading newline"""
'no leading newline'
```

**Watch out:** Indentation inside the quotes is part of the value. Use `textwrap.dedent()` to remove it.

<DocLink href="https://docs.python.org/3.15/reference/lexical_analysis.html#strings" />

## String prefixes (`r`, `b`, `f`, `t`, `u`) {#string-prefixes}

A prefix before the opening quote changes how Python reads the literal.

| Form | Meaning |
|---|---|
| `r'...'` | Raw string: backslashes are literal characters |
| `b'...'` | Bytes literal, not `str` |
| `f'...'` | f-string: fields in `{}` are evaluated |
| `t'...'` | Template string: gives a `string.templatelib.Template` object <SinceBadge v="3.14" /> |
| `u'...'` | Unicode string. The same as no prefix. Kept for Python 2 code. |
| `rb'...'`, `br'...'` | Raw bytes |
| `rf'...'`, `fr'...'` | Raw f-string |
| `rt'...'`, `tr'...'` | Raw template string <SinceBadge v="3.14" /> |
| `R`, `B`, `F`, `T`, `U` | Uppercase forms. Prefixes are not case-sensitive: `Rb'...'` is valid. |

```pycon
>>> r'C:\new', len(r'\n')
('C:\\new', 2)
>>> name = 'Ada'
>>> f'Hi {name}', type(t'Hi {name}').__name__
('Hi Ada', 'Template')
```

**Watch out:** These combinations are errors: `u` with any other prefix, `b` with `f` or `t`, and `f` with `t`. A raw string cannot end in an odd number of backslashes.

<DocLink href="https://docs.python.org/3.15/reference/lexical_analysis.html#strings" />

## Escape sequences (`\n`, `\t`, `\x`, `\u`, `\N{...}`) {#escape-sequences}

A backslash and the next characters give one special character. Raw strings ignore escapes.

| Form | Meaning |
|---|---|
| `\⏎` (backslash, line break) | Ignored: removes the line break |
| `\\` | Backslash |
| `\'` | Single quote |
| `\"` | Double quote |
| `\a` | Bell (BEL, 0x07) |
| `\b` | Backspace (BS, 0x08) |
| `\f` | Form feed (FF, 0x0c) |
| `\n` | Line feed (LF, 0x0a) |
| `\r` | Carriage return (CR, 0x0d) |
| `\t` | Horizontal tab (TAB, 0x09) |
| `\v` | Vertical tab (VT, 0x0b) |
| `\ooo` | Character with octal value `ooo`, one to three digits, maximum `\377` |
| `\xhh` | Character with hexadecimal value `hh`, exactly two digits |
| `\N{name}` | Unicode character by name. `str` only. |
| `\uxxxx` | Unicode character, exactly four hex digits. `str` only. |
| `\Uxxxxxxxx` | Unicode character, exactly eight hex digits. `str` only. |

```pycon
>>> '\x41\101', '\u00e9', '\N{BULLET}'
('AA', 'é', '•')
>>> len('\r\n'), len(r'\r\n')
(2, 4)
>>> '\U0001F600' == '😀'
True
```

**Watch out:** An unknown escape such as `'\d'` gives a `SyntaxWarning`. Use `r'\d'` or `'\\d'`. In bytes, `\N`, `\u`, and `\U` are unknown escapes.

<DocLink href="https://docs.python.org/3.15/reference/lexical_analysis.html#escape-sequences" />

## Bytes literals (`b'...'`) {#bytes}

Writes an immutable sequence of integers from 0 to 255 with a `b` prefix.

| Form | Meaning |
|---|---|
| `b'abc'` or `B"abc"` | ASCII characters only |
| `b'\x00\xff'` | Any byte value with a hexadecimal escape |
| `b'\101'` | Octal escape |
| `b'''...'''` | Triple-quoted bytes |
| `rb'\d'` or `br'\d'` | Raw bytes |

```pycon
>>> b'AB', b'\x41\x42'
(b'AB', b'AB')
>>> b'A'[0], list(b'AB')
(65, [65, 66])
>>> 'é'.encode()
b'\xc3\xa9'
```

**Watch out:** A non-ASCII character in a bytes literal is a `SyntaxError`. Indexing bytes gives an `int`, not a one-byte `bytes`.

<DocLink href="https://docs.python.org/3.15/reference/lexical_analysis.html#bytes-literal" />

## String literal concatenation (adjacent literals) {#concatenation}

Adjacent string literals join into one literal when Python compiles the code.

| Form | Meaning |
|---|---|
| `'a' 'b'` | `'ab'` |
| `('long text, '⏎ 'next line')` | Joins over lines inside brackets |
| `'a' f'{x}' 'c'` | Plain strings and f-strings can be mixed |
| `b'a' b'b'` | Bytes join with bytes only |
| `t'a' t'{x}'` | Template strings join with template strings only |

```pycon
>>> 'py' 'thon'
'python'
>>> msg = ('first part, '
...        'second part')
>>> msg
'first part, second part'
```

**Watch out:** A missing comma in a list joins two items: `['a' 'b']` is `['ab']`. Mixing `str` with bytes is a `SyntaxError`.

<DocLink href="https://docs.python.org/3.15/reference/expressions.html#string-concatenation" />

## `None` {#none}

The one value of type `NoneType`. It means "no value".

| Form | Meaning |
|---|---|
| `None` | The singleton object |
| `x is None` | The correct test for `None` |
| `x is not None` | The correct negative test |

```pycon
>>> def f():
...     pass
>>> print(f())
None
>>> type(None), bool(None)
(<class 'NoneType'>, False)
```

**Watch out:** Test with `is None`, not `== None`. A class can change how `==` works.

<DocLink href="https://docs.python.org/3.15/builtins/constants.html#None" />

## `True` and `False` {#booleans}

The two values of type `bool`. `bool` is a subclass of `int`.

| Form | Meaning |
|---|---|
| `True` | Boolean true. Equal to `1`. |
| `False` | Boolean false. Equal to `0`. |

```pycon
>>> True + True, True == 1, isinstance(True, int)
(2, True, True)
>>> type(False)
<class 'bool'>
```

**Watch out:** `True` and `False` are keywords. You cannot assign to them.

<DocLink href="https://docs.python.org/3.15/builtins/constants.html#True" />

## Ellipsis (`...`) {#ellipsis}

The one value of type `ellipsis`. It often marks code that is not written yet.

| Form | Meaning |
|---|---|
| `...` | The `Ellipsis` object |
| `Ellipsis` | A built-in name for the same object |
| `def f(): ...` | A placeholder body |
| `a[..., 0]` | "All other dimensions" in some libraries, for example NumPy |
| `tuple[int, ...]` | Type hint: a tuple of any length |

```pycon
>>> ... is Ellipsis
True
>>> ..., type(...)
(Ellipsis, <class 'ellipsis'>)
```

<DocLink href="https://docs.python.org/3.15/builtins/constants.html#Ellipsis" />
