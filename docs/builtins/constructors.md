---
title: 'Type constructors and conversion'
---

# Type constructors and conversion

Built-in types that you call to create or convert values, plus the functions that turn values into text. The order has five groups. First numbers: `bool`, `int`, `float`, `complex`. Then text and bytes: `str`, `bytes`, `bytearray`, `memoryview`. Then containers: `list`, `tuple`, `dict`, `frozendict`, `set`, `frozenset`. Then other types: `range`, `slice`, `object`. Last, conversion functions: `bin`, `oct`, `hex`, `chr`, `ord`, `ascii`, `repr`, `format`. Methods of each type are on the pages under `/types`.

## `bool()` {#bool}

Converts a value to `True` or `False` (truth value). Methods: [numbers](/types/numbers).

| Form | Meaning |
|---|---|
| `bool()` | `False` |
| `bool(x)` | `False` for zero, `None`, and empty values; `True` for all other values |

```pycon
>>> bool(), bool(0), bool(''), bool([]), bool(None)
(False, False, False, False, False)
>>> bool('False'), bool([0]), bool(0.1)
(True, True, True)
```

**Watch out:** `bool` is a subclass of `int`, and you cannot subclass `bool`. A class can define `__bool__()` or `__len__()` to control the result.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#bool" />

## `int()` {#int}

Converts a number or a string to an integer, rounding a float toward zero. Methods: [numbers](/types/numbers).

| Form | Meaning |
|---|---|
| `int()` | `0` |
| `int(x)` | Integer from a number; calls `__int__()`, then `__index__()` |
| `int(s)` | Integer from a `str`, `bytes`, or `bytearray` in base 10; spaces and `_` between digits are allowed |
| `int(s, base)` | Parse `s` in a base from 2 to 36 |
| `int(s, base=0)` | Read the base from the prefix `0b`, `0o`, or `0x`; no prefix means base 10 |

```pycon
>>> int(3.9), int(-3.9), int(' 12 '), int('1_000')
(3, -3, 12, 1000)
>>> int('ff', 16), int('0xff', 16), int('0xff', 0), int('101', base=2)
(255, 255, 255, 5)
>>> int('3.5')
Traceback (most recent call last):
  ...
ValueError: invalid literal for int() with base 10: '3.5'
```

**Watch out:** A base with a non-string `x` raises `TypeError`. With base 0, `int('010', 0)` raises `ValueError`. Since 3.14, `int()` does not call `__trunc__()`.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#int" />

## `float()` {#float}

Converts a number or a string to a floating-point number. Methods: [numbers](/types/numbers).

| Form | Meaning |
|---|---|
| `float()` | `0.0` |
| `float(x)` | Float from a number; calls `__float__()`, then `__index__()` |
| `float(s)` | Float from a string; accepts `'1e3'`, `'1_0.5'`, `'inf'`, `'-inf'`, `'nan'`, and outer spaces |

```pycon
>>> float(3), float('1e3'), float(' 2.5 '), float('1_0.5')
(3.0, 1000.0, 2.5, 10.5)
>>> float('-inf'), float('nan')
(-inf, nan)
>>> float('abc')
Traceback (most recent call last):
  ...
ValueError: could not convert string to float: 'abc'
```

**Watch out:** `float(x)` takes no keyword arguments. `float(10**400)` raises `OverflowError`. Use `float.from_number(x)` to accept numbers only, not strings.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#float" />

## `complex()` {#complex}

Creates a complex number from one number, a string, or real and imaginary parts. Methods: [numbers](/types/numbers).

| Form | Meaning |
|---|---|
| `complex()` | `0j` |
| `complex(number)` | Complex from a number; calls `__complex__()`, `__float__()`, or `__index__()` |
| `complex(string)` | Parse a string such as `'1+2j'` |
| `complex(real=0, imag=0)` | Real part plus imaginary part times `1j`; both can be keyword arguments |

```pycon
>>> complex(), complex(3), complex(1, 2), complex(imag=-4.5)
(0j, (3+0j), (1+2j), -4.5j)
>>> complex('1+2j'), complex('-1.23+4.5j')
((1+2j), (-1.23+4.5j))
>>> complex('1 + 2j')
Traceback (most recent call last):
  ...
ValueError: complex() arg is a malformed string
```

**Watch out:** A string cannot have spaces around `+` or `-`. Deprecated in 3.14: a complex number as `real` or `imag`; pass it as the only argument.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#complex" />

