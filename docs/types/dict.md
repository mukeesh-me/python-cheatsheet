---
title: 'dict'
---

# dict

A `dict` maps unique, hashable keys to values. It keeps insertion order. The rows for `dict.name` also cover `frozendict.name`. Both types have `copy`, `fromkeys`, `get`, `items`, `keys`, and `values`. A `frozendict` has no method that changes it.

## Read items (`dict.get()`, `dict.setdefault()`) {#read}

Looks up a key without a `KeyError`. `setdefault()` also stores the default when the key is missing.

| Form | Meaning |
|---|---|
| `dict.get(key, default=None, /)` | Value for `key`, or `default` when the key is missing; never changes the dict |
| `dict.setdefault(key, default=None, /)` | Value for `key`; if missing, store `default` first and return it |
| `d[key]` | Value for `key`; raises `KeyError` when missing |

```pycon
>>> d = {'a': 1}
>>> d.get('a'), d.get('z'), d.get('z', 0)
(1, None, 0)
>>> d.setdefault('b', []).append(1)
>>> d
{'a': 1, 'b': [1]}
>>> d['z']
Traceback (most recent call last):
  ...
KeyError: 'z'
```

**Watch out:** `setdefault()` and `get()` evaluate the default argument every time, even when the key exists.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#dict.get" />

## Change and remove (`dict.update()`, `dict.pop()`, `dict.popitem()`, `dict.clear()`) {#change}

Methods that change a dict in place. Only `pop()` and `popitem()` return a value.

| Form | Meaning |
|---|---|
| `dict.update(other=(), /, **kwds)` | Add or replace pairs from a mapping or an iterable of pairs, then from keyword arguments |
| `dict.pop(key, default=<missing>, /)` | Remove `key` and return its value; with `default`, a missing key returns `default` |
| `dict.popitem()` | Remove and return the last inserted pair as a tuple (LIFO order) |
| `dict.clear()` | Remove all pairs |
| `d[key] = value`, `del d[key]` | Set or delete one pair; `del` raises `KeyError` when the key is missing |

```pycon
>>> d = {'a': 1}
>>> d.update({'b': 2}, c=3)
>>> d.update([('d', 4)])
>>> d
{'a': 1, 'b': 2, 'c': 3, 'd': 4}
>>> d.pop('a'), d.pop('zz', None), d.popitem()
(1, None, ('d', 4))
>>> d.clear(); d
{}
```

**Watch out:** `d.pop('zz')` without a default raises `KeyError`. `popitem()` on an empty dict raises `KeyError` too.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#dict.update" />

## Copy and build (`dict.copy()`, `dict.fromkeys()`) {#copy-build}

Makes a shallow copy, or builds a new dict from a list of keys.

| Form | Meaning |
|---|---|
| `dict.copy()` | New dict with the same keys and the same value objects (shallow copy) |
| `dict.fromkeys(iterable, value=None, /)` | Class method: new dict with each item of `iterable` as a key, all set to `value` |

```pycon
>>> dict.fromkeys('abc', 0)
{'a': 0, 'b': 0, 'c': 0}
>>> shared = dict.fromkeys([1, 2], [])
>>> shared[1].append('x')
>>> shared
{1: ['x'], 2: ['x']}
>>> d = {'k': [1]}; c = d.copy(); c['k'].append(2); d
{'k': [1, 2]}
```

**Watch out:** `fromkeys()` stores the same `value` object under every key. Use a dict comprehension for a new list per key.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#dict.fromkeys" />

## Views (`dict.keys()`, `dict.values()`, `dict.items()`) {#views}

Methods that return a live view of the dict. The view shows later changes to the dict.

| Form | Meaning |
|---|---|
| `dict.keys()` | View of the keys; supports `in`, `len()`, iteration, and set operations |
| `dict.values()` | View of the values; supports `in`, `len()`, and iteration |
| `dict.items()` | View of `(key, value)` pairs; supports set operations when the values are hashable |
| `keys_view & other`, `\|`, `-`, `^` | Set operations with any iterable; the result is a `set` |
| `keys_view.isdisjoint(other)` | True when the view and the iterable share no item |
| `view.mapping` | Read-only proxy of the dict behind the view |

```pycon
>>> d = {1: 'a', 2: 'b'}
>>> ks = d.keys()
>>> d[3] = 'c'
>>> ks, list(d.values())
(dict_keys([1, 2, 3]), ['a', 'b', 'c'])
>>> ks & {2, 3, 9}, sorted(ks - {1})
({2, 3}, [2, 3])
>>> d.items() & {(1, 'a'), (5, 'z')}
{(1, 'a')}
```

**Watch out:** Changing the dict size while you loop over it raises `RuntimeError`. Loop over `list(d)` when you need to add or delete keys.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#dict-views" />

## Order rules (insertion order, `reversed()`) {#order}

A dict keeps keys in the order of first insertion. Equality ignores order.

