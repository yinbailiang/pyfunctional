"""Peano-encoded type-level arithmetic for pyright-dtf.

``ToPeano``/``ToInt`` cover literals 0..32. ``Add``, ``Sub``, ``Mul``,
``Dec``, ``Get`` and ``GetPeano`` are recursive and work within that range.
Raise ``PYRIGHT_DTF_TYPE_FUNCTION_STEP_LIMIT`` when tables/arithmetic grow.
"""

from __future__ import annotations

from typing import (
    TYPE_CHECKING,
    Any,
    Literal,
    TypeForm,
    cast,
    get_args,
    get_origin,
    overload,
)

from tuple_runtime import tuple_items, unwrap_alias

if TYPE_CHECKING:
    from typing_extensions import TypeFormTuple  # pyright: ignore[reportAttributeAccessIssue]

TABLE_SIZE = 32


class Zero: ...


class Succ[N]: ...


_unwrap = unwrap_alias
_items = tuple_items


def _to_int(value: Any) -> int:
    raw = _unwrap(value)
    if raw is Zero:
        return 0
    if get_origin(raw) is Succ:
        inner = get_args(raw)
        if len(inner) == 1:
            return 1 + _to_int(inner[0])
    raise TypeError(f"not a Peano value: {raw!r}")


def _from_int(value: int) -> Any:
    if value < 0:
        raise ValueError("Peano values represent non-negative integers")
    return Zero if value == 0 else Succ[_from_int(value - 1)]


def _literal_int(value: Any) -> int:
    raw = _unwrap(value)
    if isinstance(raw, int):
        return raw
    args = get_args(raw)
    if len(args) == 1 and isinstance(args[0], int):
        return args[0]
    raise TypeError(f"not an integer literal: {raw!r}")


class ToPeano:
    """Convert ``Literal[n]`` to Peano; finite table 0..TABLE_SIZE."""

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Literal[0]]) -> TypeForm[Zero]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Literal[1]]) -> TypeForm[Succ[Zero]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Literal[2]]) -> TypeForm[Succ[Succ[Zero]]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Literal[3]]) -> TypeForm[Succ[Succ[Succ[Zero]]]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Literal[4]]) -> TypeForm[Succ[Succ[Succ[Succ[Zero]]]]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Literal[5]]) -> TypeForm[Succ[Succ[Succ[Succ[Succ[Zero]]]]]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Literal[6]]) -> TypeForm[Succ[Succ[Succ[Succ[Succ[Succ[Zero]]]]]]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Literal[7]]) -> TypeForm[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Zero]]]]]]]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Literal[8]]) -> TypeForm[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Zero]]]]]]]]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Literal[9]]) -> TypeForm[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Zero]]]]]]]]]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Literal[10]]) -> TypeForm[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Zero]]]]]]]]]]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Literal[11]]) -> TypeForm[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Zero]]]]]]]]]]]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Literal[12]]) -> TypeForm[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Zero]]]]]]]]]]]]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Literal[13]]) -> TypeForm[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Zero]]]]]]]]]]]]]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Literal[14]]) -> TypeForm[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Zero]]]]]]]]]]]]]]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Literal[15]]) -> TypeForm[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Zero]]]]]]]]]]]]]]]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Literal[16]]) -> TypeForm[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Zero]]]]]]]]]]]]]]]]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Literal[17]]) -> TypeForm[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Zero]]]]]]]]]]]]]]]]]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Literal[18]]) -> TypeForm[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Zero]]]]]]]]]]]]]]]]]]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Literal[19]]) -> TypeForm[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Zero]]]]]]]]]]]]]]]]]]]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Literal[20]]) -> TypeForm[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Zero]]]]]]]]]]]]]]]]]]]]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Literal[21]]) -> TypeForm[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Zero]]]]]]]]]]]]]]]]]]]]]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Literal[22]]) -> TypeForm[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Zero]]]]]]]]]]]]]]]]]]]]]]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Literal[23]]) -> TypeForm[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Zero]]]]]]]]]]]]]]]]]]]]]]]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Literal[24]]) -> TypeForm[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Zero]]]]]]]]]]]]]]]]]]]]]]]]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Literal[25]]) -> TypeForm[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Zero]]]]]]]]]]]]]]]]]]]]]]]]]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Literal[26]]) -> TypeForm[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Zero]]]]]]]]]]]]]]]]]]]]]]]]]]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Literal[27]]) -> TypeForm[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Zero]]]]]]]]]]]]]]]]]]]]]]]]]]]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Literal[28]]) -> TypeForm[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Zero]]]]]]]]]]]]]]]]]]]]]]]]]]]]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Literal[29]]) -> TypeForm[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Zero]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Literal[30]]) -> TypeForm[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Zero]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Literal[31]]) -> TypeForm[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Zero]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Literal[32]]) -> TypeForm[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Zero]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]: ...

    @classmethod
    def __class_getitem__(cls, args: Any) -> Any:
        return _from_int(_literal_int(args))