## `str()` {#str}

Creates a string from any object, or decodes bytes to text. Methods: [str](/types/str).

| Form | Meaning |
|---|---|
| `str()` | `''` |
| `str(obj)` | Readable text; calls `obj.__str__()`, or `__repr__()` when `__str__()` is missing |
| `str(b, encoding, errors='strict')` | Decode a bytes-like object `b` with a codec |
| `str(b, encoding='utf-8', errors='strict')` | The same, with keyword arguments |
| `str(b, errors=...)` | Decode with UTF-8 and the given error handler |

```pycon
>>> str(42), str(None), str([1, 'a'])
('42', 'None', "[1, 'a']")
>>> str(b'caf\xc3\xa9', 'utf-8')
'café'
>>> str(b'a\xffb', 'utf-8', 'replace')
'a�b'
>>> str(b'abc')
"b'abc'"
```

**Watch out:** `str(b'abc')` without an encoding gives the repr text `"b'abc'"`, not `'abc'`. The `-b` option makes it a warning, and `-bb` makes it an error.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#str" />

## `bytes()` {#bytes}

Creates an immutable bytes object from a size, integers, a buffer, or encoded text. Methods: [bytes](/types/bytes).

| Form | Meaning |
|---|---|
| `bytes()` | `b''` |
| `bytes(n)` | `n` zero bytes |
| `bytes(iterable)` | Bytes from an iterable of integers in `range(256)` |
| `bytes(b)` | Copy of a bytes-like object; calls `__bytes__()` or reads the buffer |
| `bytes(s, encoding, errors='strict')` | Encode a `str` with a codec |

```pycon
>>> bytes(3), bytes([72, 105]), bytes(range(3))
(b'\x00\x00\x00', b'Hi', b'\x00\x01\x02')
>>> bytes('é', 'utf-8'), bytes(memoryview(b'ab'))
(b'\xc3\xa9', b'ab')
>>> bytes('é')
Traceback (most recent call last):
  ...
TypeError: string argument without an encoding
```

**Watch out:** `bytes(5)` makes five zero bytes, not the text `'5'`. An integer outside `range(256)` raises `ValueError`.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#bytes" />

## `bytearray()` {#bytearray}

Creates a mutable byte sequence. It takes the same arguments as `bytes()`. Methods: [bytes](/types/bytes).

| Form | Meaning |
|---|---|
| `bytearray()` | Empty `bytearray` |
| `bytearray(n)` | `n` zero bytes |
| `bytearray(iterable)` | From an iterable of integers in `range(256)` |
| `bytearray(b)` | Copy of a bytes-like object |
| `bytearray(s, encoding, errors='strict')` | Encode a `str` with a codec |

```pycon
>>> ba = bytearray(b'abc')
>>> ba[0] = 65
>>> ba.append(100)
>>> ba, bytes(ba)
(bytearray(b'Abcd'), b'Abcd')
>>> bytearray(2), bytearray('é', 'utf-8')
(bytearray(b'\x00\x00'), bytearray(b'\xc3\xa9'))
```

**Watch out:** A `bytearray` is not hashable. Convert it with `bytes(ba)` to use it as a dict key.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#bytearray" />

## `memoryview()` {#memoryview}

Creates a view of the memory of a bytes-like object without a copy. Methods: [bytes](/types/bytes).

| Form | Meaning |
|---|---|
| `memoryview(obj)` | View of `obj`; `obj` must support the buffer protocol (`bytes`, `bytearray`, `array`) |

```pycon
>>> data = bytearray(b'abcdef')
>>> mv = memoryview(data)
>>> mv[1:3].tobytes()
b'bc'
>>> mv[0] = 90
>>> data
bytearray(b'Zbcdef')
>>> memoryview('abc')
Traceback (most recent call last):
  ...
TypeError: memoryview: a bytes-like object is required, not 'str'
```

**Watch out:** A slice of a view is another view, not a copy. A view blocks resizing of the source `bytearray` until you call `mv.release()`.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#memoryview" />

## `list()` {#list}

Creates a list, or copies an iterable into a new list. Methods: [list](/types/list).

| Form | Meaning |
|---|---|
| `list()` | Empty list |
| `list(iterable)` | New list with the items of `iterable`, in order (shallow copy) |

