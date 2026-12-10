---
title: 'Special methods'
---

# Special methods

Special methods (dunder methods) let a class take part in syntax, built-in functions, and protocols. Python calls them; you rarely call them directly.

## Object life (`__new__`, `__init__`, `__del__`) {#object-life}

Methods that create, set up, and finalize an object.

| Form | Meaning |
|---|---|
| `__new__(cls, ...)` | Create the instance; first step of `C(...)` |
| `__init__(self, ...)` | Set up the new instance; second step of `C(...)` |
| `__del__(self)` | Finalizer; runs when the object is about to be destroyed |

```pycon
>>> class T:
...     def __new__(cls):
...         print('new'); return super().__new__(cls)
...     def __init__(self): print('init')
...     def __del__(self): print('del')
>>> t = T()
new
init
>>> del t
del
```

**Watch out:** CPython detail: `__del__()` runs at once when the reference count reaches zero. Other implementations may delay it.

<DocLink href="https://docs.python.org/3.15/reference/datamodel.html#object.__new__" />

## Representation (`__repr__`, `__str__`, `__format__`, `__bytes__`) {#representation}

Methods that turn an object into text or bytes.

| Form | Meaning |
|---|---|
| `__repr__(self)` | Official string for developers; called by `repr(x)` and the REPL |
| `__str__(self)` | Readable string; called by `str(x)` and `print(x)` |
| `__format__(self, spec)` | Formatted string; called by `format(x, spec)` and `f'{x:spec}'` |
| `__bytes__(self)` | Bytes form; called by `bytes(x)` |

```pycon
>>> class P:
...     def __repr__(self): return 'P()'
...     def __str__(self): return 'a point'
...     def __format__(self, spec): return f'<{spec}>'
...     def __bytes__(self): return b'p'
>>> p = P()
>>> repr(p), str(p), bytes(p)
('P()', 'a point', b'p')
>>> format(p, 'x'), f'{p:y}'
('<x>', '<y>')
```

**Watch out:** Without `__str__()`, `str(x)` uses `__repr__()`. Containers always show their items with `__repr__()`.

<DocLink href="https://docs.python.org/3.15/reference/datamodel.html#object.__repr__" />

## Comparison (`__lt__`, `__eq__`, ...) {#comparison}

Methods that define the comparison operators. Return `NotImplemented` for types you do not handle.

| Form | Meaning |
|---|---|
| `__lt__(self, other)` | `self < other` |
| `__le__(self, other)` | `self <= other` |
| `__eq__(self, other)` | `self == other` |
| `__ne__(self, other)` | `self != other`; the default inverts `__eq__()` |
| `__gt__(self, other)` | `self > other` |
| `__ge__(self, other)` | `self >= other` |

```pycon
>>> class V:
...     def __init__(self, n): self.n = n
...     def __eq__(self, o):
...         return self.n == o.n if isinstance(o, V) else NotImplemented
...     def __lt__(self, o):
...         return self.n < o.n if isinstance(o, V) else NotImplemented
>>> V(1) == V(1), V(1) < V(2), V(1) == 1
(True, True, False)
>>> sorted([V(3), V(1)])[0].n
1
```

**Watch out:** After `NotImplemented`, Python tries the reflected method of the other operand. If that fails too, `<` raises `TypeError`.

<DocLink href="https://docs.python.org/3.15/reference/datamodel.html#object.__lt__" />

## Hashing (`__hash__`) {#hashing}

Returns an integer hash for dictionary keys and set members. Equal objects must have equal hashes.

| Form | Meaning |
|---|---|
| `__hash__(self)` | Integer hash; called by `hash(x)` and by `dict` and `set` |
| `__hash__ = None` | Mark instances as unhashable |

```pycon
>>> class K:
...     def __init__(self, v): self.v = v
...     def __eq__(self, o): return self.v == o.v
...     def __hash__(self): return hash(self.v)
>>> len({K(1), K(1)})
1
```

```pycon
>>> class U:
...     def __eq__(self, o): return True
>>> hash(U())
Traceback (most recent call last):
  ...
TypeError: unhashable type: 'U'
```