class ToInt:
    """Convert Peano to ``Literal[n]``; finite table 0..TABLE_SIZE."""

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Zero]) -> TypeForm[Literal[0]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Succ[Zero]]) -> TypeForm[Literal[1]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Succ[Succ[Zero]]]) -> TypeForm[Literal[2]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Succ[Succ[Succ[Zero]]]]) -> TypeForm[Literal[3]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Succ[Succ[Succ[Succ[Zero]]]]]) -> TypeForm[Literal[4]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Succ[Succ[Succ[Succ[Succ[Zero]]]]]]) -> TypeForm[Literal[5]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Succ[Succ[Succ[Succ[Succ[Succ[Zero]]]]]]]) -> TypeForm[Literal[6]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Zero]]]]]]]]) -> TypeForm[Literal[7]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Zero]]]]]]]]]) -> TypeForm[Literal[8]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Zero]]]]]]]]]]) -> TypeForm[Literal[9]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Zero]]]]]]]]]]]) -> TypeForm[Literal[10]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Zero]]]]]]]]]]]]) -> TypeForm[Literal[11]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Zero]]]]]]]]]]]]]) -> TypeForm[Literal[12]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Zero]]]]]]]]]]]]]]) -> TypeForm[Literal[13]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Zero]]]]]]]]]]]]]]]) -> TypeForm[Literal[14]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Zero]]]]]]]]]]]]]]]]) -> TypeForm[Literal[15]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Zero]]]]]]]]]]]]]]]]]) -> TypeForm[Literal[16]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Zero]]]]]]]]]]]]]]]]]]) -> TypeForm[Literal[17]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Zero]]]]]]]]]]]]]]]]]]]) -> TypeForm[Literal[18]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Zero]]]]]]]]]]]]]]]]]]]]) -> TypeForm[Literal[19]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Zero]]]]]]]]]]]]]]]]]]]]]) -> TypeForm[Literal[20]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Zero]]]]]]]]]]]]]]]]]]]]]]) -> TypeForm[Literal[21]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Zero]]]]]]]]]]]]]]]]]]]]]]]) -> TypeForm[Literal[22]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Zero]]]]]]]]]]]]]]]]]]]]]]]]) -> TypeForm[Literal[23]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Zero]]]]]]]]]]]]]]]]]]]]]]]]]) -> TypeForm[Literal[24]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Zero]]]]]]]]]]]]]]]]]]]]]]]]]]) -> TypeForm[Literal[25]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Zero]]]]]]]]]]]]]]]]]]]]]]]]]]]) -> TypeForm[Literal[26]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Zero]]]]]]]]]]]]]]]]]]]]]]]]]]]]) -> TypeForm[Literal[27]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Zero]]]]]]]]]]]]]]]]]]]]]]]]]]]]]) -> TypeForm[Literal[28]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Zero]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]) -> TypeForm[Literal[29]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Zero]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]) -> TypeForm[Literal[30]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Zero]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]) -> TypeForm[Literal[31]]: ...

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Succ[Zero]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]) -> TypeForm[Literal[32]]: ...

    @classmethod
    def __class_getitem__(cls, args: Any) -> Any:
        return cast(Any, Literal)[_to_int(args)]