```pycon
>>> list(), list('abc'), list(range(3))
([], ['a', 'b', 'c'], [0, 1, 2])
>>> list({'a': 1, 'b': 2}), list((1, 2))
(['a', 'b'], [1, 2])
>>> a = [[1], [2]]
>>> b = list(a)
>>> b[0].append(9), a
(None, [[1, 9], [2]])
```

**Watch out:** `list(x)` makes a shallow copy: the inner objects stay shared. `list(d)` for a dict gives the keys.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#list" />

## `tuple()` {#tuple}

Creates a tuple from an iterable. Methods: [tuple](/types/tuple).

| Form | Meaning |
|---|---|
| `tuple()` | Empty tuple `()` |
| `tuple(iterable)` | Tuple with the items of `iterable`, in order |

```pycon
>>> tuple(), tuple('ab'), tuple([1, 2])
((), ('a', 'b'), (1, 2))
>>> t = (1, 2)
>>> tuple(t) is t
True
```

**Watch out:** `tuple(1)` raises `TypeError`, because `1` is not an iterable. For a one-item tuple, write `(1,)`.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#tuple" />

## `dict()` {#dict}

Creates a dictionary from a mapping, an iterable of key-value pairs, or keyword arguments. Methods: [dict](/types/dict).

| Form | Meaning |
|---|---|
| `dict()` | Empty dict |
| `dict(mapping)` | Copy of `mapping` (shallow copy) |
| `dict(iterable)` | Items from an iterable of two-item iterables `(key, value)` |
| `dict(mapping, **kw)` | Copy of `mapping`, then add the keyword arguments |
| `dict(iterable, **kw)` | Items from `iterable`, then add the keyword arguments |
| `dict(**kw)` | Keys are the argument names (strings) |

```pycon
>>> dict(a=1, b=2), dict([('a', 1), ('b', 2)])
({'a': 1, 'b': 2}, {'a': 1, 'b': 2})
>>> dict({'a': 1}, a=5, c=3)
{'a': 5, 'c': 3}
>>> dict(zip('ab', [1, 2]))
{'a': 1, 'b': 2}
>>> dict([(1, 2, 3)])
Traceback (most recent call last):
  ...
ValueError: dictionary update sequence element #0 has length 3; 2 is required
```

**Watch out:** Keyword arguments win over the first argument for equal keys. Keys from keyword arguments must be valid names.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#dict" />

## `frozendict()` {#frozendict}

Creates an immutable dictionary, which is hashable when all values are hashable. Methods: [dict](/types/dict).

| Form | Meaning |
|---|---|
| `frozendict()` | Empty frozen dict |
| `frozendict(mapping)` | Copy of `mapping` |
| `frozendict(iterable)` | Items from an iterable of key-value pairs |
| `frozendict(mapping, **kw)` | Copy of `mapping`, then add the keyword arguments |
| `frozendict(iterable, **kw)` | Items from `iterable`, then add the keyword arguments |
| `frozendict(**kw)` | Keys are the argument names |

```pycon
>>> fd = frozendict(a=1, b=2)
>>> fd
frozendict({'a': 1, 'b': 2})
>>> fd == {'a': 1, 'b': 2}, hash(fd) == hash(frozendict(b=2, a=1))
(True, True)
>>> fd | {'c': 3}
frozendict({'a': 1, 'b': 2, 'c': 3})
>>> fd['a'] = 5
Traceback (most recent call last):
  ...
TypeError: 'frozendict' object does not support item assignment
```

**Watch out:** `hash()` fails when a value is not hashable. A `frozendict` equals a `dict` with the same items, but it is not a `dict` subclass.

<SinceBadge v="3.15" />

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#frozendict" />

## `set()` {#set}

Creates a mutable set of unique hashable items. Methods: [set](/types/set).

| Form | Meaning |
|---|---|
| `set()` | Empty set; `{}` makes an empty dict |
| `set(iterable)` | Set of the distinct items of `iterable` |

```pycon
>>> set(), sorted(set('hello'))
(set(), ['e', 'h', 'l', 'o'])
>>> type({}), type(set())
(<class 'dict'>, <class 'set'>)
>>> set([[1]])
Traceback (most recent call last):
  ...
TypeError: cannot use 'list' as a set element (unhashable type: 'list')
```

**Watch out:** Items must be hashable. The order of items is not defined, so do not rely on it.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#set" />

## `frozenset()` {#frozenset}

