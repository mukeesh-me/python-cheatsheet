---
title: str
---

# str

A `str` is an immutable sequence of Unicode code points. Every `str` method returns a new string and leaves the original unchanged.

## Case methods (`str.lower()`, `str.upper()`, `str.casefold()`, `str.title()`) {#case}

Changes the case of the characters in a string and returns a new string.

| Form | Meaning |
|---|---|
| `str.lower()` | Copy with all cased characters in lower case |
| `str.upper()` | Copy with all cased characters in upper case |
| `str.casefold()` | Aggressive lower case, for caseless comparison |
| `str.capitalize()` | First character in upper case, the rest in lower case |
| `str.title()` | First letter of each word in upper case, the rest in lower case |
| `str.swapcase()` | Upper case becomes lower case, and the reverse |

```pycon
>>> 'Straße'.upper(), 'Straße'.casefold()
('STRASSE', 'strasse')
>>> 'hello WORLD'.capitalize(), 'hello world'.title()
('Hello world', 'Hello World')
>>> 'ß'.casefold() == 'SS'.casefold()
True
```

**Watch out:** `title()` treats an apostrophe as a word break: `"they're".title()` gives `"They'Re"`. Use `casefold()`, not `lower()`, to compare text without case.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#str.casefold" />

## Search methods (`str.find()`, `str.index()`, `str.count()`, `str.startswith()`) {#search}

Looks for a substring. The optional `start` and `end` arguments work like a slice.

| Form | Meaning |
|---|---|
| `str.find(sub[, start[, end]])` | Lowest index of `sub`, or `-1` if absent |
| `str.rfind(sub[, start[, end]])` | Highest index of `sub`, or `-1` if absent |
| `str.index(sub[, start[, end]])` | Like `find()`, but raises `ValueError` if absent |
| `str.rindex(sub[, start[, end]])` | Like `rfind()`, but raises `ValueError` if absent |
| `str.count(sub[, start[, end]])` | Number of non-overlapping matches of `sub` |
| `str.startswith(prefix[, start[, end]])` | `True` if the string starts with `prefix`, or with any item of a tuple |
| `str.endswith(suffix[, start[, end]])` | `True` if the string ends with `suffix`, or with any item of a tuple |

```pycon
>>> s = 'a-b-c'
>>> s.find('-'), s.rfind('-'), s.find('x'), s.count('-')
(1, 3, -1, 2)
>>> s.index('x')
Traceback (most recent call last):
  ...
ValueError: substring not found
>>> 'photo.png'.endswith(('.png', '.jpg'))
True
```

**Watch out:** `find()` returns `-1` when it finds nothing, and `-1` is a valid index. Do not use the result as a truth value. Use `in` to test for presence. `'abc'.count('')` is 4: one match at each gap.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#str.find" />

## Test methods (`str.isalpha()`, `str.isdigit()`, `str.isspace()`, `str.isidentifier()`) {#test}

Tests which characters a string holds. Each method returns a `bool`, and returns `False` for an empty string (except two).

| Form | Meaning |
|---|---|
| `str.isalpha()` | All characters are letters, and the string is not empty |
| `str.isalnum()` | All characters are letters or digits |
| `str.isdecimal()` | All characters are decimal digits, such as `'٣'` |
| `str.isdigit()` | All characters are digits, including `'²'` |
| `str.isnumeric()` | All characters are numeric, including `'½'` |
| `str.isspace()` | All characters are white space |
| `str.isupper()` | At least one cased character, and all cased characters are upper case |
| `str.islower()` | At least one cased character, and all cased characters are lower case |
| `str.istitle()` | Title case: each word starts with an upper case letter |
| `str.isidentifier()` | The string is a valid Python name (keywords also pass) |
| `str.isprintable()` | No control or separator characters (`''` returns `True`) |
| `str.isascii()` | All code points are below 128 (`''` returns `True`) |

