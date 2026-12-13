"""Runtime expansion of unpacked tuple type aliases.

CPython keeps ``*Alias`` as ``typing.Unpack[Alias]`` inside ``__args__``.
Runtime type-function implementations need to resolve fixed-length tuple
aliases, including parameterized aliases, into their element types so they
mirror the DTF evaluator.
"""

from __future__ import annotations

from typing import Any, TypeAliasType, Unpack, cast, get_args, get_origin

_MAX_ALIAS_DEPTH = 64


def unwrap_alias(value: Any) -> Any:
    """Resolve ``TypeAliasType`` and parameterized tuple aliases."""
    seen = 0
    while isinstance(value, TypeAliasType):
        value = value.__value__
        seen += 1
        if seen > _MAX_ALIAS_DEPTH:
            raise TypeError("type alias nesting is too deep")

    origin = get_origin(value)
    if isinstance(origin, TypeAliasType):
        params = getattr(origin, "__type_params__", ())
        args = get_args(value)
        if len(params) == len(args):
            mapping = dict(zip(params, args))
            return unwrap_alias(_substitute(origin.__value__, mapping))

    return value


def _substitute(value: Any, mapping: dict[Any, Any]) -> Any:
    try:
        if value in mapping:
            return mapping[value]
    except TypeError:
        pass

    origin = get_origin(value)
    if origin is None:
        return value

    args = get_args(value)
    if not args:
        return value

    new_args = tuple(
        _substitute(arg, mapping)
        if not isinstance(arg, list)
        else [_substitute(item, mapping) for item in cast(list[Any], arg)]
        for arg in args
    )

    if origin is Unpack:
        return Unpack[new_args[0]]

    try:
        if origin is tuple:
            return cast(Any, tuple)[new_args]
        if len(new_args) == 1:
            return origin[new_args[0]]
        return origin[new_args]
    except TypeError:
        return value


def tuple_items(args: Any) -> tuple[Any, ...]:
    """Return type arguments, expanding fixed-length ``Unpack`` entries."""
    raw = cast(tuple[Any, ...], args if isinstance(args, tuple) else (args,))
    items: list[Any] = []

    def add(item: Any) -> None:
        if get_origin(item) is not Unpack:
            items.append(item)
            return

        inner = get_args(item)
        if len(inner) != 1:
            items.append(item)
            return

        unpacked = unwrap_alias(inner[0])
        if get_origin(unpacked) is Unpack:
            add(unpacked)
            return
        if get_origin(unpacked) is not tuple:
            items.append(item)
            return

        inner_args = get_args(unpacked)
        if any(arg is Ellipsis for arg in inner_args):
            raise TypeError("cannot unpack an unbounded tuple type at runtime")

        for arg in inner_args:
            add(arg)

    for item in raw:
        add(item)

    return tuple(items)