Creates an immutable, hashable set. Methods: [set](/types/set).

| Form | Meaning |
|---|---|
| `frozenset()` | Empty frozen set |
| `frozenset(iterable)` | Frozen set of the distinct items of `iterable` |

```pycon
>>> fs = frozenset([3, 1, 3, 2])
>>> sorted(fs), 2 in fs
([1, 2, 3], True)
>>> {fs: 'key'}[frozenset([1, 2, 3])]
'key'
>>> set([1, 2]) == frozenset([1, 2])
True
```

**Watch out:** A `frozenset` can be an item of a set or a key of a dict. A plain `set` cannot.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#frozenset" />

## `range()` {#range}

Creates an immutable sequence of integers in an arithmetic progression. Methods: [range](/types/range).

| Form | Meaning |
|---|---|
| `range(stop)` | `0, 1, ..., stop - 1` |
| `range(start, stop)` | `start` up to, not including, `stop` |
| `range(start, stop, step)` | Every `step`-th integer; `step` can be negative but not zero |

```pycon
>>> list(range(4)), list(range(2, 5)), list(range(10, 0, -3))
([0, 1, 2, 3], [2, 3, 4], [10, 7, 4, 1])
>>> r = range(0, 1_000_000, 2)
>>> len(r), 500 in r, r[3]
(500000, True, 6)
>>> range(1, 5, 0)
Traceback (most recent call last):
  ...
ValueError: range() arg 3 must not be zero
```

**Watch out:** Arguments must be integers (or have `__index__()`), not floats. A `range` stores only start, stop, and step, so it uses little memory.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#range" />

## `slice()` {#slice}

