---
title: 'Objects, attributes, and types'
---

# Objects, attributes, and types

Built-in functions that test types, read and change attributes, and build properties and methods. For class syntax, see [Classes](/syntax/classes).

## `type()` {#type}

Returns the type of an object, or creates a new class.

| Form | Meaning |
|---|---|
| `type(obj)` | Return the type (class) of `obj` |
| `type(name, bases, dict)` | Create a new class with this name, base class tuple, and namespace mapping |
| `type(name, bases, dict, **kwds)` | Same; the keyword arguments go to `__init_subclass__()` and the metaclass |

```pycon
>>> type(3), type('a'), type(None)
(<class 'int'>, <class 'str'>, <class 'NoneType'>)
>>> C = type('C', (object,), {'x': 1})
>>> C.x, C().x, C.__name__
(1, 1, 'C')
```

**Watch out:** `type(obj)` ignores inheritance: `type(True) is int` is `False`. Use `isinstance()` to test for a type or a subclass.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#type" />

## `isinstance()` {#isinstance}

Tests if an object is an instance of a class, or of a subclass of it.

| Form | Meaning |
|---|---|
| `isinstance(obj, cls)` | `True` if `obj` is an instance of `cls` or of a subclass |
| `isinstance(obj, (A, B))` | `True` if `obj` matches any class in the tuple; nested tuples work |
| `isinstance(obj, A \| B)` <SinceBadge v="3.10" /> | Same, with a union type |

```pycon
>>> isinstance(True, int), isinstance(3, (str, bytes)), isinstance(3, int | str)
(True, False, True)
>>> isinstance(3, [int])
Traceback (most recent call last):
  ...
TypeError: isinstance() arg 2 must be a type, a tuple of types, or a union
```

**Watch out:** The second argument must be a class, a tuple, or a union. A list raises `TypeError`.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#isinstance" />

## `issubclass()` {#issubclass}

Tests if a class is a subclass of another class. A class is a subclass of itself.

| Form | Meaning |
|---|---|
| `issubclass(cls, parent)` | `True` if `cls` is `parent` or inherits from it |
| `issubclass(cls, (A, B))` | `True` if `cls` is a subclass of any class in the tuple |
| `issubclass(cls, A \| B)` <SinceBadge v="3.10" /> | Same, with a union type |

```pycon
>>> issubclass(bool, int), issubclass(int, int), issubclass(int, bool)
(True, True, False)
>>> issubclass(bool, str | int)
True
>>> issubclass(3, int)
Traceback (most recent call last):
  ...
TypeError: issubclass() arg 1 must be a class
```

**Watch out:** The first argument must be a class, not an instance.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#issubclass" />

## `id()` {#id}

Returns the identity of an object: an integer that is unique while the object lives.

| Form | Meaning |
|---|---|
| `id(obj)` | Integer identity of `obj`; `a is b` means `id(a) == id(b)` |

```pycon
>>> a = [1]
>>> b = a
>>> id(a) == id(b), a is b, a is [1]
(True, True, False)
```

**Watch out:** CPython detail: the identity is the memory address. Python can reuse it after the object dies.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#id" />

## `hash()` {#hash}

Returns the hash value of an object. Dictionaries and sets use it to find items.

| Form | Meaning |
|---|---|
| `hash(obj)` | Integer from `obj.__hash__()`; raises `TypeError` for unhashable objects |

```pycon
>>> hash(1) == hash(1.0), hash((1, 2)) == hash((1, 2))
(True, True)
>>> hash([1])
Traceback (most recent call last):
  ...
TypeError: unhashable type: 'list'
```

**Watch out:** Objects that are equal must have equal hash values. Hash values of `str` and `bytes` change between runs.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#hash" />

## `callable()` {#callable}

Tests if an object can be called like a function.

| Form | Meaning |
|---|---|
| `callable(obj)` | `True` if `obj` has a `__call__()` method on its type (functions, classes, and so on) |

```pycon
>>> class A: pass
>>> callable(len), callable(A), callable(A()), callable(1)
(True, True, False, False)
```

**Watch out:** A `True` result does not promise that a call works. A `False` result is always correct.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#callable" />

## `getattr()` {#getattr}

Reads an attribute by name, with an optional default value.

| Form | Meaning |
|---|---|
| `getattr(obj, name)` | Same as `obj.name`; raises `AttributeError` if missing |
| `getattr(obj, name, default)` | Return `default` if the attribute is missing |

```pycon
>>> class A: x = 1
>>> getattr(A, 'x'), getattr(A, 'y', 0)
(1, 0)
>>> getattr(A, 'y')
Traceback (most recent call last):
  ...
AttributeError: type object 'A' has no attribute 'y'
```