**Watch out:** A class that defines `__eq__()` without `__hash__()` gets `__hash__ = None`. Hash only immutable data.

<DocLink href="https://docs.python.org/3.15/reference/datamodel.html#object.__hash__" />

## Truth value (`__bool__`) {#truth}

Decides whether an object counts as true. Without it, Python uses `__len__()`.

| Form | Meaning |
|---|---|
| `__bool__(self)` | Return `True` or `False`; called by `bool(x)`, `if x:`, and `not x` |
| `__len__(self)` | Fallback: the object is false when its length is 0 |

```pycon
>>> class Bag:
...     def __init__(self, n): self.n = n
...     def __len__(self): return self.n
>>> bool(Bag(0)), bool(Bag(2))
(False, True)
>>> class Always:
...     def __len__(self): return 0
...     def __bool__(self): return True
>>> bool(Always())
True
```

**Watch out:** An object with neither method is always true.

<DocLink href="https://docs.python.org/3.15/reference/datamodel.html#object.__bool__" />

## Attribute access (`__getattr__`, `__getattribute__`, ...) {#attribute-access}

Methods that customize reading, writing, deleting, and listing attributes.

| Form | Meaning |
|---|---|
| `__getattribute__(self, name)` | Runs on every read `obj.name` |
| `__getattr__(self, name)` | Runs on a read only after the normal lookup fails |
| `__setattr__(self, name, value)` | Runs on `obj.name = value` |
| `__delattr__(self, name)` | Runs on `del obj.name` |
| `__dir__(self)` | Gives the names that `dir(obj)` shows |

```pycon
>>> class A:
...     def __getattr__(self, name): return name.upper()
...     def __setattr__(self, name, v):
...         print('set', name); super().__setattr__(name, v)
...     def __delattr__(self, name): print('del', name)
>>> a = A()
>>> a.abc
'ABC'
>>> a.x = 1
set x
>>> del a.x
del x
```

**Watch out:** Never read `self.name` inside `__getattribute__()` for the same name. That calls the method again. Use `super()` instead.

<DocLink href="https://docs.python.org/3.15/reference/datamodel.html#object.__getattr__" />

## Descriptors (`__get__`, `__set__`, `__delete__`) {#descriptors}

Methods of an object stored as a class attribute. They control access to that attribute on instances.

| Form | Meaning |
|---|---|
| `__get__(self, obj, owner=None)` | Read `obj.name`; `obj` is `None` for `Class.name` |
| `__set__(self, obj, value)` | Write `obj.name = value`; makes a data descriptor |
| `__delete__(self, obj)` | Run `del obj.name` |

```pycon
>>> class Pos:
...     def __set_name__(self, owner, name): self.n = '_' + name
...     def __get__(self, obj, owner=None):
...         return self if obj is None else getattr(obj, self.n)
...     def __set__(self, obj, v):
...         if v < 0: raise ValueError('negative')
...         setattr(obj, self.n, v)
>>> class Item:
...     qty = Pos()
>>> i = Item(); i.qty = 3; i.qty
3
```

**Watch out:** A descriptor works only as an attribute of a class. Functions, `property`, `classmethod`, and `staticmethod` are descriptors.

<DocLink href="https://docs.python.org/3.15/reference/datamodel.html#object.__get__" />

## Attribute naming hook (`__set_name__`) {#set-name}

Python calls this method on each attribute of a new class that has it. It gets the class and name.

| Form | Meaning |
|---|---|
| `__set_name__(self, owner, name)` | Called once per attribute when the class `owner` is created |

```pycon
>>> class Field:
...     def __set_name__(self, owner, name):
...         print(owner.__name__, name)
>>> class Model:
...     title = Field()
...     author = Field()
Model title
Model author
```

**Watch out:** Python does not call the hook when you assign an object to an existing class later.

<DocLink href="https://docs.python.org/3.15/reference/datamodel.html#object.__set_name__" />

## Containers (`__getitem__`, `__len__`, `__iter__`, ...) {#containers}

Methods that make an object behave as a sequence, mapping, or iterator.

