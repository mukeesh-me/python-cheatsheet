---
title: bytes, bytearray, memoryview
---

# bytes, bytearray, memoryview

`bytes` is an immutable sequence of integers from 0 to 255. `bytearray` is the mutable form. `memoryview` is a window onto the memory of another object, without a copy.

Each `bytes.name` row on this page also covers `bytearray.name`, because both types have the method with the same signature. A `bytearray` method that returns a new object returns a `bytearray`. Names that only `bytearray` has get their own `bytearray.name` row.

## Literals and constructors (`bytes()`, `bytearray()`, `b'...'`) {#creating}

Makes a bytes object from a literal, a size, integers, text, or another buffer.

| Form | Meaning |
|---|---|
| `b'abc'`, `b"abc"`, `b'''abc'''` | Bytes literal. Only ASCII characters and escapes are allowed. |
| `rb'\d'` | Raw bytes literal: a backslash stays a backslash |
| `b'\xff\x00'` | Escape for one byte value, in hex |
| `bytes()` | Empty bytes object |
| `bytes(n)` | `n` zero bytes |
| `bytes(iterable)` | Bytes from an iterable of integers in `range(256)` |
| `bytes(text, encoding, errors='strict')` | Encode a `str` |
| `bytes(buffer)` | Immutable copy of any object with the buffer protocol |
| `bytearray(...)` | Same argument forms as `bytes(...)`, but the result is mutable |

```pycon
>>> b'ab\x00', rb'\n', bytes(3)
(b'ab\x00', b'\\n', b'\x00\x00\x00')
>>> bytes([72, 105]), bytes('é', 'utf-8')
(b'Hi', b'\xc3\xa9')
>>> bytearray(b'abc')
bytearray(b'abc')
```

**Watch out:** `bytes(3)` gives three zero bytes. It does not give the byte `b'3'`. A non-ASCII character in a literal is a `SyntaxError`.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#bytes" />

## Common operations (indexing, slicing, `+`, `*`, `in`, `len()`) {#operations}

Bytes objects are sequences. They share the sequence operations with `str` and `list`.

| Form | Meaning |
|---|---|
| `b[i]` | One byte as an `int` from 0 to 255 |
| `b[i:j]`, `b[i:j:k]` | Slice: a new `bytes` (or `bytearray`) object |
| `b1 + b2` | Concatenation: a new object |
| `b * n` | Repeat `n` times |
| `x in b` | `True` if `x` is an `int` byte value or a bytes-like subsequence of `b` |
| `len(b)` | Number of bytes |
| `b1 == b2`, `b1 < b2` | Compare byte by byte. `bytes` equals `bytearray` with the same content. |
| `b % args` | printf-style formatting. Not available on `str`-style `.format()`. |
| `list(b)`, `for x in b` | Iterate over `int` values |
| `hash(b)` | Works for `bytes` only. A `bytearray` is not hashable. |

```pycon
>>> b = b'abc'
>>> b[0], b[0:1], b[-1]
(97, b'a', 99)
>>> 98 in b, b'bc' in b, len(b), b + b'd', b * 2
(True, True, 3, b'abcd', b'abcabc')
>>> b'%d-%s' % (5, b'x'), list(b'ab'), b'ab' == bytearray(b'ab')
(b'5-x', [97, 98], True)
```

**Watch out:** Indexing gives an `int`, but slicing gives bytes. `b'abc'[0]` is `97`, not `b'a'`. Index and slice assignment need a `bytearray`.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#bytes-methods" />

## Case methods (`bytes.lower()`, `bytes.upper()`, `bytes.swapcase()`) {#case}

Changes the case of ASCII letters. Other byte values stay as they are.

| Form | Meaning |
|---|---|
| `bytes.lower()` | Copy with ASCII letters in lower case |
| `bytes.upper()` | Copy with ASCII letters in upper case |
| `bytes.swapcase()` | Copy with the case of each ASCII letter swapped |
| `bytes.capitalize()` | Copy with the first byte upper case and the rest lower case |
| `bytes.title()` | Copy with each word starting in upper case |

```pycon
>>> b'Hello World'.lower(), b'Hello World'.upper()
(b'hello world', b'HELLO WORLD')
>>> b'Hello'.swapcase(), b'hello world'.title(), b'hELLO'.capitalize()
(b'hELLO', b'Hello World', b'Hello')
```

