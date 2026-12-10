---
title: Format specification mini-language
---

# Format specification mini-language

The format specification is the text after `:` in an f-string field, in `str.format()`, and in `format()`.

## Format spec overview (`[[fill]align][sign]["z"]["#"]["0"][width][grouping]["." precision][type]`) {#overview}

Describes the order of the parts of a standard format specification. Every part is optional.

| Form | Meaning |
|---|---|
| `fill` | Any one character, only before `align` |
| `align` | `<`, `>`, `^`, `=` |
| `sign` | `+`, `-`, space |
| `z` | Turn negative zero into zero (3.11) |
| `#` | Alternate form |
| `0` | Zero padding |
| `width` | Minimum field width, a decimal number |
| `grouping` | `,` or `_` |
| `.precision` | A dot and a decimal number |
| `type` | One letter: `d`, `f`, `s`, `x`, and so on |
| `""` | Empty spec: same as `str(x)` for most types |

```pycon
>>> format(1234.5, "*>+12,.2f")
'***+1,234.50'
>>> format(255, "#010x")
'0x000000ff'
>>> f"{'ab':-^8}"
'---ab---'
```

**Watch out:** The order is fixed. Other types define their own spec: `datetime` uses `strftime()` codes. Third-party classes can define any spec.

<DocLink href="https://docs.python.org/3.15/library/string.html#formatspec" />

## Fill and align (`<`, `>`, `^`, `=`) {#fill-align}

Pads the value to the width. Align picks the side. Fill picks the padding character.

| Form | Meaning |
|---|---|
| `<` | Left-align. This is the default for strings. |
| `>` | Right-align. This is the default for numbers. |
| `^` | Center. With an odd gap, the extra space goes right. |
| `=` | Numbers only: put padding after the sign |
| `*<8` | Fill `*`, left-align, width 8 |
| `0>8` | Fill `0`, right-align, width 8 |

```pycon
>>> format("ab", "<5") + "|", format("ab", ">5"), format("ab", "^5") + "|"
('ab   |', '   ab', ' ab  |')
>>> format(-42, "*=7"), format(-42, "*>7")
('-****42', '****-42')
>>> format("ab", ".^6")
'..ab..'
```

**Watch out:** Fill and align have no effect without a width. `=` on a string is a `ValueError`. A fill of `{` or `}` is not allowed in `str.format()`.

<DocLink href="https://docs.python.org/3.15/library/string.html#formatspec" />

## Sign (`+`, `-`, space) {#sign}

Controls the sign character for numbers.

| Form | Meaning |
|---|---|
| `+` | Always show a sign |
| `-` | Sign for negative numbers only. This is the default. |
| ` ` (space) | Space for positive numbers, `-` for negative |

```pycon
>>> format(5, "+"), format(-5, "+")
('+5', '-5')
>>> format(5, " "), format(-5, " ")
(' 5', '-5')
>>> format(5, "-"), format(0.5, "+.1f")
('5', '+0.5')
```

**Watch out:** A sign on a string is a `ValueError`. It is also an error for type `c`.

<DocLink href="https://docs.python.org/3.15/library/string.html#formatspec" />

## Negative zero option (`z`) {#z-option}

Changes a negative zero, after rounding, to positive zero. Works on float and decimal types only.

| Form | Meaning |
|---|---|
| `z.1f` | Round first, then drop the minus sign if the result is zero |
| `+z.1f` | After `sign` and before `#` |
| `z` with `int` | `ValueError` |

```pycon
>>> format(-0.0001, ".1f"), format(-0.0001, "z.1f")
('-0.0', '0.0')
>>> format(-0.0, "z"), format(-1.26, "z.1f")
('0.0', '-1.3')
```

**Watch out:** Python shows `-0.0` for `-0.0001` at one decimal place. Use `z` when you do not want that.

<SinceBadge v="3.11" />

<DocLink href="https://docs.python.org/3.15/library/string.html#formatspec" />

