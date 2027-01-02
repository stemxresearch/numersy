from typing import Final


NAN_POLICY_REGISTRY: Final[frozenset[str]] = frozenset({
    "omit",
    "propagate",
    "raise",
})