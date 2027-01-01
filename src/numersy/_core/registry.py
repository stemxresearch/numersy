from collections.abc import Iterable, Mapping
from typing import TypeVar


T = TypeVar("T")


def resolve_registry(
    requested: Iterable[str] | str | None,
    registry: Mapping[str, Iterable[T]],
    valid_items: Iterable[T] | None = None,
    *,
    strict: bool = True,
) -> tuple[T, ...]:
    """
    Resolve registry categories and individual items into a flat tuple.

    Parameters
    ----------
    requested : Iterable[str] | str | None
        Categories, individual items, or a combination of both.

    registry : Mapping[str, Iterable[T]]
        Mapping of category names to their corresponding items.

    valid_items : Iterable[T] | None, optional
        Explicit collection of valid individual items. If omitted,
        individual items are derived from the registry values.

    strict : bool, default=True
        If True, raise ValueError for unknown categories or items.
        If False, silently ignore unknown entries.

    Returns
    -------
    tuple[T, ...]
        Resolved items, with duplicates removed while preserving
        their first occurrence.

    Raises
    ------
    TypeError
        If requested contains non-string entries.
    ValueError
        If an unknown category or item is encountered in strict mode.
    """
    if requested is None:
        return ()

    if isinstance(requested, str):
        requested = (requested,)

    try:
        requested = tuple(requested)
    except TypeError:
        raise TypeError(
            "requested must be an iterable of strings or None."
        ) from None

    if valid_items is None:
        valid_items = {
            item
            for items in registry.values()
            for item in items
        }
    else:
        valid_items = set(valid_items)

    resolved = []

    for item in requested:
        if not isinstance(item, str):
            raise TypeError(
                "Each requested category or item must be a string."
            )

        if item in registry:
            resolved.extend(registry[item])

        elif item in valid_items:
            resolved.append(item)

        elif strict:
            raise ValueError(
                f"Unknown category or item: {item!r}"
            )

    return tuple(dict.fromkeys(resolved))