| Form | Meaning |
|---|---|
| `__len__(self)` | Number of items; called by `len(x)` |
| `__getitem__(self, key)` | Read `x[key]`; also gives the old iteration fallback |
| `__setitem__(self, key, value)` | Write `x[key] = value` |
| `__delitem__(self, key)` | Run `del x[key]` |
| `__contains__(self, item)` | Membership test `item in x` |
| `__iter__(self)` | Return an iterator; called by `iter(x)` and `for` |
| `__next__(self)` | Return the next item or raise `StopIteration`; defined on iterators |
| `__reversed__(self)` | Return an iterator in reverse order; called by `reversed(x)` |
| `__missing__(self, key)` | Called by `dict` subclasses when `x[key]` finds no key |
| `__length_hint__(self)` | Estimated length; used by `operator.length_hint(x)` |

```pycon
>>> class Row:
...     def __init__(self): self.d = [10, 20, 30]
...     def __len__(self): return len(self.d)
...     def __getitem__(self, i): return self.d[i]
...     def __setitem__(self, i, v): self.d[i] = v
...     def __contains__(self, v): return v in self.d
>>> r = Row(); r[0] = 5
>>> len(r), r[0], 20 in r, list(r)
(3, 5, True, [5, 20, 30])
```

```pycon
>>> class Doubler(dict):
...     def __missing__(self, key): return key * 2
>>> Doubler()['ab']
'abab'
```

**Watch out:** A class with only `__getitem__()` is still iterable. Python calls it with 0, 1, 2, ... until `IndexError`.

<DocLink href="https://docs.python.org/3.15/reference/datamodel.html#object.__getitem__" />

## Binary operators (`__add__`, `__mul__`, ...) {#binary-operators}

Methods for the arithmetic and bit operators. Return `NotImplemented` if the other operand is unsupported.

| Form | Meaning |
|---|---|
| `__add__(self, other)` | `self + other` |
| `__sub__(self, other)` | `self - other` |
| `__mul__(self, other)` | `self * other` |
| `__matmul__(self, other)` | `self @ other` |
| `__truediv__(self, other)` | `self / other` |
| `__floordiv__(self, other)` | `self // other` |
| `__mod__(self, other)` | `self % other` |
| `__divmod__(self, other)` | `divmod(self, other)` |
| `__pow__(self, other, mod=None)` | `self ** other` and `pow(self, other, mod)` |
| `__lshift__(self, other)` | `self << other` |
| `__rshift__(self, other)` | `self >> other` |
| `__and__(self, other)` | `self & other` |
| `__xor__(self, other)` | `self ^ other` |
| `__or__(self, other)` | `self \| other` |

```pycon
>>> class V:
...     def __init__(self, x): self.x = x
...     def __add__(self, o):
...         if not isinstance(o, V): return NotImplemented
...         return V(self.x + o.x)
>>> (V(1) + V(2)).x
3
>>> V(1) + 1
Traceback (most recent call last):
  ...
TypeError: unsupported operand type(s) for +: 'V' and 'int'
```

**Watch out:** Python tries `a.__add__(b)` first. After `NotImplemented`, it tries `b.__radd__(a)`.

<DocLink href="https://docs.python.org/3.15/reference/datamodel.html#object.__add__" />

## Unary operators and conversions (`__neg__`, `__int__`, ...) {#unary-conversions}

Methods for unary operators and for conversion to number types.

| Form | Meaning |
|---|---|
| `__neg__(self)` | `-self` |
| `__pos__(self)` | `+self` |
| `__abs__(self)` | `abs(self)` |
| `__invert__(self)` | `~self` |
| `__complex__(self)` | `complex(self)` |
| `__int__(self)` | `int(self)` |
| `__float__(self)` | `float(self)` |
| `__index__(self)` | Lossless integer; used by `bin()`, `hex()`, `oct()`, indexes, and slices |
| `__round__(self, ndigits=None)` | `round(self, ndigits)` |
| `__trunc__(self)` | `math.trunc(self)` |
| `__floor__(self)` | `math.floor(self)` |
| `__ceil__(self)` | `math.ceil(self)` |

```pycon
>>> class N:
...     def __index__(self): return 1
...     def __neg__(self): return 'negated'
>>> hex(N()), -N(), ['a', 'b'][N()]
('0x1', 'negated', 'b')
```