| Form | Meaning |
|---|---|
| Insertion order | Iteration, `keys()`, `values()`, and `items()` follow the order of first insertion; guaranteed by the language |
| Update of an existing key | Keeps the original position |
| Delete, then insert again | The key moves to the end |
| `reversed(d)`, `reversed(d.values())`, `reversed(d.items())` | Iterate in reverse insertion order <SinceBadge v="3.8" /> |
| `d1 == d2` | Same pairs, any order; `list(d1) == list(d2)` also tests order |

```pycon
>>> d = {'a': 1, 'b': 2}
>>> d['a'] = 9; del d['b']; d['b'] = 0
>>> d
{'a': 9, 'b': 0}
>>> list(reversed(d.items()))
[('b', 0), ('a', 9)]
>>> {'x': 1, 'y': 2} == {'y': 2, 'x': 1}
True
```

**Watch out:** Order is guaranteed since Python 3.7. Before 3.7 it was a CPython detail.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#dict" />

## Merge operators (`|`, `|=`, dict merge) {#merge}

Combines two dicts. For a key in both, the right-hand value wins.

| Form | Meaning |
|---|---|
| `d1 \| d2` | New dict with the pairs of `d1`, then the pairs of `d2`; both operands must be mappings |
| `d1 \|= other` | Update `d1` in place; `other` can be a mapping or an iterable of pairs |
| `{**d1, **d2}` | Same result as `d1 \| d2`; see [unpacking in displays](/syntax/comprehensions#display-unpacking) |

```pycon
>>> defaults = {'a': 1, 'b': 2}
>>> defaults | {'b': 20, 'c': 30}
{'a': 1, 'b': 20, 'c': 30}
>>> defaults |= [('d', 4)]
>>> defaults
{'a': 1, 'b': 2, 'd': 4}
>>> {} | [('d', 4)]
Traceback (most recent call last):
  ...
TypeError: unsupported operand type(s) for |: 'dict' and 'list'
```

**Watch out:** The merge is shallow: values are shared, not copied. The operator `|` needs two mappings. `|=` is more lenient.

<SinceBadge v="3.9" />

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#typesmapping" />

## Common operations (`len()`, `in`, `d[key]`, `del`) {#operations}

Operators and built-in functions for every dict. Keys must be hashable.

| Form | Meaning |
|---|---|
| `len(d)` | Number of pairs |
| `key in d`, `key not in d` | Key test; O(1) on average |
| `iter(d)`, `list(d)` | Iterate over the keys |
| `d[key]`, `d[key] = v`, `del d[key]` | Get, set, delete; O(1) on average (CPython detail) |
| `dict(mapping)`, `dict(iterable)`, `dict(**kw)` | Constructors; see [constructors](/builtins/constructors) |
| `d1 == d2` | Equal when the pairs are equal |

```pycon
>>> d = dict([('a', 1)], b=2)
>>> len(d), 'a' in d, 1 in d, list(d)
(2, True, False, ['a', 'b'])
>>> {[1]: 2}
Traceback (most recent call last):
  ...
TypeError: cannot use 'list' as a dict key (unhashable type: 'list')
```

**Watch out:** Equal numbers are the same key: `{1: 'a'}[1.0]` returns `'a'`, and `True` equals `1`.

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#typesmapping" />

## frozendict (`frozendict()`, immutable dict) {#frozendict}

An immutable mapping (PEP 814), hashable when all values are hashable. It is not a subclass of `dict`.

| Form | Meaning |
|---|---|
| `frozendict()` | Empty frozendict |
| `frozendict(mapping)`, `frozendict(iterable)` | From a mapping or an iterable of pairs |
| `frozendict(mapping, **kw)`, `frozendict(**kw)` | Same, with keyword arguments added |
| `hash(fd)` | Works when every value is hashable; equal frozendicts have equal hashes, in any key order |
| `fd == d` | Equal to a `dict` with the same pairs, in both directions |
| `fd1 \| other` | New frozendict; the result type follows the left operand |
| `fd \|= other` | Builds a new frozendict and rebinds the name; the original stays the same |
| `fd.copy()` | Returns the same object, because it cannot change |
| `frozendict.fromkeys(iterable, value=None, /)` | Class method; returns a frozendict |

```pycon
>>> fd = frozendict(a=1, b=2)
>>> fd == {'a': 1, 'b': 2}, {'b': 2, 'a': 1} == fd
(True, True)
>>> type(fd | {'c': 3}).__name__, type({'c': 3} | fd).__name__
('frozendict', 'dict')
>>> g = fd; g |= {'c': 3}
>>> fd, g
(frozendict({'a': 1, 'b': 2}), frozendict({'a': 1, 'b': 2, 'c': 3}))
```

```pycon
>>> fd = frozendict(a=1)
>>> fd.copy() is fd, {fd: 'key'}[fd]
(True, 'key')
>>> fd['z'] = 0
Traceback (most recent call last):
  ...
TypeError: 'frozendict' object does not support item assignment
```

**Watch out:** `hash(frozendict(a=[]))` raises `TypeError`, because a list value is not hashable. A frozendict has no `update()`, `pop()`, `popitem()`, `setdefault()`, or `clear()`.

<SinceBadge v="3.15" />

<DocLink href="https://docs.python.org/3.15/builtins/stdtypes.html#frozendict" />