class Add:
    @overload
    @classmethod
    def __class_getitem__[N](cls, args: TypeFormTuple[Zero, N]) -> TypeForm[N]: ...

    @overload
    @classmethod
    def __class_getitem__[N, M](
        cls, args: TypeFormTuple[Succ[N], M]
    ) -> TypeForm[Succ[Add[N, M]]]: ...

    @classmethod
    def __class_getitem__(cls, args: Any) -> Any:
        left, right = _items(args)
        return _from_int(_to_int(left) + _to_int(right))


class Sub:
    """Saturating subtraction: ``Sub[Zero, M]`` is ``Zero``."""

    @overload
    @classmethod
    def __class_getitem__[M](cls, args: TypeFormTuple[Zero, M]) -> TypeForm[Zero]: ...

    @overload
    @classmethod
    def __class_getitem__[N](
        cls, args: TypeFormTuple[Succ[N], Zero]
    ) -> TypeForm[Succ[N]]: ...

    @overload
    @classmethod
    def __class_getitem__[N, M](
        cls, args: TypeFormTuple[Succ[N], Succ[M]]
    ) -> TypeForm[Sub[N, M]]: ...

    @classmethod
    def __class_getitem__(cls, args: Any) -> Any:
        left, right = _items(args)
        return _from_int(max(0, _to_int(left) - _to_int(right)))


class Mul:
    @overload
    @classmethod
    def __class_getitem__[M](cls, args: TypeFormTuple[Zero, M]) -> TypeForm[Zero]: ...

    @overload
    @classmethod
    def __class_getitem__[N, M](
        cls, args: TypeFormTuple[Succ[N], M]
    ) -> TypeForm[Add[M, Mul[N, M]]]: ...

    @classmethod
    def __class_getitem__(cls, args: Any) -> Any:
        left, right = _items(args)
        return _from_int(_to_int(left) * _to_int(right))


class Dec:
    """Decrement a literal through Peano arithmetic."""

    @overload
    @classmethod
    def __class_getitem__[I](
        cls, args: TypeForm[I]
    ) -> TypeForm[ToInt[Sub[ToPeano[I], Succ[Zero]]]]: ...

    @classmethod
    def __class_getitem__(cls, args: Any) -> Any:
        return cast(Any, Literal)[max(0, _literal_int(args) - 1)]


class Get:
    """Index a type tuple; ``I`` is a ``Literal`` covered by ``ToPeano``."""

    @overload
    @classmethod
    def __class_getitem__[T, *Rest](
        cls, args: TypeFormTuple[Literal[0], T, *Rest]
    ) -> TypeForm[T]: ...

    @overload
    @classmethod
    def __class_getitem__[I, T, *Rest](
        cls, args: TypeFormTuple[I, T, *Rest]
    ) -> TypeForm[Get[Dec[I], *Rest]]: ...

    @classmethod
    def __class_getitem__(cls, args: Any) -> Any:
        items = _items(args)
        index = _literal_int(items[0])
        try:
            return items[index + 1]
        except IndexError as exc:
            raise IndexError(
                f"Get index {index} out of range for {len(items) - 1} type(s)"
            ) from exc


class GetPeano:
    """Index a type tuple with a Peano number; no Literal table needed."""

    @overload
    @classmethod
    def __class_getitem__[T, *Rest](
        cls, args: TypeFormTuple[Zero, T, *Rest]
    ) -> TypeForm[T]: ...

    @overload
    @classmethod
    def __class_getitem__[N, T, *Rest](
        cls, args: TypeFormTuple[Succ[N], T, *Rest]
    ) -> TypeForm[GetPeano[N, *Rest]]: ...

    @classmethod
    def __class_getitem__(cls, args: Any) -> Any:
        items = _items(args)
        return items[_to_int(items[0]) + 1]