```pycon
>>> import math
>>> class F:
...     def __floor__(self): return 1
...     def __round__(self, n=None): return ('round', n)
>>> math.floor(F()), round(F()), round(F(), 2)
(1, ('round', None), ('round', 2))
```

**Watch out:** `__index__()` must return an `int`. `int(x)` uses `__int__()`, then `__index__()`.

<DocLink href="https://docs.python.org/3.15/reference/datamodel.html#object.__neg__" />

## Reflected operators (`__radd__`, `__rmul__`, ...) {#reflected-operators}

Methods for binary operators when the left operand cannot handle the operation.

| Form | Meaning |
|---|---|
| `__radd__(self, other)` | `other + self` |
| `__rsub__(self, other)` | `other - self` |
| `__rmul__(self, other)` | `other * self` |
| `__rmatmul__(self, other)` | `other @ self` |
| `__rtruediv__(self, other)` | `other / self` |
| `__rfloordiv__(self, other)` | `other // self` |
| `__rmod__(self, other)` | `other % self` |
| `__rdivmod__(self, other)` | `divmod(other, self)` |
| `__rpow__(self, other, mod=None)` | `other ** self` |
| `__rlshift__(self, other)` | `other << self` |
| `__rrshift__(self, other)` | `other >> self` |
| `__rand__(self, other)` | `other & self` |
| `__rxor__(self, other)` | `other ^ self` |
| `__ror__(self, other)` | `other \| self` |

```pycon
>>> class Money:
...     def __init__(self, c): self.c = c
...     def __radd__(self, other): return Money(other + self.c)
>>> (5 + Money(10)).c
15
```

**Watch out:** Python calls a reflected method only if the left operand returns `NotImplemented` or lacks the method. A subclass on the right gets the first try.

<DocLink href="https://docs.python.org/3.15/reference/datamodel.html#object.__radd__" />

## In-place operators (`__iadd__`, `__imul__`, ...) {#inplace-operators}

Methods for augmented assignment. They should change `self` and return it. Without them, Python uses the binary method.

| Form | Meaning |
|---|---|
| `__iadd__(self, other)` | `self += other` |
| `__isub__(self, other)` | `self -= other` |
| `__imul__(self, other)` | `self *= other` |
| `__imatmul__(self, other)` | `self @= other` |
| `__itruediv__(self, other)` | `self /= other` |
| `__ifloordiv__(self, other)` | `self //= other` |
| `__imod__(self, other)` | `self %= other` |
| `__ipow__(self, other, mod=None)` | `self **= other` |
| `__ilshift__(self, other)` | `self <<= other` |
| `__irshift__(self, other)` | `self >>= other` |
| `__iand__(self, other)` | `self &= other` |
| `__ixor__(self, other)` | `self ^= other` |
| `__ior__(self, other)` | `self \|= other` |

```pycon
>>> class Acc:
...     def __init__(self): self.items = []
...     def __iadd__(self, x):
...         self.items.append(x); return self
>>> a = Acc(); b = a
>>> a += 1
>>> a is b, a.items
(True, [1])
```

**Watch out:** The result of the method is bound to the name. If you forget `return self`, the name becomes `None`.

<DocLink href="https://docs.python.org/3.15/reference/datamodel.html#object.__iadd__" />

## Context managers (`__enter__`, `__exit__`) {#context-managers}

Methods that let an object work in a `with` statement.

| Form | Meaning |
|---|---|
| `__enter__(self)` | Runs on entry; its result is bound by `as` |
| `__exit__(self, exc_type, exc, tb)` | Runs on exit; a true result suppresses the exception |

```pycon
>>> class Tag:
...     def __enter__(self):
...         print('enter'); return 'value'
...     def __exit__(self, exc_type, exc, tb):
...         print('exit', exc_type.__name__ if exc_type else None)
>>> with Tag() as v:
...     print(v)
enter
value
exit None
```

**Watch out:** Python calls `__exit__()` even when the body raises. The three arguments are `None` when there is no exception.

<DocLink href="https://docs.python.org/3.15/reference/datamodel.html#object.__enter__" />

