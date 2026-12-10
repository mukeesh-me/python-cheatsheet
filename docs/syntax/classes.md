---
title: 'Classes'
---

# Classes

The `class` statement defines a new type, with its bases, attributes, methods, and class-creation options.

## Class statement (`class`) {#class}

Runs a block as a namespace, builds a class from it, and binds the class to a name.

| Form | Meaning |
|---|---|
| `class Name:` | Class that inherits from `object` |
| `class Name():` | Same as above (empty parentheses) |
| `class Name(Base):` | Class with one base class |
| `class Name(Base, metaclass=Meta):` | Class with an argument list (bases and keywords) |
| `class Name[T]:` | Generic class with type parameters |
| `@decorator⏎class Name:` | Decorated class (see the decorators page) |
| `class Name: ...` | One-line body |

```pycon
>>> class Point:
...     """A point in the plane."""
...     def __init__(self, x, y):
...         self.x, self.y = x, y
>>> p = Point(1, 2)
>>> p.x + p.y
3
>>> Point.__name__, type(p) is Point
('Point', True)
```

**Watch out:** The class body runs once, at definition time. Names that it binds become class attributes.

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#class" />

## Base classes (`class C(A, B)`) {#base-classes}

Lists the classes whose attributes the new class inherits. Python searches them in method resolution order.

| Form | Meaning |
|---|---|
| `class C(A):` | Single inheritance |
| `class C(A, B):` | Multiple inheritance (left to right) |
| `class C(*bases):` | Unpack a sequence of bases |
| `C.__bases__` | Tuple of direct bases |
| `C.__mro__` | Tuple of all classes in lookup order |
| `C.mro()` | Same order, as a list |
| `issubclass(C, A)` | Test for a subclass |

```pycon
>>> class A: pass
>>> class B(A): pass
>>> class C(B, A): pass
>>> [k.__name__ for k in C.__mro__]
['C', 'B', 'A', 'object']
>>> issubclass(C, A), C.__bases__ == (B, A)
(True, True)
```

```pycon
>>> class X: pass
>>> class Y(X): pass
>>> class Z(X, Y): pass
Traceback (most recent call last):
  ...
TypeError: Cannot create a consistent method resolution order (MRO) for bases X, Y
```

**Watch out:** A base class must come after its subclasses in the list. Otherwise Python cannot build a consistent order.

<DocLink href="https://docs.python.org/3.15/reference/datamodel.html#type.__mro__" />

## Class keyword arguments (`metaclass=`) {#class-keywords}

Keyword arguments in the class header select the metaclass and pass options to `__init_subclass__()`.

| Form | Meaning |
|---|---|
| `class C(metaclass=Meta):` | Build the class with `Meta` instead of `type` |
| `class C(Base, key=value):` | Pass `key` to `Base.__init_subclass__()` |
| `class C(Base, metaclass=Meta, key=value):` | Metaclass and options together |
| `Meta.__prepare__(name, bases, **kw)` | Metaclass hook that returns the class namespace |
| `type(name, bases, namespace)` | Build a class by a call |
| `type(C)` | The metaclass of `C` |

```pycon
>>> class Base:
...     def __init_subclass__(cls, tag=None, **kw):
...         super().__init_subclass__(**kw)
...         cls.tag = tag
>>> class Child(Base, tag='x'): pass
>>> Child.tag
'x'
>>> class Meta(type): pass
>>> class K(metaclass=Meta): pass
>>> type(K).__name__
'Meta'
```

```pycon
>>> D = type('D', (), {'v': 1})
>>> D.v, D.__name__
(1, 'D')
```

**Watch out:** A class inherits the metaclass of its bases. If the metaclasses conflict, Python raises `TypeError`.

<DocLink href="https://docs.python.org/3.15/reference/datamodel.html#metaclasses" />

## Class type parameters (`class C[T]`) {#type-parameters}

Declares type parameters for a generic class. The syntax needs no import of `typing`.

| Form | Meaning |
|---|---|
| `class C[T]:` | One unconstrained type parameter |
| `class C[T: int]:` | Bound |
| `class C[T: (int, str)]:` | Constraints |
| `class C[T = int]:` | Default type <SinceBadge v="3.13" /> |
| `class C[*Ts]:` | Type variable tuple |
| `class C[**P]:` | Parameter specification |
| `class C[T](Base[T]):` | Type parameter used in a base class |
| `C[int]` | Subscript the class to specialize it |

```pycon
>>> class Box[T]:
...     def __init__(self, item: T):
...         self.item = item
>>> Box.__type_params__
(T,)
>>> Box[int].__origin__ is Box
True
>>> Box('a').item
'a'
```

**Watch out:** Python does not check type arguments at run time. A type checker reads them. Full syntax is on the type hints page.

<SinceBadge v="3.12" />

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#generic-classes" />