**Watch out:** Only ASCII letters change. There is no `casefold()` for bytes.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#bytes.lower" />

## Search methods (`bytes.find()`, `bytes.index()`, `bytes.count()`) {#search}

Finds a subsequence, or counts it. The subsequence is a bytes-like object or an `int` from 0 to 255.

| Form | Meaning |
|---|---|
| `bytes.find(sub[, start[, end]])` | Lowest index of `sub`, or `-1` |
| `bytes.rfind(sub[, start[, end]])` | Highest index of `sub`, or `-1` |
| `bytes.index(sub[, start[, end]])` | Like `find()`, but raises `ValueError` if `sub` is absent |
| `bytes.rindex(sub[, start[, end]])` | Like `rfind()`, but raises `ValueError` if `sub` is absent |
| `bytes.count(sub[, start[, end]])` | Number of non-overlapping occurrences of `sub` |
| `bytes.startswith(prefix[, start[, end]])` | `True` if the bytes start with `prefix` (or any prefix in a tuple) |
| `bytes.endswith(suffix[, start[, end]])` | `True` if the bytes end with `suffix` (or any suffix in a tuple) |

```pycon
>>> b'abcabc'.find(b'c'), b'abcabc'.rfind(b'c'), b'abc'.find(b'z')
(2, 5, -1)
>>> b'abcabc'.count(b'bc'), b'abc'.find(98), b'abc'.index(b'c')
(2, 1, 2)
>>> b'abc'.startswith((b'x', b'a')), b'abc'.endswith(b'bc')
(True, True)
>>> b'abc'.index(b'z')
Traceback (most recent call last):
  ...
ValueError: subsection not found
```

**Watch out:** To test for membership, use `x in b`. It does not need the `-1` check.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#bytes.find" />

## Test methods (`bytes.isalpha()`, `bytes.isdigit()`, `bytes.isascii()`) {#test}

Returns `True` if the bytes are not empty and every byte has the property. Only ASCII is tested.

| Form | Meaning |
|---|---|
| `bytes.isalpha()` | All bytes are ASCII letters |
| `bytes.isdigit()` | All bytes are ASCII digits |
| `bytes.isalnum()` | All bytes are ASCII letters or digits |
| `bytes.isspace()` | All bytes are ASCII white space |
| `bytes.islower()` | There is a cased byte, and all cased bytes are lower case |
| `bytes.isupper()` | There is a cased byte, and all cased bytes are upper case |
| `bytes.istitle()` | Title case: each word starts in upper case |
| `bytes.isascii()` | All bytes are below 128. This is `True` for empty bytes. |

```pycon
>>> b'abc'.isalpha(), b'a1'.isalnum(), b'12'.isdigit(), b' \t'.isspace()
(True, True, True, True)
>>> b'abc'.islower(), b'Ab Cd'.istitle(), b'\xff'.isascii(), b''.isascii()
(True, True, False, True)
>>> b''.isalpha()
False
```

**Watch out:** `isascii()` is the only test that returns `True` for empty bytes.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#bytes.isalpha" />

## Split and join (`bytes.split()`, `bytes.join()`, `bytes.partition()`) {#split-join}

Cuts bytes into parts, or joins parts into one object.

| Form | Meaning |
|---|---|
| `bytes.split(sep=None, maxsplit=-1)` | List of parts. With no `sep`, split on runs of ASCII white space. |
| `bytes.rsplit(sep=None, maxsplit=-1)` | Like `split()`, but the `maxsplit` splits start from the right |
| `bytes.splitlines(keepends=False)` | List of lines. Keep the line ends if `keepends` is true. |
| `bytes.partition(sep)` | Tuple `(before, sep, after)` at the first `sep` |
| `bytes.rpartition(sep)` | Tuple `(before, sep, after)` at the last `sep` |
| `bytes.join(iterable_of_bytes)` | Join bytes-like items, with the bytes as the separator |

```pycon
>>> b'a,b,c'.split(b','), b' a  b '.split(), b'a b c'.rsplit(None, 1)
([b'a', b'b', b'c'], [b'a', b'b'], [b'a b', b'c'])
>>> b'a\nb\r\n'.splitlines(), b'a\nb\r\n'.splitlines(True)
([b'a', b'b'], [b'a\n', b'b\r\n'])
>>> b'k=v=w'.partition(b'='), b'k=v=w'.rpartition(b'=')
((b'k', b'=', b'v=w'), (b'k=v', b'=', b'w'))
>>> b'-'.join([b'a', b'b']), b''.join([b'x', bytearray(b'y')])
(b'a-b', b'xy')
```