## Async protocols (`__await__`, `__aiter__`, `__aenter__`, ...) {#async}

Methods for `await`, `async for`, and `async with`.

| Form | Meaning |
|---|---|
| `__await__(self)` | Return an iterator; makes the object awaitable by `await x` |
| `__aiter__(self)` | Return an asynchronous iterator; called by `async for` |
| `__anext__(self)` | Return an awaitable for the next item or raise `StopAsyncIteration` |
| `__aenter__(self)` | Awaitable that runs on entry to `async with` |
| `__aexit__(self, exc_type, exc, tb)` | Awaitable that runs on exit from `async with` |

```pycon
>>> import asyncio
>>> class Res:
...     async def __aenter__(self): print('open'); return self
...     async def __aexit__(self, *exc): print('close')
>>> async def main():
...     async with Res():
...         print('work')
>>> asyncio.run(main())
open
work
close
```

**Watch out:** These methods are `async def` functions, except `__aiter__()` and `__await__()`. Those return an iterator.

<DocLink href="https://docs.python.org/3.15/reference/datamodel.html#object.__aenter__" />

## Calling an object (`__call__`) {#call}

Makes an instance callable like a function.

| Form | Meaning |
|---|---|
| `__call__(self, ...)` | Runs on `obj(...)`; takes any parameters |
| `callable(obj)` | True if the type has `__call__()` |

```pycon
>>> class Adder:
...     def __init__(self, n): self.n = n
...     def __call__(self, x): return x + self.n
>>> add3 = Adder(3)
>>> add3(4), callable(add3)
(7, True)
```

**Watch out:** Python looks up `__call__()` on the type. Setting `obj.__call__` on one instance has no effect.

<DocLink href="https://docs.python.org/3.15/reference/datamodel.html#object.__call__" />

## Subclass hook (`__init_subclass__`) {#init-subclass}

A class method that Python calls on a base class each time someone defines a subclass.

| Form | Meaning |
|---|---|
| `__init_subclass__(cls, **kwargs)` | Runs when a subclass is created; `cls` is the new subclass |
| `class C(Base, key=1):` | Passes `key=1` to the hook |

```pycon
>>> class Plugin:
...     registry = []
...     def __init_subclass__(cls, **kw):
...         super().__init_subclass__(**kw)
...         Plugin.registry.append(cls.__name__)
>>> class A(Plugin): pass
>>> class B(Plugin): pass
>>> Plugin.registry
['A', 'B']
```

**Watch out:** The method is an implicit class method. Always call `super().__init_subclass__(**kw)`.

<DocLink href="https://docs.python.org/3.15/reference/datamodel.html#object.__init_subclass__" />

## Subscripting a class (`__class_getitem__`) {#class-getitem}

A class method that runs on `Class[item]`. Generic classes use it to return an alias.

| Form | Meaning |
|---|---|
| `__class_getitem__(cls, item)` | Runs on `C[item]` |
| `types.GenericAlias(cls, item)` | Common return value |

```pycon
>>> class Box:
...     def __class_getitem__(cls, item):
...         return f'{cls.__name__} of {item.__name__}'
>>> Box[int]
'Box of int'
```

**Watch out:** `__class_getitem__()` is for the class. `__getitem__()` is for instances. A metaclass `__getitem__()` takes priority.

<DocLink href="https://docs.python.org/3.15/reference/datamodel.html#object.__class_getitem__" />

## Pattern match positions (`__match_args__`) {#match-args}

A class attribute that lists attribute names for positional sub-patterns in `case` clauses.

| Form | Meaning |
|---|---|
| `__match_args__ = ('x', 'y')` | `case C(a, b)` matches `a` to `x` and `b` to `y` |
| `__match_args__ = ()` | No positional patterns allowed |

```pycon
>>> class Pt:
...     __match_args__ = ('x', 'y')
...     def __init__(self, x, y): self.x, self.y = x, y
>>> match Pt(1, 2):
...     case Pt(a, b):
...         print(a, b)
1 2
```

**Watch out:** Dataclasses and named tuples set `__match_args__` for you. Keyword patterns need no `__match_args__`.

<SinceBadge v="3.10" />

