# pyfunctional

Examples for **declarative type functions (DTF)**: Python type expressions
evaluated from `TypeForm`-returning `__class_getitem__` signatures.

This is an experimental playground, not a PyPI library. It is meant to be read
alongside the proposal and the Pyright prototype:

- Proposal: <https://github.com/yinbailiang/declarative-type-functions>
- Pyright implementation: <https://github.com/yinbailiang/pyright-dtf>
- Python wrapper: <https://github.com/yinbailiang/pyright-dtf-python>

The examples target Python 3.15 and the `pyright-dtf` preview build
(`1.1.415.post5` at the time of writing).

## What is here

- `runtime_types.py` — type-level building blocks:
  - `TypeEq` (repeated pattern variables)
  - `MakeIndexSquence` / `Indexed` / `IMap` / `Enumerate`
  - `Select` (nested structural matching over an index tuple)
  - `ToList`, `Foreach`, `Fold`, `Curry`, `Parse`
- `peano.py` — generated Peano numerals and tuple operations:
  `Get`, `Set`, `Delete`, `Insert`, `SizeOf`, `Tail`, `Push`, `Pop`, `Last`
- `tuple_runtime.py` — runtime expansion of `Unpack` and parameterized tuple
  aliases, used by the runtime implementations of the type functions
- `generate_peano.py` — generator for the Peano tables

## Examples

```python
from typing import Literal

from peano import SizeOf
from runtime_types import A, B, C, MakeIndexSquence, Select, Some, TypeEq

type Picked = Select[tuple[Literal[2], Literal[0]], *Some]
# tuple[C, A]

type Indexes = MakeIndexSquence[SizeOf[A, B, C]]
# tuple[Literal[0], Literal[1], Literal[2]]

type IsA = TypeEq[A, A]
# Literal[True]
```

`Select` demonstrates the structural matching rules:

- `tuple[Literal[2], Literal[0]]` is matched against `tuple[I, *Idx]`
- the remaining arguments are captured by `*Values`
- the payload repeatedly applies `Get`, then terminates on `tuple[()]`

## Setup

Requires Python 3.15 and [uv](https://docs.astral.sh/uv/):

```bash
uv sync
uv run pyright-dtf
```

`uv run pyright-dtf` uses the preview compiler from the development dependency
group. The VS Code task `pyright-dtf: check` runs the same check.

## Notes

These examples are non-normative. They intentionally exercise matching,
recursion, variadic packs, and runtime/static alignment; the proposal defines
the rules, while `pyright-dtf` is the current reference implementation.

Pylance integration is experimental: when using the external-diagnostics
bridge, reload the window after upgrading `pyright-dtf`.

