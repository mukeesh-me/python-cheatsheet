---
title: 'Imports'
---

# Imports

Import statements load modules and bind names to them, to their attributes, or to their contents.

## Import statement (`import`) {#import}

Loads a module, or a submodule of a package, and binds a name in the current scope.

| Form | Meaning |
|---|---|
| `import a` | Bind the module `a` to the name `a` |
| `import a.b` | Load `a` and `a.b`; bind the name `a` |
| `import a.b.c` | Load every package on the path; bind the name `a` |
| `import a, b` | Several modules in one statement |
| `import a as x` | Bind the module to `x` instead (see the alias entry) |

```pycon
>>> import math
>>> math.sqrt(16)
4.0
>>> import os.path
>>> os.path.join('a', 'b')
'a/b'
```

```pycon
>>> import math, json
>>> math.floor(2.5), json.dumps([1])
(2, '[1]')
>>> import no_such_module
Traceback (most recent call last):
  ...
ModuleNotFoundError: No module named 'no_such_module'
```

**Watch out:** Python runs a module once and caches it in `sys.modules`. Later imports reuse the cached module.

<DocLink href="https://docs.python.org/3.15/reference/simple_stmts.html#import" />

## From-import (`from ... import`) {#from-import}

Loads a module and binds names for chosen attributes or submodules of it.

| Form | Meaning |
|---|---|
| `from a import b` | Bind `b`, an attribute or submodule of `a` |
| `from a import b, c` | Several names |
| `from a import (b, c)` | Parenthesized list; can span lines |
| `from a import (b, c,)` | Trailing comma allowed in parentheses |
| `from a.b import c` | Name from a submodule |
| `from a import b as y` | Bind `b` under the name `y` |
| `from a import b as y, c as z` | Several aliases |
| `from a import *` | Bind all public names (see the star entry) |

```pycon
>>> from math import pi, e
>>> round(pi, 2), round(e, 2)
(3.14, 2.72)
>>> from os import (
...     sep,
...     name as os_name,
... )
>>> sep
'/'
```

```pycon
>>> try:
...     from math import nothing
... except ImportError as err:
...     print(err.name, err.msg.split(' from')[0])
math cannot import name 'nothing'
```

**Watch out:** `from a import b` copies the binding. If `a.b` is rebound later, your name still points to the old object.

<DocLink href="https://docs.python.org/3.15/reference/simple_stmts.html#from" />

## Import alias (`as`) {#import-as}

Binds the imported module or name under a different name.

| Form | Meaning |
|---|---|
| `import a as x` | Bind module `a` to `x` |
| `import a.b as x` | Bind the submodule `a.b` itself to `x` |
| `from a import b as y` | Bind attribute `b` to `y` |
| `from a import (b as y, c as z)` | Aliases in a parenthesized list |

```pycon
>>> import collections.abc as cabc
>>> cabc.__name__
'collections.abc'
>>> from math import floor as fl
>>> fl(2.7)
2
```

**Watch out:** With `as`, Python does not bind the first package name. After `import a.b as x`, the name `a` stays unbound.

<DocLink href="https://docs.python.org/3.15/reference/simple_stmts.html#import" />

## Relative imports (`from . import`) {#relative}

Imports from the same package or a parent package. A leading dot counts package levels from the current module.

| Form | Meaning |
|---|---|
| `from . import a` | Sibling module `a` in the current package |
| `from .a import b` | Name `b` from sibling module `a` |
| `from .. import a` | Module `a` in the parent package |
| `from ..a import b` | Name `b` from module `a` in the parent package |
| `from ... import a` | Two levels above the current package |
| `from .a import b as y` | Relative form with an alias |

```python norun
# needs a package: pkg/__init__.py, pkg/util.py, pkg/sub/mod.py
# inside pkg/sub/mod.py:
from . import helper          # pkg/sub/helper.py
from .helper import work      # name from pkg/sub/helper.py
from .. import util           # pkg/util.py
from ..util import tool       # name from pkg/util.py
```

```pycon
>>> from . import sibling
Traceback (most recent call last):
  ...
ImportError: attempted relative import with no known parent package
```

**Watch out:** Only the `from` form allows relative imports. The code must run as part of a package, not as a top-level script.

<DocLink href="https://docs.python.org/3.15/reference/import.html#relativeimports" />

## Star import (`from a import *`) {#star-import}

