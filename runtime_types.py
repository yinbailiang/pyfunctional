from __future__ import annotations

import inspect
from collections.abc import Callable
from io import TextIOWrapper
from typing import (
    TYPE_CHECKING,
    Any,
    Literal,
    Never,
    Protocol,
    TypeForm,
    Unpack,
    cast,
    dataclass_transform,
    get_args,
    get_origin,
    overload,
    reveal_type,
    runtime_checkable,
)
lazy import peano

from tuple_runtime import tuple_items as _items, unwrap_alias

if TYPE_CHECKING:
    # DTF special form: understood by pyright-dtf, not present in CPython typing
    # (it is gated to Python 3.16 in the bundled typing stubs).
    from typing_extensions import TypeFormTuple  # pyright: ignore[reportAttributeAccessIssue]


@runtime_checkable
class Functional[**ArgsType, ReturnType](Protocol):
    def __call__(
        self, *args: ArgsType.args, **kwargs: ArgsType.kwargs
    ) -> ReturnType: ...


class ConnectFunctional:
    @classmethod
    def __class_getitem__[**P, Ret1, Ret2](
        cls, args: TypeFormTuple[Callable[P, Ret1], Callable[[Ret1], Ret2]]
    ) -> TypeForm[Callable[P, Ret2]]:
        return TypeForm(Callable[P, Ret2])


def sum(l: list[int]) -> int:
    if not l:
        return 0
    r = 0
    for i in l:
        r = r + i
    return r


def double(v: int) -> int:
    return v * 2


def connect[T1: Callable[..., Any], T2: Callable[..., Any]](
    f: T1, g: T2
) -> ConnectFunctional[T1, T2]:
    def _impl(*args: Any, **kwargs: Any):
        return g(f(*args, **kwargs))

    return cast(ConnectFunctional[T1, T2], _impl)


a = connect(sum, double)


reveal_type(a)


class TypeFunction(Protocol):
    """A documentation convention, **not** part of the standard.

    Any object whose ``__class_getitem__`` returns ``TypeForm`` can act as the
    bound of an applied type variable; checkers recognise that structure, not
    this name.
    """

    @classmethod
    def __class_getitem__(cls, args: Any) -> TypeForm[Any]: ...


class ToList:
    @classmethod
    def __class_getitem__[T](cls, args: TypeForm[T]) -> TypeForm[list[T]]:
        items = _items(args)
        if len(items) != 1:
            raise TypeError(f"ToList expects one type argument, got {len(items)}")
        return cast(Any, list[items[0]])


class ToUnion:
    @classmethod
    def __class_getitem__[T1, T2](
        cls, args: TypeFormTuple[T1, T2]
    ) -> TypeForm[T1 | T2]:
        t1, t2 = cast(tuple[Any, Any], _items(args))
        return t1 | t2


class Foreach:
    @overload
    @classmethod
    def __class_getitem__[Func: TypeFunction, First, *Rest](
        cls, args: TypeFormTuple[Func, First, *Rest]
    ) -> TypeForm[tuple[Func[First], *Foreach[Func, *Rest]]]: ...  # type: ignore[valid-type]

    @overload
    @classmethod
    def __class_getitem__[Func: TypeFunction](
        cls, args: TypeForm[Func]
    ) -> TypeForm[tuple[()]]: ...

    @classmethod
    def __class_getitem__(cls, args: Any) -> Any:
        func, *types = _items(args)
        if not types:
            return tuple[()]
        forms = tuple(func[item] for item in types)
        return cast(Any, tuple[forms])


type Lists[*Ts] = Foreach[ToList, *Ts]

class Fold:
    @overload
    @classmethod
    def __class_getitem__[Func: TypeFunction, First, Second, *Rest](
        cls, args: TypeFormTuple[Func, First, Second, *Rest]
    ) -> TypeForm[Fold[Func, Func[First, Second], *Rest]]: ...

    @overload
    @classmethod
    def __class_getitem__[Func: TypeFunction, Last](
        cls, args: TypeFormTuple[Func, Last]
    ) -> TypeForm[Last]: ...

    @overload
    @classmethod
    def __class_getitem__[Func: TypeFunction](
        cls, args: TypeForm[Func]
    ) -> TypeForm[Never]: ...

    @classmethod
    def __class_getitem__(cls, args: Any) -> Any:
        func, *types = _items(args)
        if not types:
            return Never
        acc: Any = types[0]
        for item in types[1:]:
            acc = func[acc, item]
        return acc