<DocLink href="https://docs.python.org/3.15/reference/datamodel.html#object.__match_args__" />

## Base class substitution (`__mro_entries__`) {#mro-entries}

Lets a non-class object in the base class list say which real classes to use instead.

| Form | Meaning |
|---|---|
| `__mro_entries__(self, bases)` | Return a tuple of classes that replaces this object in the bases |
| `C.__orig_bases__` | The original base list, saved by Python |

```pycon
>>> class Alias:
...     def __mro_entries__(self, bases):
...         return (dict,)
>>> class Config(Alias()): pass
>>> issubclass(Config, dict), len(Config.__orig_bases__)
(True, 1)
```

**Watch out:** `typing.Generic[T]` and `Protocol[T]` rely on this hook. Most code never needs it.

<DocLink href="https://docs.python.org/3.15/reference/datamodel.html#object.__mro_entries__" />

## Instance and subclass checks (`__instancecheck__`, `__subclasscheck__`) {#instance-checks}

Metaclass methods that change what `isinstance()` and `issubclass()` report.

| Form | Meaning |
|---|---|
| `__instancecheck__(cls, instance)` | Runs on `isinstance(instance, cls)` |
| `__subclasscheck__(cls, subclass)` | Runs on `issubclass(subclass, cls)` |
| `__prepare__(name, bases, **kw)` | Metaclass class method: return the namespace for a new class body |

```pycon
>>> class Meta(type):
...     def __instancecheck__(cls, obj): return obj == 1
...     def __subclasscheck__(cls, sub): return sub is int
>>> class One(metaclass=Meta): pass
>>> isinstance(1, One), isinstance(2, One), issubclass(int, One)
(True, False, True)
```

**Watch out:** Define these on the metaclass, not on the class itself. The abstract base classes in `abc` use them.

<DocLink href="https://docs.python.org/3.15/reference/datamodel.html#type.__instancecheck__" />

## Buffer protocol (`__buffer__`, `__release_buffer__`) {#buffer}

Python methods that expose a memory buffer, for `memoryview()` and other buffer consumers.

| Form | Meaning |
|---|---|
| `__buffer__(self, flags)` | Return a `memoryview` of the object's memory |
| `__release_buffer__(self, buffer)` | Release a view that `__buffer__()` gave out |

```pycon
>>> class Data:
...     def __buffer__(self, flags): return memoryview(b'abc')
...     def __release_buffer__(self, view): view.release()
>>> bytes(Data())
b'abc'
```

**Watch out:** The Python-level buffer protocol is new in 3.12. Before that, only C extensions could provide buffers.

<SinceBadge v="3.12" />

<DocLink href="https://docs.python.org/3.15/reference/datamodel.html#object.__buffer__" />

## Copy, pickle, and path protocols (`__copy__`, `__reduce__`, `__fspath__`) {#library-protocols}

Methods that standard library functions look for. They are not syntax, but the data model lists some of them.

| Form | Meaning |
|---|---|
| `__copy__(self)` | Shallow copy; called by `copy.copy(x)` |
| `__deepcopy__(self, memo)` | Deep copy; called by `copy.deepcopy(x)` |
| `__replace__(self, **changes)` | Copy with changes; called by `copy.replace(x, **changes)` <SinceBadge v="3.13" /> |
| `__getstate__(self)` | State to save for `pickle` and `copy` |
| `__setstate__(self, state)` | Restore the state that `__getstate__()` gave |
| `__reduce__(self)` | Recipe to rebuild the object for `pickle` |
| `__fspath__(self)` | File path as `str` or `bytes`; called by `os.fspath(x)` |
| `__sizeof__(self)` | Size in bytes; used by `sys.getsizeof(x)` |

```pycon
>>> import copy, os
>>> class Doc:
...     def __fspath__(self): return '/tmp/doc.txt'
...     def __replace__(self, **kw): return 'changed'
>>> os.fspath(Doc()), copy.replace(Doc(), x=1)
('/tmp/doc.txt', 'changed')
```

**Watch out:** These names are conventions of library functions. Each library defines the exact rules.

<DocLink href="https://docs.python.org/3.15/reference/datamodel.html#specialnames" />
