---
title: 'Code execution and scope'
---

# Code execution and scope

Built-in functions that run code from strings and compile source. Others read the current scope, import modules by name, and start the debugger or help.

## `eval()` {#eval}

Evaluates one expression from a string or code object, and returns its value.

| Form | Meaning |
|---|---|
| `eval(source)` | Evaluate in the current global and local scope |
| `eval(source, globals)` | Use this dictionary as the global scope |
| `eval(source, globals, locals)` | Use this mapping for local names |
| `eval(source, globals=g, locals=l)` <SinceBadge v="3.13" /> | Keyword arguments |

```pycon
>>> eval('1 + 2'), eval('x * 2', {'x': 4}), eval('a + b', {}, {'a': 1, 'b': 2})
(3, 8, 3)
>>> eval('x = 1')
Traceback (most recent call last):
  ...
SyntaxError: invalid syntax
```

**Watch out:** `eval()` runs any code in the string. Never use it on input that you do not trust. For literals, use `ast.literal_eval()`.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#eval" />

## `exec()` {#exec}

Runs statements from a string or code object. It returns `None`.

| Form | Meaning |
|---|---|
| `exec(source)` | Run in the current global and local scope |
| `exec(source, globals)` | Use this dictionary as the global scope |
| `exec(source, globals, locals)` | Names that the code assigns go into this mapping |
| `exec(source, globals, locals, closure=cells)` <SinceBadge v="3.11" /> | Run a code object that has free variables; `cells` is a tuple of cells |

```pycon
>>> g = {}
>>> exec('y = 5\nz = y + 1', g)
>>> g['y'], g['z'], '__builtins__' in g
(5, 6, True)
>>> def make():
...     n = 3
...     def inner(): print(n)
...     return inner
>>> fn = make()
>>> exec(fn.__code__, {}, closure=fn.__closure__)
3
```

**Watch out:** `exec()` adds `__builtins__` to the global dictionary. In a function, names that the code assigns do not change the local variables.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#exec" />

## `compile()` {#compile}

Compiles source text or an AST into a code object for `eval()` or `exec()`.

| Form | Meaning |
|---|---|
| `compile(source, filename, mode)` | Compile; `filename` appears in tracebacks |
| `compile(source, filename, mode, flags=0, dont_inherit=False, optimize=-1)` | Set compiler flags and the optimization level |
| `compile(..., module=name)` <SinceBadge v="3.15" /> | Module name used to filter syntax warnings |
| `mode='exec'` | A sequence of statements |
| `mode='eval'` | One expression |
| `mode='single'` | One interactive statement; the shell prints a value that is not `None` |
| `mode='func_type'` <SinceBadge v="3.8" /> | A function type comment such as `(int) -> str`; needs `ast.PyCF_ONLY_AST` in `flags` |

```pycon
>>> eval(compile('1 + 2', '<string>', 'eval'))
3
>>> ns = {}
>>> exec(compile('a = 1\nb = a + 1', '<s>', 'exec'), ns)
>>> ns['b']
2
>>> exec(compile('1 + 1', '<s>', 'single'))
2
```

```pycon
>>> import ast
>>> compile('x = 1', '<s>', 'exec', ast.PyCF_ONLY_AST).__class__.__name__
'Module'
```

**Watch out:** `optimize=0` keeps `assert` and `__debug__`. `optimize=1` removes assert statements. `optimize=2` also removes docstrings.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#compile" />

## `globals()` {#globals}

Returns the dictionary of the global scope of the current module.

| Form | Meaning |
|---|---|
| `globals()` | The live `__dict__` of the module that holds the calling code |

```pycon
>>> g = globals()
>>> g['k'] = 7
>>> k
7
```

**Watch out:** The result is the module dictionary itself. A change to it creates or changes a global name.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#globals" />

## `locals()` {#locals}

Returns a mapping of the names in the current local scope.

| Form | Meaning |
|---|---|
| `locals()` at module level or in a class body | The live namespace; same as `globals()` at module level |
| `locals()` in a function, generator, or coroutine <SinceBadge v="3.13" /> | A new independent snapshot dict on each call |

```pycon
>>> def f():
...     x = 1
...     d = locals()
...     x = 2
...     d['x'] = 9
...     return d['x'], x, locals()['x']
>>> f()
(9, 2, 2)
```

**Watch out:** Since 3.13 (PEP 667), a write to the snapshot never changes a function variable. To get a live view, use `frame.f_locals`.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#locals" />

## `__import__()` {#import}

Imports a module by name. The `import` statement calls it. Use `importlib.import_module()` in normal code.

| Form | Meaning |
|---|---|
| `__import__(name)` | Import `name`; for `'a.b'` return the top-level package `a` |
| `__import__(name, globals, locals, fromlist, level)` | Defaults: `None`, `None`, `()`, `0`; with a non-empty `fromlist`, return the module `a.b` |

```pycon
>>> __import__('xml.dom').__name__
'xml'
>>> __import__('xml.dom', fromlist=['minidom']).__name__
'xml.dom'
>>> __import__('no_such_module')
Traceback (most recent call last):
  ...
ModuleNotFoundError: No module named 'no_such_module'
```

**Watch out:** A positive `level` makes a relative import. The `globals` argument then gives the package.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#import__" />

## `breakpoint()` {#breakpoint}

Starts the debugger at this line. By default it calls `pdb.set_trace()`.

| Form | Meaning |
|---|---|
| `breakpoint(*args, **kws)` | Call `sys.breakpointhook(*args, **kws)` |

```python norun
# starts an interactive debugger
def total(items):
    breakpoint()
    return sum(items)
```

**Watch out:** Set the environment variable `PYTHONBREAKPOINT=0` to turn all calls off. Set it to a dotted name to use another debugger.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#breakpoint" />

## `help()` {#help}

Starts the built-in help system, or shows help for an object. Made for the interactive shell.

| Form | Meaning |
|---|---|
| `help()` | Start an interactive help session |
| `help(obj)` | Show the docstring and members of `obj` in a pager |
| `help('name')` | Look up a name, module, or topic by string, such as `'str.split'` or `'if'` |

```python norun
# opens an interactive pager and reads input
help(len)
help('str.split')
help('modules')
```

**Watch out:** `help()` is for interactive use. In a program, read `obj.__doc__` or use `inspect.getdoc()`.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#help" />