type Unions[*Ts] = Fold[ToUnion, *Ts]

class Drop:

    @classmethod
    def __class_getitem__[T](cls, args: TypeForm[T]) -> TypeForm[None]:
        return TypeForm(None)

def _build_curried_callable(params: list[Any], ret: Any) -> Any:
    if not params:
        return ret
    first, *rest = params
    return Callable[[first], _build_curried_callable(rest, ret)]


class Curry:
    @overload
    @classmethod
    def __class_getitem__[First, *Rest, Ret](
        cls, args: TypeForm[Callable[[First, *Rest], Ret]]
    ) -> TypeForm[Callable[[First], Curry[Callable[[*Rest], Ret]]]]: ...

    @overload
    @classmethod
    def __class_getitem__[Ret](
        cls, args: TypeForm[Callable[[], Ret]]
    ) -> TypeForm[Ret]: ...

    @classmethod
    def __class_getitem__(cls, args: Any) -> Any:
        items = _items(args)
        if len(items) != 1:
            raise TypeError(f"Curry expects one callable type, got {len(items)}")
        callable_args = get_args(items[0])
        if len(callable_args) != 2:
            return items[0]
        raw_params, ret = callable_args
        if not isinstance(raw_params, list):
            return items[0]
        params = cast(list[Any], raw_params)
        # A variadic parameter list has no known arity, so it cannot be curried
        # into a concrete nesting of Callables.
        if any(get_origin(param) is Unpack for param in params):
            return items[0]
        return _build_curried_callable(params, ret)


type Curried3 = Curry[Callable[[int, str, bytes], bool]]


def use_curried(fn: Curried3) -> bool:
    return fn(1)("x")(b"y")


def _callable_params_from_type_form(type_form: Any) -> list[Any] | None:
    """Return the runtime parameter list carried by a callable type form."""
    value = getattr(type_form, "__value__", type_form)
    args = get_args(value)
    if len(args) != 2:
        return None
    params, _ = args
    if isinstance(params, list):
        return cast(list[Any], params)
    return None


def to_curried[**ArgsType, RetType](
    type_form: TypeForm[Callable[ArgsType, RetType]],
    fn: Callable[..., Any],
) -> Curry[Callable[ArgsType, RetType]]:
    """Wrap ``fn`` in one-argument-at-a-time partial application.

    ``type_form`` drives the result type and supplies the concrete parameter
    list at runtime; ``fn`` is intentionally typed loosely so overloaded
    callables such as ``open`` can be passed without a cast.
    """
    resolved_arity: int | None = None

    params = _callable_params_from_type_form(type_form)
    if params is not None:
        resolved_arity = len(params)

    if resolved_arity is None:
        try:
            signature = inspect.signature(fn)
        except (TypeError, ValueError) as ex:
            raise TypeError(
                f"cannot determine arity of {fn!r} from {type_form!r}"
            ) from ex

        if any(
            param.kind is inspect.Parameter.KEYWORD_ONLY
            and param.default is inspect.Parameter.empty
            for param in signature.parameters.values()
        ):
            raise TypeError(
                "currying a function with required keyword-only parameters is not supported"
            )

        positional = [
            param
            for param in signature.parameters.values()
            if param.kind
            in (
                inspect.Parameter.POSITIONAL_ONLY,
                inspect.Parameter.POSITIONAL_OR_KEYWORD,
            )
        ]
        required = [
            param for param in positional if param.default is inspect.Parameter.empty
        ]
        # If every positional parameter has a default, curry all of them.
        resolved_arity = len(required) if required else len(positional)

    if resolved_arity < 0:
        raise ValueError("arity must be non-negative")
    if resolved_arity == 0:
        return cast(Curry[Callable[ArgsType, RetType]], fn())

    def build(collected: tuple[Any, ...]) -> Callable[[Any], Any]:
        def curried(value: Any) -> Any:
            args = (*collected, value)
            if len(args) >= resolved_arity:
                return fn(*args)
            return build(args)

        return curried

    return cast(Curry[Callable[ArgsType, RetType]], build(()))