**Watch out:** `join()` raises `TypeError` for a `str` item. A `bytearray` result comes from a `bytearray` separator.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#bytes.split" />

## Trim methods (`bytes.strip()`, `bytes.lstrip()`, `bytes.rstrip()`) {#trim}

Removes edge bytes, or a known prefix or suffix. These methods return a new object.

| Form | Meaning |
|---|---|
| `bytes.strip(bytes=None, /)` | Remove leading and trailing bytes that are in `bytes` (default: ASCII white space) |
| `bytes.lstrip(bytes=None, /)` | Remove leading bytes only |
| `bytes.rstrip(bytes=None, /)` | Remove trailing bytes only |
| `bytes.removeprefix(prefix, /)` <SinceBadge v="3.9" /> | Remove `prefix` if the bytes start with it |
| `bytes.removesuffix(suffix, /)` <SinceBadge v="3.9" /> | Remove `suffix` if the bytes end with it |

```pycon
>>> b'  hi \n'.strip(), b'xxhixx'.strip(b'x'), b'xxhixx'.lstrip(b'x')
(b'hi', b'hi', b'hixx')
>>> b'v1.2'.removeprefix(b'v'), b'a.txt'.removesuffix(b'.txt')
(b'1.2', b'a')
```

**Watch out:** The argument of `strip()` is a set of byte values, not a prefix. `removeprefix()` removes one exact prefix.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#bytes.strip" />

## Pad and align (`bytes.center()`, `bytes.ljust()`, `bytes.rjust()`, `bytes.zfill()`) {#pad}

Makes bytes longer with fill bytes, up to a given width. A shorter width returns a copy.

| Form | Meaning |
|---|---|
| `bytes.center(width, fillchar=b' ', /)` | Center in `width`; `fillchar` is one byte |
| `bytes.ljust(width, fillchar=b' ', /)` | Left-align: fill on the right |
| `bytes.rjust(width, fillchar=b' ', /)` | Right-align: fill on the left |
| `bytes.zfill(width, /)` | Pad on the left with `b'0'`; keep a leading sign in front |
| `bytes.expandtabs(tabsize=8)` | Replace each tab with spaces up to the next tab stop |

```pycon
>>> b'hi'.center(6, b'*'), b'hi'.ljust(4, b'.'), b'hi'.rjust(4)
(b'**hi**', b'hi..', b'  hi')
>>> b'7'.zfill(3), b'-7'.zfill(4), b'a\tb'.expandtabs(4)
(b'007', b'-007', b'a   b')
```

**Watch out:** `fillchar` must be a bytes object of length 1. A `str` or an `int` raises `TypeError`.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#bytes.center" />

## Replace and translate (`bytes.replace()`, `bytes.translate()`, `bytes.maketrans()`) {#replace}

Changes bytes inside an object. The result is a new object. The original does not change.

| Form | Meaning |
|---|---|
| `bytes.replace(old, new, /, count=-1)` | Replace occurrences of `old`. `count` limits how many (keyword argument since 3.15). <SinceBadge v="3.15" /> |
| `bytes.translate(table, /, delete=b'')` | Delete the bytes in `delete`, then map each byte through `table` (256 bytes, or `None`) |
| `bytes.maketrans(frm, to, /)` | Static method. Build a 256-byte table that maps `frm[i]` to `to[i]`. |

```pycon
>>> b'banana'.replace(b'a', b'o'), b'banana'.replace(b'a', b'o', 2)
(b'bonono', b'bonona')
>>> table = bytes.maketrans(b'abc', b'xyz')
>>> b'aabbcc'.translate(table), b'hello'.translate(None, b'l')
(b'xxyyzz', b'heo')
```

**Watch out:** `maketrans()` needs `frm` and `to` of the same length. It is a static method of the type, not of an instance.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#bytes.replace" />

## Convert (`bytes.decode()`, `bytes.hex()`, `bytes.fromhex()`) {#convert}

Converts between bytes, text, and hex strings. `fromhex()` is a class method.

