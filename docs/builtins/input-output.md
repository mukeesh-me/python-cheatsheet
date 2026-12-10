---
title: Input and output
---

# Input and output

Built-in functions to write text to a stream, read a line from the user, and open files.

## `print()` {#print}

Writes the text form of objects to a stream. The default stream is `sys.stdout`.

| Form | Meaning |
|---|---|
| `print(*objects)` | Write each object with `str()`, with a space between them, then a newline |
| `print(*objects, sep=' ')` | Text between objects |
| `print(*objects, end='\n')` | Text after the last object |
| `print(*objects, file=f)` | Write to the text stream `f`. `None` means `sys.stdout`. |
| `print(*objects, flush=True)` | Flush the stream buffer after the write |

```pycon
>>> print('a', 'b', 3)
a b 3
>>> print('a', 'b', sep='-', end='!\n')
a-b!
>>> print(*[1, 2, 3], sep=', ')
1, 2, 3
>>> import io
>>> buf = io.StringIO()
>>> print('hi', file=buf)
>>> buf.getvalue()
'hi\n'
```

**Watch out:** `print()` with no arguments writes only a newline. `file` must be a text stream, not a `bytes` stream.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#print" />

## `input()` {#input}

Reads one line of text from standard input. Returns it as a `str` without the final newline.

| Form | Meaning |
|---|---|
| `input()` | Read a line |
| `input(prompt)` | Write `prompt` first, without a newline, then read a line |

```python norun
# reads from standard input: needs a user at the keyboard
name = input('Name: ')
age = int(input('Age: '))
print(f'{name} is {age}')
```

**Watch out:** The result is always a `str`. Convert it with `int()` or `float()`. At end of input, `input()` raises `EOFError`.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#input" />

## `open()` {#open}

Opens a file and returns a file object. A text mode gives a text stream. A binary mode gives bytes.

| Form | Meaning |
|---|---|
| `open(file)` | Open for reading in text mode |
| `open(file, mode='r', buffering=-1)` | `buffering`: `-1` default, `0` none (binary only), `1` line (text only), `n` buffer size |
| `open(file, encoding=None, errors=None)` | Text mode only. `errors`: `'strict'`, `'replace'`, `'ignore'`, and others. |
| `open(file, newline=None)` | Text mode only. Control the line ending translation. |
| `open(file, closefd=True, opener=None)` | `closefd=False` keeps a given descriptor open. `opener` is a custom open function. |

| Mode | Meaning |
|---|---|
| `'r'` | Read. The default. Error if the file is missing. |
| `'w'` | Write. Create the file, or empty it. |
| `'x'` | Create and write. `FileExistsError` if the file exists. |
| `'a'` | Append at the end. Create the file if missing. |
| `'+'` | Add to a mode: read and write (`'r+'`, `'w+'`, `'a+'`) |
| `'t'` / `'b'` | Text mode (default) or binary mode |

```python norun
# writes and reads files in the current directory
with open('data.txt', 'w', encoding='utf-8') as f:
    f.write('line 1\nline 2\n')

with open('data.txt', encoding='utf-8') as f:
    for line in f:
        print(line.rstrip())
```

```pycon
>>> open('missing.txt')
Traceback (most recent call last):
  ...
FileNotFoundError: [Errno 2] No such file or directory: 'missing.txt'
>>> open('x.txt', 'rb', encoding='utf-8')
Traceback (most recent call last):
  ...
ValueError: binary mode doesn't take an encoding argument
```

**Watch out:** Use `with` to close the file. On read, `newline=None` turns `\r\n` and `\r` into `\n`. With `newline=''`, lines keep their ending. On write, `newline=None` turns `\n` into `os.linesep`.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#open" />

## Default text encoding (`encoding=`, UTF-8 mode) {#open-encoding}

With `encoding=None`, a text file uses UTF-8 in Python 3.15. Older versions used the locale encoding.

| Form | Meaning |
|---|---|
| `open(f)` | UTF-8 in 3.15 (UTF-8 mode is on by default, PEP 686) <SinceBadge v="3.15" /> |
| `open(f, encoding='utf-8')` | Explicit. Same result in every version. |
| `open(f, encoding='locale')` | Use the locale encoding |
| `-X utf8=0` or `PYTHONUTF8=0` | Turn UTF-8 mode off. The default encoding follows the locale again. |

```pycon
>>> import sys
>>> sys.flags.utf8_mode
1
>>> import os
>>> open(os.devnull).encoding
'utf-8'
>>> open(os.devnull, encoding='locale').encoding == __import__('locale').getencoding()
True
```

**Watch out:** UTF-8 mode also changes the encoding of `sys.stdin`, `sys.stdout`, and file names. Write `encoding=` in code that must run on 3.14 and older.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#open" />