```pycon
>>> '²'.isdecimal(), '²'.isdigit(), '½'.isdigit(), '½'.isnumeric()
(False, True, False, True)
>>> ''.isalpha(), ''.isascii(), ''.isprintable()
(False, True, True)
>>> 'class'.isidentifier(), '1a'.isidentifier()
(True, False)
```

**Watch out:** `'-5'.isdecimal()` and `'1.5'.isdecimal()` are `False`. To check a number, call `int()` or `float()` and catch `ValueError`.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#str.isalpha" />

## Split and join (`str.split()`, `str.join()`, `str.splitlines()`, `str.partition()`) {#split-join}

Cuts a string into a list of parts, or joins an iterable of strings into one string.

| Form | Meaning |
|---|---|
| `str.split(sep=None, maxsplit=-1)` | List of parts, cut at `sep`. Without `sep`, cut at runs of white space. |
| `str.rsplit(sep=None, maxsplit=-1)` | Like `split()`, but the `maxsplit` cuts start from the right |
| `str.splitlines(keepends=False)` | List of lines. Cuts at all line boundaries. |
| `str.join(iterable)` | One string: the items of `iterable`, with the string between them |
| `str.partition(sep)` | Tuple `(before, sep, after)`, cut at the first `sep` |
| `str.rpartition(sep)` | Tuple `(before, sep, after)`, cut at the last `sep` |

```pycon
>>> ' a  b '.split(), 'a,b,,c'.split(','), 'a,b,c'.split(',', 1)
(['a', 'b'], ['a', 'b', '', 'c'], ['a', 'b,c'])
>>> 'a\nb\r\nc\n'.splitlines(), 'a\nb\n'.splitlines(True)
(['a', 'b', 'c'], ['a\n', 'b\n'])
>>> ', '.join(['x', 'y']), 'k=v=w'.partition('='), 'abc'.rpartition('=')
('x, y', ('k', '=', 'v=w'), ('', '', 'abc'))
```

**Watch out:** `''.split()` gives `[]`, but `''.split(',')` gives `['']`. `join()` accepts only strings: `','.join([1, 2])` raises `TypeError`. Call `map(str, items)` first.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#str.split" />

## Trim methods (`str.strip()`, `str.lstrip()`, `str.rstrip()`, `str.removeprefix()`) {#trim}

Removes characters from the ends of a string. The middle of the string stays the same.

| Form | Meaning |
|---|---|
| `str.strip(chars=None)` | Remove leading and trailing characters. Default: white space. |
| `str.lstrip(chars=None)` | Remove leading characters only |
| `str.rstrip(chars=None)` | Remove trailing characters only |
| `str.removeprefix(prefix)` <SinceBadge v="3.9" /> | Remove `prefix` once, if the string starts with it |
| `str.removesuffix(suffix)` <SinceBadge v="3.9" /> | Remove `suffix` once, if the string ends with it |

```pycon
>>> '  hi \n'.strip(), '  hi '.lstrip(), '  hi '.rstrip()
('hi', 'hi ', '  hi')
>>> 'abcba'.strip('ab'), 'xxhixx'.strip('x')
('c', 'hi')
>>> 'www.example.com'.removeprefix('www.'), 'a.py'.removesuffix('.py')
('example.com', 'a')
```

**Watch out:** The `chars` argument is a set of characters, not a prefix. `'abcba'.strip('ab')` removes every `'a'` and `'b'` at the ends. Use `removeprefix()` to remove a whole prefix.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#str.strip" />

## Pad and align (`str.center()`, `str.ljust()`, `str.rjust()`, `str.zfill()`) {#pad}

Makes a string at least `width` characters long. A string that is already long enough stays the same.

| Form | Meaning |
|---|---|
| `str.center(width, fillchar=' ')` | Centre the string, with `fillchar` on both sides |
| `str.ljust(width, fillchar=' ')` | Left-align: pad on the right |
| `str.rjust(width, fillchar=' ')` | Right-align: pad on the left |
| `str.zfill(width)` | Pad on the left with `'0'`. A sign stays at the start. |
| `str.expandtabs(tabsize=8)` | Replace each tab with spaces up to the next tab stop |