class Set:
    """Return a new tuple type with one element replaced."""

    @overload
    @classmethod
    def __class_getitem__[V, T, *Rest](
        cls, args: TypeFormTuple[Literal[0], V, T, *Rest]
    ) -> TypeForm[tuple[V, *Rest]]: ...

    @overload
    @classmethod
    def __class_getitem__[I, V, T, *Rest](
        cls, args: TypeFormTuple[I, V, T, *Rest]
    ) -> TypeForm[tuple[T, *Set[Dec[I], V, *Rest]]]: ...

    @classmethod
    def __class_getitem__(cls, args: Any) -> Any:
        items = _items(args)
        index = _literal_int(items[0])
        values = list(items[2:])
        if not 0 <= index < len(values):
            raise IndexError(
                f"Set index {index} out of range for {len(values)} type(s)"
            )
        values[index] = items[1]
        return cast(Any, tuple)[tuple(values)]


class SetPeano:
    """Like ``Set`` but the index is a Peano number."""

    @overload
    @classmethod
    def __class_getitem__[V, T, *Rest](
        cls, args: TypeFormTuple[Zero, V, T, *Rest]
    ) -> TypeForm[tuple[V, *Rest]]: ...

    @overload
    @classmethod
    def __class_getitem__[N, V, T, *Rest](
        cls, args: TypeFormTuple[Succ[N], V, T, *Rest]
    ) -> TypeForm[tuple[T, *SetPeano[N, V, *Rest]]]: ...

    @classmethod
    def __class_getitem__(cls, args: Any) -> Any:
        items = _items(args)
        index = _to_int(items[0])
        values = list(items[2:])
        if not 0 <= index < len(values):
            raise IndexError(
                f"SetPeano index {index} out of range for {len(values)} type(s)"
            )
        values[index] = items[1]
        return cast(Any, tuple)[tuple(values)]


class SizeOf:
    """Count type arguments and return a Peano number."""

    @overload
    @classmethod
    def __class_getitem__[Last](
        cls, args: TypeFormTuple[Last]
    ) -> TypeForm[Succ[Zero]]: ...

    @overload
    @classmethod
    def __class_getitem__[First, Second, *Rest](
        cls, args: TypeFormTuple[First, Second, *Rest]
    ) -> TypeForm[Succ[SizeOf[Second, *Rest]]]: ...

    @classmethod
    def __class_getitem__(cls, args: Any) -> Any:
        return _from_int(len(_items(args)))


class Tail:
    """Drop the first element and return the remaining tuple type."""

    @overload
    @classmethod
    def __class_getitem__[T, *Rest](
        cls, args: TypeFormTuple[T, *Rest]
    ) -> TypeForm[tuple[*Rest]]: ...

    @classmethod
    def __class_getitem__(cls, args: Any) -> Any:
        return cast(Any, tuple)[tuple(_items(args)[1:])]


class Push:
    """Append one element and return a new tuple type."""

    @overload
    @classmethod
    def __class_getitem__[V](cls, args: TypeFormTuple[V]) -> TypeForm[tuple[V]]: ...

    @overload
    @classmethod
    def __class_getitem__[First, *Rest, V](
        cls, args: TypeFormTuple[First, *Rest, V]
    ) -> TypeForm[tuple[First, *Push[*Rest, V]]]: ...

    @classmethod
    def __class_getitem__(cls, args: Any) -> Any:
        return cast(Any, tuple)[tuple(_items(args))]


class Pop:
    """Drop the last element and return the remaining tuple type."""

    @overload
    @classmethod
    def __class_getitem__[T](cls, args: TypeFormTuple[T]) -> TypeForm[tuple[()]]: ...

    @overload
    @classmethod
    def __class_getitem__[First, Second, *Rest](
        cls, args: TypeFormTuple[First, Second, *Rest]
    ) -> TypeForm[tuple[First, *Pop[Second, *Rest]]]: ...

    @classmethod
    def __class_getitem__(cls, args: Any) -> Any:
        return cast(Any, tuple)[tuple(_items(args)[:-1])]