| Form | Meaning |
|---|---|
| `bytes.decode(encoding='utf-8', errors='strict')` | Decode to a `str` |
| `bytes.hex(sep=<none>, bytes_per_sep=1)` <SinceBadge v="3.8" /> | Hex `str`. Optional `sep` goes between bytes. A negative `bytes_per_sep` counts from the left. |
| `bytes.fromhex(string, /)` | Class method: build bytes from a hex string. It skips ASCII white space. |

```pycon
>>> b'\xc3\xa9'.decode(), b'\xff'.decode('utf-8', 'replace')
('é', '�')
>>> b'\xb9\x01\xef'.hex(), b'\xb9\x01\xef'.hex(':')
('b901ef', 'b9:01:ef')
>>> b'\xb9\x01\xef'.hex(':', -2)
'b901:ef'
>>> bytes.fromhex('b9 01ef'), bytearray.fromhex('ff')
(b'\xb9\x01\xef', bytearray(b'\xff'))
```

**Watch out:** `bytes.fromhex()` accepts `bytes` input since 3.14. <SinceBadge v="3.14" /> Older versions accept `str` only. `int.to_bytes()` makes bytes from an integer.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#bytes.hex" />

## bytearray mutation (`bytearray.append()`, `bytearray.extend()`, `bytearray.insert()`) {#bytearray-mutation}

Changes a `bytearray` in place. Item and slice assignment, `del`, and `+=` work too.

| Form | Meaning |
|---|---|
| `bytearray.append(item, /)` | Add one `int` from 0 to 255 at the end |
| `bytearray.extend(iterable_of_ints, /)` | Add all items of an iterable of integers (or bytes-like) at the end |
| `bytearray.insert(index, item, /)` | Insert one `int` before `index` |
| `bytearray.pop(index=-1, /)` | Remove and return the `int` at `index` |
| `bytearray.remove(value, /)` | Remove the first byte with this value; raises `ValueError` if none |
| `bytearray.reverse()` | Reverse the bytes in place |
| `bytearray.clear()` | Remove all bytes |
| `bytearray.copy()` | Return a shallow copy |

```pycon
>>> a = bytearray(b'abc')
>>> a.append(100); a.extend(b'ef'); a.insert(0, 90)
>>> a
bytearray(b'Zabcdef')
>>> a.pop(), a.pop(0), a.remove(99), a
(102, 90, None, bytearray(b'abde'))
>>> a[0] = 65; a[1:2] = b'XYZ'; del a[0]; a += b'!'
>>> a, a.copy() == a
(bytearray(b'XYZde!'), True)
```

**Watch out:** `append(256)` raises `ValueError`. The methods return `None`, except `pop()` and `copy()`.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#bytearray.append" />

## bytearray size and buffer (`bytearray.resize()`, `bytearray.take_bytes()`) {#bytearray-buffer}

Sets the size of a `bytearray`, or removes bytes from it and returns them as `bytes`.

| Form | Meaning |
|---|---|
| `bytearray.resize(size, /)` <SinceBadge v="3.14" /> | Set the length in place. New bytes are `\x00`. Raises `ValueError` for a negative size. |
| `bytearray.take_bytes(n=None, /)` <SinceBadge v="3.15" /> | Remove the first `n` bytes and return them as `bytes`. With no `n`, take all bytes. A negative `n` leaves the last `-n` bytes. |

```pycon
>>> a = bytearray(b'abcdef')
>>> a.resize(8); a
bytearray(b'abcdef\x00\x00')
>>> a.resize(3); a
bytearray(b'abc')
>>> a = bytearray(b'abcdef')
>>> a.take_bytes(2), a
(b'ab', bytearray(b'cdef'))
>>> a.take_bytes(-1), a
(b'cde', bytearray(b'f'))
>>> a.take_bytes(), a
(b'f', bytearray(b''))
```

**Watch out:** `take_bytes(-1)` takes all bytes except the last one. `take_bytes(9)` on three bytes raises `IndexError`. CPython detail: taking all bytes does not copy them.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#bytearray.take_bytes" />

## memoryview creation and slicing (`memoryview()`, `m[i]`, `m[i:j]`) {#memoryview}

A `memoryview` shows the memory of an object that has the buffer protocol. A slice shares that memory.