type Open = Callable[[str, str], TextIOWrapper]
open_c = to_curried(Open, open)

def print_meta[T](type_form: TypeForm[T]) -> Drop[T]:
    print(repr(type_form))
    return cast(Drop[T], None)

print_meta(str | int)

@dataclass_transform()
class A: ...

@dataclass_transform()
class B: ...

@dataclass_transform()
class C: ...

class Parse:

    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Literal["A"]]) -> TypeForm[A]: ...
    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Literal["B"]]) -> TypeForm[B]: ...
    @overload
    @classmethod
    def __class_getitem__(cls, args: TypeForm[Literal["C"]]) -> TypeForm[C]: ...
    @classmethod
    def __class_getitem__(cls, args: Any) -> TypeForm[A] | TypeForm[B] | TypeForm[C]:
        value = cast(Any, args[0] if isinstance(args, tuple) else args)
        if get_origin(value) is Literal:
            literal_values = get_args(value)
            if literal_values:
                value = literal_values[0]
        match value:
            case 'A': return TypeForm(A)
            case 'B': return TypeForm(B)
            case 'C': return TypeForm(C)
            case _: return Never

type Some = Foreach[Parse, Literal['A'], Literal['B'], Literal['C']]
type Two = peano.ToPeano[Literal[2]]
type Last = peano.GetPeano[Two, A, B, C]
type Middle = peano.GetPeano[peano.Sub[Two, peano.Succ[peano.Zero]], A, B, C]


class _IndexRange:
    """Generate ``Literal[Start]`` through ``Literal[End - 1]``.

    ``Start`` and ``End`` are Peano numbers; ``MakeIndexSquence`` starts the
    range at ``Zero``. This is the recursive counterpart of
    ``std::make_index_sequence<N>``.
    """

    @overload
    @classmethod
    def __class_getitem__[Start](
        cls, args: TypeFormTuple[Start, peano.Zero]
    ) -> TypeForm[tuple[()]]: ...

    @overload
    @classmethod
    def __class_getitem__[Start, N](
        cls, args: TypeFormTuple[Start, peano.Succ[N]]
    ) -> TypeForm[
        tuple[peano.ToInt[Start], *_IndexRange[peano.Succ[Start], N]]
    ]: ...

    @classmethod
    def __class_getitem__(cls, args: Any) -> Any:
        raise NotImplementedError


def _index_count(value: Any) -> int:
    raw = unwrap_alias(value)
    if raw is peano.Zero:
        return 0
    if get_origin(raw) is peano.Succ:
        args = get_args(raw)
        if len(args) == 1:
            return 1 + _index_count(args[0])
    raise TypeError(f"not a Peano count: {raw!r}")


class MakeIndexSquence:
    """Generate a C++-style index sequence for a Peano count.

    ``MakeIndexSquence[peano.SizeOf[*Some]]`` produces
    ``tuple[Literal[0], Literal[1], Literal[2]]`` when ``Some`` has three
    elements. This is the type-level analogue of
    ``std::make_index_sequence<N>``.
    """

    @overload
    @classmethod
    def __class_getitem__[N](cls, args: TypeForm[N]) -> TypeForm[
        _IndexRange[peano.Zero, N]
    ]: ...

    @classmethod
    def __class_getitem__(cls, args: Any) -> Any:
        items = _items(args)
        if len(items) != 1:
            raise TypeError(
                f"MakeIndexSquence expects one Peano count, got {len(items)}"
            )
        count = _index_count(items[0])
        return cast(Any, tuple)[tuple(Literal[i] for i in range(count))]


type SomeIndexes = MakeIndexSquence[peano.SizeOf[*Some]]


class Indexed:
    """Pair one value with its ``Literal`` index."""

    @classmethod
    def __class_getitem__[I, T](
        cls, args: TypeFormTuple[I, T]
    ) -> TypeForm[tuple[I, T]]:
        return cast(Any, tuple)[_items(args)]