## Alternate form (`#`, prefix, decimal point) {#alternate-form}

Selects an alternate presentation. The effect depends on the type.

| Form | Meaning |
|---|---|
| `#x`, `#X` | Add prefix `0x` or `0X` |
| `#o` | Add prefix `0o` |
| `#b` | Add prefix `0b` |
| `#.0f`, `#g` | Floats always keep the decimal point |
| `#g` | Floats keep trailing zeros |

```pycon
>>> format(255, "#x"), format(255, "#b"), format(8, "#o")
('0xff', '0b11111111', '0o10')
>>> format(1.0, ".0f"), format(1.0, "#.0f")
('1', '1.')
>>> format(100, "#.3g"), format(100, ".3g")
('100.', '100')
```

**Watch out:** `#` has no effect on `d` and on strings. The prefix counts toward the width.

<DocLink href="https://docs.python.org/3.15/library/string.html#formatspec" />

## Zero padding (`0` before width) {#zero-padding}

Pads numbers with zeros after the sign. It acts like fill `0` with align `=`.

| Form | Meaning |
|---|---|
| `05` | Width 5, zero padding |
| `+08.2f` | Sign, zero padding, width, precision |
| `#010x` | The prefix stays in front of the zeros |
| `010,.1f` | Grouping commas also appear in the zero padding |
| `*>05` | An explicit fill wins: `'****5'` |

```pycon
>>> format(42, "05"), format(-42, "05")
('00042', '-0042')
>>> format(3.14159, "08.2f")
'00003.14'
>>> format(1234.5, "010,.1f")
'0,001,234.5'
```

**Watch out:** On strings, `0` pads on the right (the string default align). Write an explicit align for clear code.

<DocLink href="https://docs.python.org/3.15/library/string.html#formatspec" />

## Width (minimum field width) {#width}

Sets the minimum number of characters. The output is never cut: a longer value stays whole.

| Form | Meaning |
|---|---|
| `10` | Width 10 |
| `{w}` | Width from a nested field, in f-strings and `str.format()` |
| `<10` | Width 10, left-aligned |
| `10.3` | Width 10, precision 3 |

```pycon
>>> format("abc", "6") + "|", format(42, "6")
('abc   |', '    42')
>>> format("abcdefgh", "3")
'abcdefgh'
>>> w = 7
>>> f"{'x':>{w}}"
'      x'
```

**Watch out:** The width counts code points, not display columns. Wide characters can break table alignment.

<DocLink href="https://docs.python.org/3.15/library/string.html#formatspec" />

## Grouping (`,` and `_` separators) {#grouping}

Inserts a separator between groups of digits. Python 3.14 added grouping in the fractional part.

| Form | Meaning |
|---|---|
| `,` | Comma every three digits. Not allowed with `b`, `o`, `x`, `X`, `c`. |
| `_` | Underscore every three digits. For `b`, `o`, `x`, `X` every four digits. |
| `,d`, `,.2f` | Integer and float with commas |
| `.7_f` | Underscores in the fractional part (3.14) |
| `,.7_f` | Different separators: `,` for the integer part, `_` for the fraction (3.14) |
| `n` | Separators from the current locale |

```pycon
>>> format(1234567, ","), format(1234567, "_d")
('1,234,567', '1_234_567')
>>> format(255, "#_b"), format(0xDEADBEEF, "_x")
('0b1111_1111', 'dead_beef')
>>> format(1234.56789123, ",.7_f")
'1,234.567_891_2'
```

**Watch out:** A fraction grouping needs 3.14 or later. A second separator is allowed only after the precision dot.

<SinceBadge v="3.14" />

<DocLink href="https://docs.python.org/3.15/library/string.html#formatspec" />

## Precision (`.N`) {#precision}

Sets decimals for floats, significant digits for `g`, or a maximum length for strings.