```pycon
>>> 'ab'.center(6, '*'), 'ab'.ljust(5, '.'), 'ab'.rjust(5)
('**ab**', 'ab...', '   ab')
>>> '42'.zfill(5), '-42'.zfill(5), 'abc'.zfill(2)
('00042', '-0042', 'abc')
>>> 'a\tb'.expandtabs(4)
'a   b'
```

**Watch out:** `fillchar` must be exactly one character. With odd padding, the side of the extra character depends on the width: do not rely on it. For tables, an f-string such as `f'{s:>8}'` is often shorter.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#str.center" />

## Replace and translate (`str.replace()`, `str.translate()`, `str.maketrans()`) {#replace}

Swaps substrings, or maps single characters through a table. Both return a new string.

| Form | Meaning |
|---|---|
| `str.replace(old, new, /, count=-1)` | Replace each `old` with `new`. Stop after `count` replacements. `count` can be a keyword argument. <SinceBadge v="3.13" /> |
| `str.translate(table)` | Map each character through `table`: a mapping from code point to string, code point, or `None` |
| `str.maketrans(x)` | Static method. Build a table from a dict of characters or code points. |
| `str.maketrans(x, y, z=None)` | Static method. Map each character of `x` to the one in `y`. Characters in `z` map to `None`. |

```pycon
>>> 'aaa'.replace('a', 'b', 2), 'abc'.replace('', '-')
('bba', '-a-b-c-')
>>> table = str.maketrans('ab', 'xy', 'c')
>>> table
{97: 120, 98: 121, 99: None}
>>> 'abcabc'.translate(table)
'xyxy'
>>> 'abc'.translate(str.maketrans({'a': 'AA', 'b': None}))
'AAc'
```

**Watch out:** `translate()` works on single characters only. For longer patterns, use `replace()` or `re.sub()`. In `maketrans(x, y)`, `x` and `y` must have the same length.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#str.translate" />

## Encode (`str.encode()`) {#encode}

Turns a string into `bytes`. The `errors` argument chooses what happens for a character that the codec cannot encode.

| Form | Meaning |
|---|---|
| `str.encode(encoding='utf-8', errors='strict')` | The string as `bytes`. By default, `UnicodeEncodeError` for a bad character. |
| `str.encode(errors='replace')` | Write `?` for each bad character |
| `str.encode(errors='ignore')` | Drop each bad character |
| `str.encode(errors='backslashreplace')` | Write each bad character as an escape such as `\xe9` |

```pycon
>>> 'é'.encode(), 'é'.encode('latin-1')
(b'\xc3\xa9', b'\xe9')
>>> 'é'.encode('ascii', 'replace'), 'é'.encode('ascii', 'backslashreplace')
(b'?', b'\\xe9')
>>> 'é'.encode('ascii')
Traceback (most recent call last):
  ...
UnicodeEncodeError: 'ascii' codec can't encode character '\xe9' in position 0: ordinal not in range(128)
```

**Watch out:** `bytes.decode()` is the reverse operation. See [bytes](/types/bytes).

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#str.encode" />

## Format methods (`str.format()`, `str.format_map()`) {#format}

Fills replacement fields in a template string. For the field syntax, see [format spec](/syntax/format-spec).

| Form | Meaning |
|---|---|
| `str.format(*args, **kwargs)` | Fill fields from positional and keyword arguments |
| `str.format_map(mapping)` | Fill fields from `mapping`. The mapping is not copied. |

```pycon
>>> '{} {}'.format(1, 2), '{0}{0}'.format('a'), '{x:>4}'.format(x=1)
('1 2', 'aa', '   1')
>>> '{name}'.format_map({'name': 'z'})
'z'
>>> '{a}'.format_map({})
Traceback (most recent call last):
  ...
KeyError: 'a'
```

**Watch out:** `format_map()` calls `__missing__()` on a `dict` subclass. This lets you give a default for a missing key. `format()` copies the keywords into a new `dict`, so it does not.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#str.format_map" />