| Form | Meaning |
|---|---|
| `memoryview(obj)` | View of `obj`, such as `bytes`, `bytearray`, or `array.array` |
| `m[i]` | One item, as an `int` for format `B` |
| `m[i:j]` | A new view of the same memory. It does not copy. |
| `m[i] = x`, `m[i:j] = data` | Write through to the object. Needs a writable view. The slice size must not change. |
| `len(m)`, `bytes(m)`, `m == other` | Items in the first dimension; copy to `bytes`; compare item by item |
| `with memoryview(obj) as m:` | Release the view when the block ends |

```pycon
>>> data = bytearray(b'abcd')
>>> m = memoryview(data)
>>> part = m[1:3]
>>> part[0] = 122
>>> data, bytes(part), len(m)
(bytearray(b'azcd'), b'zc', 4)
>>> memoryview(b'ab')[0] = 1
Traceback (most recent call last):
  ...
TypeError: cannot modify read-only memory
```

**Watch out:** While a view exists, a `bytearray` cannot change size. `append()` raises `BufferError`. Call `release()` first.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#memoryview" />

## memoryview attributes (`memoryview.format`, `memoryview.nbytes`, `memoryview.shape`) {#memoryview-attributes}

Read-only attributes that describe the layout of the viewed memory.

| Form | Meaning |
|---|---|
| `memoryview.obj` | The object that the view uses |
| `memoryview.format` | Item format, in `struct` module syntax. `'B'` for bytes. |
| `memoryview.itemsize` | Size of one item, in bytes |
| `memoryview.nbytes` | Total size, in bytes: the product of `shape` and `itemsize` |
| `memoryview.readonly` | `True` if the view cannot write |
| `memoryview.ndim` | Number of dimensions |
| `memoryview.shape` | Tuple with the length of each dimension |
| `memoryview.strides` | Tuple with the byte step for each dimension |
| `memoryview.suboffsets` | Tuple used by PIL-style arrays; `()` for plain data |
| `memoryview.c_contiguous` | `True` if the memory is C-contiguous |
| `memoryview.f_contiguous` | `True` if the memory is Fortran-contiguous |
| `memoryview.contiguous` | `True` if the memory is contiguous |

```pycon
>>> m = memoryview(b'abcdefgh').cast('I')
>>> m.format, m.itemsize, m.nbytes, len(m), m.shape, m.ndim
('I', 4, 8, 2, (2,), 1)
>>> m.strides, m.readonly, m.contiguous, m.obj
((4,), True, True, b'abcdefgh')
```

**Watch out:** `len(m)` counts items in the first dimension. `nbytes` counts bytes. They differ when `itemsize` is more than 1.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#memoryview.nbytes" />

## memoryview methods (`memoryview.cast()`, `memoryview.tobytes()`, `memoryview.tolist()`) {#memoryview-methods}

Changes the shape or format of a view, copies its data out, or releases it.

| Form | Meaning |
|---|---|
| `memoryview.cast(format, /, shape=<none>)` | New view of the same memory with another format or shape |
| `memoryview.tobytes(order='C')` | Copy the data to a `bytes` object |
| `memoryview.tolist()` | Copy the data to a list (nested for many dimensions) |
| `memoryview.toreadonly()` <SinceBadge v="3.8" /> | New read-only view of the same memory |
| `memoryview.release()` | Free the buffer. Later use raises `ValueError`. |
| `memoryview.hex(sep=<none>, bytes_per_sep=1)` | Hex `str` of the data, like `bytes.hex()` |
| `memoryview.count(value, /)` <SinceBadge v="3.14" /> | Number of items equal to `value` |
| `memoryview.index(value, start=0, stop=sys.maxsize, /)` <SinceBadge v="3.14" /> | Index of the first item equal to `value`; raises `ValueError` if none |

```pycon
>>> m = memoryview(bytearray(b'abcdef'))
>>> m.hex(':'), m.count(97), m.index(100), m.toreadonly().readonly
('61:62:63:64:65:66', 1, 3, True)
>>> g = m.cast('B', (2, 3))
>>> g.shape, g.tolist(), g[1, 2]
((2, 3), [[97, 98, 99], [100, 101, 102]], 102)
>>> m.release(); m[0]
Traceback (most recent call last):
  ...
ValueError: operation forbidden on released memoryview object
```

**Watch out:** `cast()` changes only the view. The data stays in place. The new shape must match the byte size.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#memoryview.cast" />