## Class and instance attributes (`C.x`, `obj.x`) {#attributes}

Names bound in the class body belong to the class. Names bound on `self` belong to one instance.

| Form | Meaning |
|---|---|
| `x = 0` in the class body | Class attribute, shared by all instances |
| `self.x = 0` in a method | Instance attribute |
| `obj.x` | Look up the instance first, then the class and its bases |
| `obj.x = v` | Always sets an instance attribute |
| `C.x = v` | Sets a class attribute |
| `del obj.x` | Removes an instance attribute |
| `vars(obj)` | The instance dictionary |
| `x: int` in the class body | Annotation only, no attribute made |

```pycon
>>> class Counter:
...     step = 1
...     def __init__(self):
...         self.n = 0
>>> a, b = Counter(), Counter()
>>> a.step = 5
>>> a.step, b.step, Counter.step
(5, 1, 1)
>>> vars(a)
{'n': 0, 'step': 5}
```

**Watch out:** A mutable class attribute, such as a list, is shared by all instances. Make it in `__init__()` instead.

<DocLink href="https://docs.python.org/3.15/reference/datamodel.html#class-attrs-and-methods" />

## Methods: instance, class, static (`self`, `@classmethod`, `@staticmethod`) {#methods}

A function in a class body is a method. Decorators change which object Python passes as the first argument.

| Form | Meaning |
|---|---|
| `def m(self, ...):` | Instance method: receives the instance |
| `@classmethod⏎def m(cls, ...):` | Class method: receives the class |
| `@staticmethod⏎def m(...):` | Static method: receives nothing extra |
| `obj.m(a)` | Same as `C.m(obj, a)` for an instance method |
| `C.m(obj, a)` | Call through the class, pass the instance yourself |
| `obj.m` | Bound method object |
| `obj.m.__self__`, `obj.m.__func__` | Instance and plain function of a bound method |

```pycon
>>> class Temp:
...     def __init__(self, c): self.c = c
...     def f(self): return self.c * 9 / 5 + 32
...     @classmethod
...     def from_f(cls, f): return cls((f - 32) * 5 / 9)
...     @staticmethod
...     def valid(c): return c >= -273.15
>>> Temp(100).f(), Temp.from_f(212).c, Temp.valid(-300)
(212.0, 100.0, False)
```

```pycon
>>> class Dog:
...     def bark(self): return 'woof'
>>> d = Dog()
>>> d.bark.__self__ is d, Dog.bark(d)
(True, 'woof')
```

**Watch out:** The name `self` is a convention, not a keyword. A class method suits alternative constructors, because it works with subclasses.

<DocLink href="https://docs.python.org/3.15/reference/datamodel.html#instance-methods" />

## Initialization and creation (`__init__`, `__new__`) {#init-new}

`__new__()` creates the instance. `__init__()` then sets it up. Most classes define only `__init__()`.

| Form | Meaning |
|---|---|
| `def __init__(self, ...):` | Set up a new instance; must return `None` |
| `def __new__(cls, ...):` | Create and return the instance (a static method) |
| `super().__new__(cls)` | Allocate an instance in `__new__()` |
| `C(args)` | Calls `__new__()`, then `__init__()` if the result is an instance of `C` |
| `def __post_init__(self):` | Hook used by dataclasses, not part of the language |

```pycon
>>> class Shape:
...     def __new__(cls, *args):
...         print('new')
...         return super().__new__(cls)
...     def __init__(self, n):
...         print('init')
...         self.n = n
>>> s = Shape(3)
new
init
```

```pycon
>>> class Single:
...     _inst = None
...     def __new__(cls):
...         if cls._inst is None:
...             cls._inst = super().__new__(cls)
...         return cls._inst
>>> Single() is Single()
True
```

**Watch out:** If `__new__()` returns an object of another type, Python skips `__init__()`. Return `None` from `__init__()`, never a value.

<DocLink href="https://docs.python.org/3.15/reference/datamodel.html#object.__new__" />

## Parent access (`super()`) {#super}

Returns a proxy that finds attributes in the next class after the current one in method resolution order.

| Form | Meaning |
|---|---|
| `super().method(...)` | Zero-argument form, inside a method |
| `super().__init__(...)` | Run the parent initializer |
| `super(C, obj).method(...)` | Explicit form with class and instance |
| `super(C, cls).method(...)` | Explicit form with class and subclass |
| `super().__new__(cls)` | Create an instance from the parent |
| `super().attr` | Read an attribute from a parent class |

```pycon
>>> class Animal:
...     def speak(self): return 'sound'
>>> class Dog(Animal):
...     def speak(self): return super().speak() + ' woof'
>>> Dog().speak()
'sound woof'
```

