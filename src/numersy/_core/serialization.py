import json

import numpy as np

from dataclasses import asdict, is_dataclass
from enum import Enum

from numersy._core.exceptions import SerializationError


def to_json_compatible(value):
    """Convert supported Python and NumPy objects to JSON-compatible data."""

    if is_dataclass(value):
        return to_json_compatible(asdict(value))

    if isinstance(value, np.ndarray):
        return value.tolist()

    if isinstance(value, np.generic):
        return value.item()

    if isinstance(value, Enum):
        return value.value

    if isinstance(value, dict):
        return {
            str(key): to_json_compatible(item)
            for key, item in value.items()
        }

    if isinstance(value, (list, tuple)):
        return [to_json_compatible(item) for item in value]

    return value


def serialize_json(value, *, indent=2):
    """Serialize a value into JSON."""

    try:
        return json.dumps(
            to_json_compatible(value),
            indent=indent,
            allow_nan=False,
        )
    except (TypeError, ValueError) as exc:
        raise SerializationError(
            "Unable to serialize the result into JSON."
        ) from exc