class Last:
    """Return the last element."""

    @overload
    @classmethod
    def __class_getitem__[T](cls, args: TypeFormTuple[T]) -> TypeForm[T]: ...

    @overload
    @classmethod
    def __class_getitem__[First, Second, *Rest](
        cls, args: TypeFormTuple[First, Second, *Rest]
    ) -> TypeForm[Last[Second, *Rest]]: ...

    @classmethod
    def __class_getitem__(cls, args: Any) -> Any:
        return _items(args)[-1]


class Delete:
    """Delete the element at a Literal index."""

    @overload
    @classmethod
    def __class_getitem__[T, *Rest](
        cls, args: TypeFormTuple[Literal[0], T, *Rest]
    ) -> TypeForm[tuple[*Rest]]: ...

    @overload
    @classmethod
    def __class_getitem__[I, T, *Rest](
        cls, args: TypeFormTuple[I, T, *Rest]
    ) -> TypeForm[tuple[T, *Delete[Dec[I], *Rest]]]: ...

    @classmethod
    def __class_getitem__(cls, args: Any) -> Any:
        items = _items(args)
        index = _literal_int(items[0])
        values = list(items[1:])
        if not 0 <= index < len(values):
            raise IndexError(
                f"Delete index {index} out of range for {len(values)} type(s)"
            )
        del values[index]
        return cast(Any, tuple)[tuple(values)]


class DeletePeano:
    """Delete the element at a Peano index."""

    @overload
    @classmethod
    def __class_getitem__[T, *Rest](
        cls, args: TypeFormTuple[Zero, T, *Rest]
    ) -> TypeForm[tuple[*Rest]]: ...

    @overload
    @classmethod
    def __class_getitem__[N, T, *Rest](
        cls, args: TypeFormTuple[Succ[N], T, *Rest]
    ) -> TypeForm[tuple[T, *DeletePeano[N, *Rest]]]: ...

    @classmethod
    def __class_getitem__(cls, args: Any) -> Any:
        items = _items(args)
        index = _to_int(items[0])
        values = list(items[1:])
        if not 0 <= index < len(values):
            raise IndexError(
                f"DeletePeano index {index} out of range for {len(values)} type(s)"
            )
        del values[index]
        return cast(Any, tuple)[tuple(values)]


class Insert:
    """Insert a value before the element at a Literal index."""

    @overload
    @classmethod
    def __class_getitem__[V, *Rest](
        cls, args: TypeFormTuple[Literal[0], V, *Rest]
    ) -> TypeForm[tuple[V, *Rest]]: ...

    @overload
    @classmethod
    def __class_getitem__[I, V, T, *Rest](
        cls, args: TypeFormTuple[I, V, T, *Rest]
    ) -> TypeForm[tuple[T, *Insert[Dec[I], V, *Rest]]]: ...

    @classmethod
    def __class_getitem__(cls, args: Any) -> Any:
        items = _items(args)
        index = _literal_int(items[0])
        values = list(items[2:])
        if not 0 <= index <= len(values):
            raise IndexError(
                f"Insert index {index} out of range for {len(values)} type(s)"
            )
        values.insert(index, items[1])
        return cast(Any, tuple)[tuple(values)]


class InsertPeano:
    """Insert a value before the element at a Peano index."""

    @overload
    @classmethod
    def __class_getitem__[V, *Rest](
        cls, args: TypeFormTuple[Zero, V, *Rest]
    ) -> TypeForm[tuple[V, *Rest]]: ...

    @overload
    @classmethod
    def __class_getitem__[N, V, T, *Rest](
        cls, args: TypeFormTuple[Succ[N], V, T, *Rest]
    ) -> TypeForm[tuple[T, *InsertPeano[N, V, *Rest]]]: ...

    @classmethod
    def __class_getitem__(cls, args: Any) -> Any:
        items = _items(args)
        index = _to_int(items[0])
        values = list(items[2:])
        if not 0 <= index <= len(values):
            raise IndexError(
                f"InsertPeano index {index} out of range for {len(values)} type(s)"
            )
        values.insert(index, items[1])
        return cast(Any, tuple)[tuple(values)]