```pycon
>>> class A:
...     def who(self): return ['A']
>>> class B(A):
...     def who(self): return ['B'] + super().who()
>>> class C(A):
...     def who(self): return ['C'] + super().who()
>>> class D(B, C):
...     def who(self): return ['D'] + super().who()
>>> D().who()
['D', 'B', 'C', 'A']
```

**Watch out:** `super()` follows the order of the instance's class, not only the parent of the current class. The zero-argument form works only inside a method.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#super" />

## Properties (`@property`) {#properties}

Turns a method into an attribute that runs code on read, write, or delete.

| Form | Meaning |
|---|---|
| `@property⏎def x(self):` | Getter: read-only attribute |
| `@x.setter⏎def x(self, v):` | Setter: runs on `obj.x = v` |
| `@x.deleter⏎def x(self):` | Deleter: runs on `del obj.x` |
| `x = property(fget, fset, fdel, doc)` | Call form |
| `C.x.fget`, `C.x.fset`, `C.x.fdel` | The accessor functions |
| `@functools.cached_property` | Compute once, store on the instance (link only) |

```pycon
>>> class Circle:
...     def __init__(self, r): self._r = r
...     @property
...     def r(self): return self._r
...     @r.setter
...     def r(self, v):
...         if v < 0: raise ValueError('negative')
...         self._r = v
>>> c = Circle(2)
>>> c.r = 5
>>> c.r
5
```

```pycon
>>> class Const:
...     @property
...     def pi(self): return 3.14
>>> Const().pi = 3
Traceback (most recent call last):
  ...
AttributeError: property 'pi' of 'Const' object has no setter
```

**Watch out:** The setter and deleter methods must use the same name as the property. A property works only on classes, not on instances.

<DocLink href="https://docs.python.org/3.15/builtins/functions.html#property" />

## Slots (`__slots__`) {#slots}

Fixes the set of instance attributes. Instances then have no per-instance dictionary and use less memory.

| Form | Meaning |
|---|---|
| `__slots__ = ('a', 'b')` | Only `a` and `b` can be instance attributes |
| `__slots__ = 'a'` | A single name |
| `__slots__ = ()` | No instance attributes |
| `__slots__ = ('a', '__dict__')` | Slots plus a normal dictionary |
| `__slots__ = ('a', '__weakref__')` | Allow weak references |
| `class C(Base):` with `__slots__` | Adds slots to those of the base |

```pycon
>>> class Pt:
...     __slots__ = ('x', 'y')
...     def __init__(self, x, y):
...         self.x, self.y = x, y
>>> p = Pt(1, 2)
>>> p.z = 3
Traceback (most recent call last):
  ...
AttributeError: 'Pt' object has no attribute 'z' and no __dict__ for setting new attributes
>>> hasattr(p, '__dict__')
False
```

**Watch out:** A subclass without `__slots__` gets a dictionary again. A class variable cannot use the same name as a slot.

<DocLink href="https://docs.python.org/3.15/reference/datamodel.html#slots" />

## Private name mangling (`__name`) {#name-mangling}

Inside a class, a name with two leading underscores and no two trailing ones gets a class prefix.

| Form | Meaning |
|---|---|
| `self.__x` in class `C` | Stored as `self._C__x` |
| `def __m(self):` in class `C` | Stored as `_C__m` |
| `__x__` | Not mangled (ends with two underscores) |
| `_x` | Single underscore: convention for internal use, not mangled |
| `obj._C__x` | Access a mangled name from outside |

```pycon
>>> class Account:
...     def __init__(self):
...         self.__balance = 10
>>> a = Account()
>>> vars(a)
{'_Account__balance': 10}
>>> a._Account__balance
10
>>> a.__balance
Traceback (most recent call last):
  ...
AttributeError: 'Account' object has no attribute '__balance'
```

**Watch out:** Mangling avoids name clashes in subclasses. It does not give real privacy.

<DocLink href="https://docs.python.org/3.15/reference/expressions.html#private-name-mangling" />

## Nested classes (`class` inside `class`) {#nested-classes}

A class defined in a class body becomes an attribute of the outer class. It does not see that scope.

| Form | Meaning |
|---|---|
| `class Outer:⏎    class Inner:` | Inner class, reached as `Outer.Inner` |
| `Outer.Inner()` | Make an instance of the inner class |
| `Inner.__qualname__` | Dotted path, `'Outer.Inner'` |
| `class Inner(Base):` in a method | Class local to one call |

```pycon
>>> class Outer:
...     x = 1
...     class Inner:
...         y = 2
>>> Outer.Inner.__qualname__
'Outer.Inner'
>>> Outer.Inner().y
2
>>> hasattr(Outer.Inner, 'x')
False
```

**Watch out:** Code in the inner class body cannot read names from the outer class body. An inner class does not know its outer instance.

<DocLink href="https://docs.python.org/3.15/reference/compound_stmts.html#class" />