## Concatenation and repetition (`s + t`, `s * n`) {#concat}

Joins strings or repeats a string. Each operation makes a new string.

| Form | Meaning |
|---|---|
| `s + t` | New string: `s` followed by `t` |
| `s * n` | `n` copies of `s` joined. `n` may be on the left. |
| `s += t` | Same as `s = s + t`. Makes a new string. |

```pycon
>>> 'ab' + 'cd', 'ab' * 3, 3 * 'ab', 'ab' * 0, 'ab' * -1
('abcd', 'ababab', 'ababab', '', '')
>>> 'a' + 1
Traceback (most recent call last):
  ...
TypeError: can only concatenate str (not "int") to str
```

**Watch out:** To build a string from many parts, put the parts in a list and call `''.join(parts)`. A loop with `+=` can copy the string at each step.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#typesseq-common" />

## Membership and length (`sub in s`, `len(s)`) {#in-len}

Tests for a substring, and counts the code points in a string.

| Form | Meaning |
|---|---|
| `sub in s` | `True` if `sub` is a substring of `s`. Any string contains `''`. |
| `sub not in s` | `True` if `sub` is not a substring of `s` |
| `len(s)` | Number of code points in `s` |

```pycon
>>> 'bc' in 'abcd', 'ac' in 'abcd', '' in 'abcd'
(True, False, True)
>>> len('é'), len('é'), len('👍')
(1, 2, 1)
```

**Watch out:** `in` on a string matches a substring, not one item. `len()` counts code points, not the characters that a reader sees.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#typesseq-common" />

## Indexing and slicing (`s[i]`, `s[i:j]`) {#index-slice}

Gets one character, or a part of the string, by position. Each result is a `str`.

| Form | Meaning |
|---|---|
| `s[i]` | String of one character at index `i` |
| `s[i:j]` | Substring from `i` to `j - 1` |
| `s[::-1]` | The string in reverse order |

```pycon
>>> s = 'python'
>>> s[0], s[-1], s[1:4], s[::-1]
('p', 'n', 'yth', 'nohtyp')
```

**Watch out:** Slices follow the rules of all sequences. See [slicing](/syntax/indexing-and-slicing#slicing).

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#typesseq-common" />

## Immutability (`s[i] = x`) {#immutable}

A string cannot change after it is made. To change a string, make a new one.

| Form | Meaning |
|---|---|
| `s[i] = x` | Raises `TypeError` |
| `s[:i] + x + s[i + 1:]` | New string with the character at `i` replaced |
| `list(s)` | Mutable list of characters. Change it, then call `''.join()`. |

```pycon
>>> s = 'abc'
>>> s[0] = 'x'
Traceback (most recent call last):
  ...
TypeError: 'str' object does not support item assignment
>>> s[:1] + 'x' + s[2:]
'axc'
```

**Watch out:** Strings are hashable, so a `str` can be a `dict` key or a `set` item.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#textseq" />

## Comparison (`==`, `<`, `sorted()`) {#comparison}

Compares strings by code point, one position at a time. It does not use a dictionary order.

| Form | Meaning |
|---|---|
| `s == t` | `True` if both strings have the same code points |
| `s < t` | Lexicographic order by code point. A prefix is smaller. |
| `s == 1` | `False`: a `str` never equals a number |
| `s < 1` | Raises `TypeError` |

```pycon
>>> 'abc' < 'abd', 'ab' < 'abc', 'Z' < 'a', 'B' < 'a'
(True, True, True, True)
>>> 'é' == 'é'
False
>>> sorted(['b', 'A', 'a', 'B']), sorted(['b', 'A', 'a', 'B'], key=str.casefold)
(['A', 'B', 'a', 'b'], ['A', 'a', 'b', 'B'])
```

**Watch out:** Upper case letters sort before lower case letters. Two strings that look the same can differ in code points. Use `unicodedata.normalize()` to compare them.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#textseq" />