Creates a slice object, the value behind `s[start:stop:step]`. For the syntax, see [slicing](/syntax/indexing-and-slicing#slicing).

| Form | Meaning |
|---|---|
| `slice(stop)` | Same as `s[:stop]` |
| `slice(start, stop)` | Same as `s[start:stop]` |
| `slice(start, stop, step)` | Same as `s[start:stop:step]` |
| `slice(None)` | Whole sequence, same as `s[:]` |

```pycon
>>> s = slice(1, 6, 2)
>>> 'abcdefg'[s], list(range(10))[s]
('bdf', [1, 3, 5])
>>> s.start, s.stop, s.step
(1, 6, 2)
>>> slice(3), s.indices(4)
(slice(None, 3, None), (1, 4, 2))
```

**Watch out:** `slice()` with no argument raises `TypeError`. Unused parts are `None`. Slice objects are hashable since 3.12 when all parts are hashable.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#slice" />

## `object()` {#object}

Creates a plain object with no data; it is the base class of all classes.

| Form | Meaning |
|---|---|
| `object()` | New featureless instance; good as a unique sentinel value |

```pycon
>>> MISSING = object()
>>> def get(d, k, default=MISSING):
...     return d.get(k, default)
>>> get({'a': 1}, 'a'), get({}, 'a') is MISSING
(1, True)
>>> object().x = 1
Traceback (most recent call last):
  ...
AttributeError: 'object' object has no attribute 'x' and no __dict__ for setting new attributes
```

**Watch out:** An `object()` instance has no `__dict__`, so you cannot add attributes. See also [special methods](/syntax/special-methods).

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#object" />

## `bin()` {#bin}

Converts an integer to a binary string with the prefix `0b`.

| Form | Meaning |
|---|---|
| `bin(x)` | `'0b...'`; a negative number gives `'-0b...'`; `x` must be an `int` or have `__index__()` |

```pycon
>>> bin(5), bin(-5), bin(0)
('0b101', '-0b101', '0b0')
>>> int(bin(5), 2), format(5, 'b'), format(5, '08b')
(5, '101', '00000101')
>>> bin(1.5)
Traceback (most recent call last):
  ...
TypeError: 'float' object cannot be interpreted as an integer
```

**Watch out:** The result has no fixed width. Use `format(x, '08b')` for padding and no prefix.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#bin" />

## `oct()` {#oct}

Converts an integer to an octal string with the prefix `0o`.

| Form | Meaning |
|---|---|
| `oct(x)` | `'0o...'`; a negative number gives `'-0o...'`; `x` must be an `int` or have `__index__()` |

```pycon
>>> oct(8), oct(-8), oct(0o755)
('0o10', '-0o10', '0o755')
>>> int('755', 8), format(493, 'o')
(493, '755')
```

**Watch out:** `oct()` shows the Python 3 prefix `0o`, not a leading zero.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#oct" />

## `hex()` {#hex}

Converts an integer to a lower-case hexadecimal string with the prefix `0x`.

| Form | Meaning |
|---|---|
| `hex(x)` | `'0x...'`; a negative number gives `'-0x...'`; `x` must be an `int` or have `__index__()` |

```pycon
>>> hex(255), hex(-255), hex(0)
('0xff', '-0xff', '0x0')
>>> int('ff', 16), format(255, 'X'), format(255, '#06x')
(255, 'FF', '0x00ff')
>>> (255).to_bytes(2, 'big').hex(), (3.5).hex()
('00ff', '0x1.c000000000000p+1')
```

**Watch out:** `hex()` takes an integer only. For a float use `float.hex()`; for bytes use `bytes.hex()`.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#hex" />

## `chr()` {#chr}

Converts a Unicode code point (integer) to a one-character string. It is the inverse of `ord()`.

| Form | Meaning |
|---|---|
| `chr(i)` | Character with code point `i`, from `0` to `0x10FFFF` |

```pycon
>>> chr(97), chr(0x20AC), chr(0x1F600)
('a', '€', '😀')
>>> chr(ord('z') - 1)
'y'
>>> chr(0x110000)
Traceback (most recent call last):
  ...
ValueError: chr() arg not in range(0x110000)
```

**Watch out:** `chr()` makes a `str`, not a byte. For one byte use `bytes([i])`.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#chr" />

## `ord()` {#ord}

Converts a one-character string to its Unicode code point (integer). It is the inverse of `chr()`.

| Form | Meaning |
|---|---|
| `ord(c)` | Code point of the one-character `str` `c` |
| `ord(b)` | Byte value of a `bytes` or `bytearray` of length 1 |

```pycon
>>> ord('a'), ord('€'), ord(b'a')
(97, 8364, 97)
>>> chr(ord('a') + 1)
'b'
>>> ord('ab')
Traceback (most recent call last):
  ...
TypeError: ord() expected a character, but string of length 2 found
```

**Watch out:** Input of any other length raises `TypeError`. A character outside the BMP is still one character.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#ord" />

## `ascii()` {#ascii}

Returns the repr of an object with all non-ASCII characters escaped.

| Form | Meaning |
|---|---|
| `ascii(obj)` | Like `repr(obj)`, with `\x`, `\u`, or `\U` escapes for non-ASCII characters |

```pycon
>>> ascii('café'), repr('café')
("'caf\\xe9'", "'café'")
>>> ascii('日本'), ascii([1, 'é'])
("'\\u65e5\\u672c'", "[1, '\\xe9']")
```

**Watch out:** The result is a `str` that you can pass to `eval()`. The f-string conversion `!a` does the same; see [conversion](/syntax/f-strings#conversion).

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#ascii" />

## `repr()` {#repr}

Returns the official string of an object, for developers. It often looks like valid Python code.

| Form | Meaning |
|---|---|
| `repr(obj)` | Calls `obj.__repr__()`; many types return text that `eval()` can read back |

```pycon
>>> repr('a\n'), repr(1.0), repr([1, 'a'])
("'a\\n'", '1.0', "[1, 'a']")
>>> from fractions import Fraction
>>> repr(Fraction(1, 3)), str(Fraction(1, 3))
('Fraction(1, 3)', '1/3')
```

**Watch out:** `repr(x)` differs from `str(x)` for strings and some other types. Containers use `repr()` for their items. See [representation](/syntax/special-methods#representation).

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#repr" />

## `format()` {#format}

Converts a value to a string with a format specification.

| Form | Meaning |
|---|---|
| `format(value)` | Same as `str(value)` for most types |
| `format(value, format_spec)` | Calls `value.__format__(format_spec)`; same rules as `f'{value:spec}'` |

```pycon
>>> format(3.14159, '.2f'), format(255, '#x'), format(0.25, '.0%')
('3.14', '0xff', '25%')
>>> format('a', '>3'), format(1234567, ',')
('  a', '1,234,567')
>>> format(1, 'q')
Traceback (most recent call last):
  ...
ValueError: Unknown format code 'q' for object of type 'int'
```

**Watch out:** For the spec language see [format specification](/syntax/format-spec#overview). A non-empty spec on a plain `object()` raises `TypeError`.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#format" />