class IMap:
    """Map an index-aware type function over a variadic type sequence.

    ``Func`` receives ``(Literal[index], value)``. The Peano counter is
    threaded explicitly so the recursion mirrors an unrolled
    ``std::index_sequence`` loop.
    """

    @overload
    @classmethod
    def __class_getitem__[Func: TypeFunction, I](
        cls, args: TypeFormTuple[Func, I]
    ) -> TypeForm[tuple[()]]: ...

    @overload
    @classmethod
    def __class_getitem__[Func: TypeFunction, I, T, *Rest](
        cls, args: TypeFormTuple[Func, I, T, *Rest]
    ) -> TypeForm[
        tuple[Func[peano.ToInt[I], T], *IMap[Func, peano.Succ[I], *Rest]]
    ]: ...

    @classmethod
    def __class_getitem__(cls, args: Any) -> Any:
        func, start, *values = _items(args)
        first = _index_count(start)
        return cast(Any, tuple)[
            tuple(func[Literal[i], value] for i, value in enumerate(values, first))
        ]


class Enumerate:
    """Pair every item of a variadic type sequence with its index."""

    @overload
    @classmethod
    def __class_getitem__[T, *Rest](
        cls, args: TypeFormTuple[T, *Rest]
    ) -> TypeForm[IMap[Indexed, peano.Zero, T, *Rest]]: ...

    @classmethod
    def __class_getitem__(cls, args: Any) -> Any:
        return IMap[Indexed, peano.Zero, *_items(args)]


class TypeEq:
    """C++ ``std::is_same`` analogue.

    The repeated ``T`` in ``TypeFormTuple[T, T]`` makes the first overload
    match only structurally identical types. The second overload is the
    fallback that returns ``Literal[False]``.
    """

    @overload
    @classmethod
    def __class_getitem__[T](
        cls, args: TypeFormTuple[T, T]
    ) -> TypeForm[Literal[True]]: ...

    @overload
    @classmethod
    def __class_getitem__[A, B](
        cls, args: TypeFormTuple[A, B]
    ) -> TypeForm[Literal[False]]: ...

    @classmethod
    def __class_getitem__(cls, args: Any) -> Any:
        items = _items(args)
        if len(items) != 2:
            raise TypeError(f"TypeEq expects two type arguments, got {len(items)}")
        left = unwrap_alias(items[0])
        right = unwrap_alias(items[1])
        return cast(Any, Literal)[bool(left == right)]


type Same = TypeEq[A, A]
type Different = TypeEq[A, B]


def _literal_index(value: Any) -> int:
    if isinstance(value, int):
        return value
    args = get_args(value)
    if len(args) == 1 and isinstance(args[0], int):
        return args[0]
    raise TypeError(f"not an integer literal index: {value!r}")


class Select:
    """Select values from a variadic pack by a tuple of literal indices.

    ``Select[tuple[Literal[2], Literal[0]], *Some]`` returns ``(C, A)``.
    The index tuple is matched with a nested variadic tuple pattern; the
    remaining arguments form the value pack.
    """

    @overload
    @classmethod
    def __class_getitem__[*Values](
        cls, args: TypeFormTuple[tuple[()], *Values]
    ) -> TypeForm[tuple[()]]: ...

    @overload
    @classmethod
    def __class_getitem__[I, *Idx, T, *Values](
        cls, args: TypeFormTuple[tuple[I, *Idx], T, *Values]
    ) -> TypeForm[
        tuple[
            peano.Get[I, T, *Values],
            *Select[tuple[*Idx], T, *Values],
        ]
    ]: ...

    @classmethod
    def __class_getitem__(cls, args: Any) -> Any:
        items = _items(args)
        if not items:
            return cast(Any, tuple)[()]

        index_tuple, *values = items
        indices = get_args(unwrap_alias(index_tuple))
        try:
            return cast(Any, tuple)[
                tuple(values[_literal_index(index)] for index in indices)
            ]
        except IndexError as exc:
            raise IndexError(
                f"Select index out of range for {len(values)} value(s)"
            ) from exc