| Form | Meaning |
|---|---|
| `.2f` | Two digits after the decimal point |
| `.3g` | Three significant digits |
| `.3e` | Three digits after the point, in exponent form |
| `.1%` | One digit after the point, as a percent |
| `.3s` or `.3` | String cut to three characters |
| `.{p}f` | Precision from a nested field |

```pycon
>>> format(3.14159, ".2f"), format(1234.5678, ".3g")
('3.14', '1.23e+03')
>>> format("abcdef", ".3")
'abc'
>>> format(0.256, ".1%"), format(3.14159, ".3")
('25.6%', '3.14')
```

**Watch out:** Precision on an `int` is a `ValueError`. Without a type, a float uses the shortest round-trip form.

<DocLink href="https://docs.python.org/3.15/library/string.html#formatspec" />

## Integer presentation types (`d`, `b`, `o`, `x`, `X`, `c`, `n`) {#type-int}

Chooses how an `int` appears. The default type is `d`.

| Form | Meaning |
|---|---|
| `d` | Decimal. This is the default. |
| `b` | Binary |
| `o` | Octal |
| `x` | Hexadecimal, lowercase digits |
| `X` | Hexadecimal, uppercase digits (and `0X` with `#`) |
| `c` | The character with that code point |
| `n` | Like `d`, with locale separators |
| `e`, `E`, `f`, `F`, `g`, `G`, `%` | Convert the `int` to a float first |

```pycon
>>> n = 255
>>> format(n, "d"), format(n, "b"), format(n, "o")
('255', '11111111', '377')
>>> format(n, "x"), format(n, "X"), format(65, "c")
('ff', 'FF', 'A')
>>> format(5, "f"), format(-12, "x")
('5.000000', '-c')
```

**Watch out:** A `float` with type `d` is a `ValueError`. Use `.0f` or convert with `int()` first.

<DocLink href="https://docs.python.org/3.15/library/string.html#formatspec" />

## Float presentation types (`e`, `E`, `f`, `F`, `g`, `G`, `n`, `%`) {#type-float}

Chooses how a `float` appears. Without a type, the output is like `g` but never drops the decimal point.

| Form | Meaning |
|---|---|
| `f`, `F` | Fixed point. Default precision is 6. `F` shows `INF` and `NAN` in capitals. |
| `e`, `E` | Exponent form, like `1.5e+03` |
| `g`, `G` | General: fixed or exponent form by size. Default precision is 6. |
| `n` | Like `g`, with locale separators |
| `%` | Multiply by 100, use `f`, add `%` |
| no type | Like `g`, but at least one digit after the point, and shortest round-trip digits |

```pycon
>>> x = 12345.678
>>> format(x, "f"), format(x, "e"), format(x, "g")
('12345.678000', '1.234568e+04', '12345.7')
>>> format(1e20, "G"), format(0.25, "%")
('1E+20', '25.000000%')
>>> format(3.0, ""), format(3.0, "g")
('3.0', '3')
```

**Watch out:** Float values are binary approximations. `format(2.675, ".2f")` gives `'2.67'`, not `'2.68'`.

<DocLink href="https://docs.python.org/3.15/library/string.html#formatspec" />

## String presentation type (`s`) {#type-str}

Formats a `str`. The only type is `s`, and it is the default.

| Form | Meaning |
|---|---|
| `s` | String. Can be left out. |
| `<10`, `>10`, `^10` | Align in a width. Default is left. |
| `.5` | Cut to five characters |
| `*^10.5` | Fill, align, width, precision together |
| `10s` | Same as `10` |

```pycon
>>> format("python", "s"), format("python", ".3")
('python', 'pyt')
>>> format("hi", "*^8")
'***hi***'
>>> format("python", ">10.4")
'      pyth'
```

**Watch out:** No sign, `#`, or grouping on strings. Use `!r` or `!s` in an f-string to convert another object to a string first.

<DocLink href="https://docs.python.org/3.15/library/string.html#formatspec" />