Binds every public name of a module. Without `__all__`, public means a name with no leading underscore.

| Form | Meaning |
|---|---|
| `from a import *` | Names from `a.__all__`, or all names without a leading `_` |
| `from . import *` | Star import from the current package |
| `from .a import *` | Star import from a relative module |

```python norun
# needs a module file: demo.py with __all__ = ['a'] and names a, b, _c
from demo import *
print(a)    # works: a is in __all__
# b and _c stay unbound here
```

```pycon
>>> def f():
...     from math import *
Traceback (most recent call last):
  ...
SyntaxError: import * only allowed at module level
```

**Watch out:** Star imports hide where a name comes from and can overwrite names. They work only at module level.

<DocLink href="https://docs.python.org/3.15/reference/simple_stmts.html#import" />

## Export list (`__all__`) {#all}

A module variable that lists the names `from module import *` exports.

| Form | Meaning |
|---|---|
| `__all__ = ['a', 'b']` | Export names `a` and `b` |
| `__all__ = ('a', 'b')` | A tuple works as well |
| `__all__ += ['c']` | Add names later |
| `__all__ = []` | Export nothing |
| `mod.__all__` | Read the list from outside |

```pycon
>>> import json
>>> 'dumps' in json.__all__
True
>>> '_default_encoder' in json.__all__
False
```

```python
# in a module file: only `public` is exported by a star import
__all__ = ['public']

def public(): return 1
def helper(): return 2
```

**Watch out:** `__all__` affects only star imports. Every name stays reachable with `module.name`.

<DocLink href="https://docs.python.org/3.15/reference/simple_stmts.html#module.__all__" />

## Lazy imports (`lazy import`) {#lazy-imports}

Delays loading the module until code first uses the bound name. `lazy` is a soft keyword.

| Form | Meaning |
|---|---|
| `lazy import a` | Bind `a` to a lazy object; load on first use |
| `lazy import a.b` | Lazy form for a dotted module |
| `lazy import a as x` | Lazy import with an alias |
| `lazy import a, b` | Several lazy imports |
| `lazy from a import b` | Lazy from-import |
| `lazy from a import b as y` | Lazy from-import with an alias |
| `lazy from . import b` | Lazy relative from-import |
| `__lazy_modules__ = ['a']` | Make plain imports of the listed modules lazy |
| `python -X lazy_imports=all` | Make eligible imports lazy (`normal` is the default) |
| `PYTHON_LAZY_IMPORTS=all` | Same, from the environment |
| `sys.set_lazy_imports('all')` | Same, from code; `sys.get_lazy_imports()` reads the mode |

```pycon
>>> import sys
>>> lazy import colorsys
>>> 'colorsys' in sys.modules
False
>>> colorsys.__name__
'colorsys'
>>> 'colorsys' in sys.modules
True
```

```pycon
>>> lazy import no_such_module
>>> print('the statement itself did not fail')
the statement itself did not fail
>>> no_such_module
Traceback (most recent call last):
  ...
ModuleNotFoundError: No module named 'no_such_module'
```

```pycon
>>> lazy from os import *
Traceback (most recent call last):
  ...
SyntaxError: lazy from ... import * is not allowed
>>> def f():
...     lazy import os
Traceback (most recent call last):
  ...
SyntaxError: lazy import not allowed inside functions
```

**Watch out:** Import errors appear at first use, not at the statement. Lazy imports are not allowed in functions, classes, `try` blocks, or with `*`.

<SinceBadge v="3.15" />

<DocLink href="https://docs.python.org/3.15/reference/simple_stmts.html#lazy-imports" />

## Import by name (`importlib.import_module()`) {#import-module}

Imports a module from a string at run time. Use it when the module name is data.

| Form | Meaning |
|---|---|
| `importlib.import_module('a.b')` | Import `a.b` and return that module |
| `importlib.import_module('.b', package='a')` | Relative name, with a base package |
| `__import__('a')` | Low-level hook behind `import`; avoid in new code |

```pycon
>>> import importlib
>>> m = importlib.import_module('os.path')
>>> m.__name__
'posixpath'
>>> importlib.import_module('json').dumps({})
'{}'
```

**Watch out:** The function returns the named module itself, even for a dotted name. The statement `import a.b` binds the top package.

<DocLink href="https://docs.python.org/3.15/library/importlib.html#importlib.import_module" />