**Watch out:** The default catches only `AttributeError`. For more on attributes, see [Class and instance attributes](/syntax/classes#attributes).

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#getattr" />

## `setattr()` {#setattr}

Sets an attribute by name.

| Form | Meaning |
|---|---|
| `setattr(obj, name, value)` | Same as `obj.name = value`; returns `None` |

```pycon
>>> class A: pass
>>> a = A()
>>> setattr(a, 'x', 5)
>>> a.x
5
```

**Watch out:** The name can be any string, such as `'my-key'`. You can then read it only with `getattr()`.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#setattr" />

## `hasattr()` {#hasattr}

Tests if an object has an attribute with this name.

| Form | Meaning |
|---|---|
| `hasattr(obj, name)` | `True` if `getattr(obj, name)` works; `False` on `AttributeError` |

```pycon
>>> hasattr('abc', 'upper'), hasattr('abc', 'push')
(True, False)
```

**Watch out:** `hasattr()` runs properties and `__getattr__()`. Code in them can have side effects.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#hasattr" />

## `delattr()` {#delattr}

Deletes an attribute by name.

| Form | Meaning |
|---|---|
| `delattr(obj, name)` | Same as `del obj.name`; raises `AttributeError` if missing |

```pycon
>>> class A: pass
>>> a = A()
>>> a.x = 1
>>> delattr(a, 'x')
>>> hasattr(a, 'x')
False
```

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#delattr" />

## `dir()` {#dir}

Lists the names in a scope, or the attribute names of an object.

| Form | Meaning |
|---|---|
| `dir()` | Sorted names in the current local scope |
| `dir(obj)` | Sorted attribute names of `obj`, including inherited names; uses `__dir__()` |

```pycon
>>> class A:
...     x = 1
>>> a = A()
>>> a.y = 2
>>> [n for n in dir(a) if not n.startswith('__')]
['x', 'y']
```

**Watch out:** `dir()` is for exploring in the shell. The list can be incomplete for classes with a custom `__dir__()`.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#dir" />

## `vars()` {#vars}

Returns the `__dict__` of an object, or the current local names.

| Form | Meaning |
|---|---|
| `vars()` | Same as `locals()` |
| `vars(obj)` | The `__dict__` mapping of `obj`; `TypeError` if `obj` has none |

```pycon
>>> class A:
...     def __init__(self): self.x = 1
>>> vars(A())
{'x': 1}
>>> vars(1)
Traceback (most recent call last):
  ...
TypeError: vars() argument must have __dict__ attribute
```

**Watch out:** Objects with `__slots__` have no `__dict__`. For a class, `vars()` returns a read-only mapping proxy.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#vars" />

## `super()` {#super}

Returns a proxy that finds methods in the parent classes of the next class in the method resolution order.

| Form | Meaning |
|---|---|
| `super()` | In a method: proxy for the class and first argument of that method |
| `super(type, obj)` | Proxy that starts after `type` in the MRO of `obj` |
| `super(type, type2)` | Same, for a class or class method; `type2` is a subclass of `type` |
| `super(type)` | Unbound proxy; rarely used |

```pycon
>>> class Base:
...     def hi(self): return 'base'
>>> class Kid(Base):
...     def hi(self): return 'kid > ' + super().hi()
>>> Kid().hi(), super(Kid, Kid()).hi()
('kid > base', 'base')
```

**Watch out:** Zero-argument `super()` works only in a function defined in a class body. See [Parent access](/syntax/classes#super).

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#super" />

## `property()` {#property}

Creates a managed attribute with a getter, setter, and deleter. Use it as a decorator.

| Form | Meaning |
|---|---|
| `property(fget=None, fset=None, fdel=None, doc=None)` | Build a property from functions |
| `@property` | Make the decorated method the getter |
| `@name.setter` | Add a setter to the property `name` |
| `@name.deleter` | Add a deleter to the property `name` |

```pycon
>>> class P:
...     def __init__(self): self._r = 1
...     @property
...     def r(self): return self._r
>>> P().r
1
>>> P().r = 2
Traceback (most recent call last):
  ...
AttributeError: property 'r' of 'P' object has no setter
```

**Watch out:** A property without a setter is read-only. See [Properties](/syntax/classes#properties).

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#property" />

## `classmethod()` {#classmethod}

Turns a method into a class method. It gets the class as the first argument. Use it as a decorator.

| Form | Meaning |
|---|---|
| `classmethod(function)` | Wrapper that passes the class (not the instance) as `cls` |
| `@classmethod` | Decorator form of the same call |

```pycon
>>> class C:
...     @classmethod
...     def make(cls): return cls()
>>> class D(C): pass
>>> type(D.make()).__name__
'D'
```

**Watch out:** Python 3.13 removed the wrapping of other descriptors, such as `property`, inside `classmethod`. See [Methods](/syntax/classes#methods).

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#classmethod" />

## `staticmethod()` {#staticmethod}

Turns a method into a static method. It gets no automatic first argument. Use it as a decorator.

| Form | Meaning |
|---|---|
| `staticmethod(function)` | Wrapper that does not pass the instance or class |
| `@staticmethod` | Decorator form of the same call |

```pycon
>>> class C:
...     @staticmethod
...     def double(x): return x * 2
>>> C.double(3), C().double(4)
(6, 8)
```

**Watch out:** Since 3.10 a static method is also callable as a plain function.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#staticmethod" />

## `sentinel()` {#sentinel}

Creates a unique placeholder object with a name. Use it when `None` is a valid value.

| Form | Meaning |
|---|---|
| `sentinel(name)` | New unique object; `name` must be a `str` and is its repr |
| `sentinel(name, repr=text)` | Same, with `text` as the repr instead of the name |
| `s.__name__` | The name of the sentinel |
| `s.__module__` | Module where it was created; you can write to it |
| `s \| int` | Union type for type hints |

```pycon
>>> MISSING = sentinel('MISSING')
>>> MISSING, bool(MISSING), MISSING == MISSING
(MISSING, True, True)
>>> sentinel('MISSING') is MISSING, sentinel('MISSING') == MISSING
(False, False)
>>> sentinel('S', repr='<S>')
<S>
```

```pycon
>>> import copy
>>> MISSING = sentinel('MISSING')
>>> def pick(value=MISSING):
...     return 'default' if value is MISSING else value
>>> pick(), pick(None), copy.deepcopy(MISSING) is MISSING
('default', None, True)
```

**Watch out:** Each call makes a new object, even with the same name. Compare with `is`. You cannot subclass `sentinel`. You can pickle a sentinel only when a module variable has the same name.

<SinceBadge v="3.15" />

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#sentinel" />
