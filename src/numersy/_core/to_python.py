import math
from dataclasses import asdict, is_dataclass
from typing import Any

import numpy as np

def _to_python(value: Any) -> Any:
    """
    Convert NumPy and dataclass values into JSON-compatible Python
    values.
    """

    if is_dataclass(value) and not isinstance(value, type):
        return _to_python(asdict(value))

    if isinstance(value, dict):
        return {
            str(key): _to_python(item)
            for key, item in value.items()
        }

    if isinstance(value, (list, tuple)):
        return [_to_python(item) for item in value]

    if isinstance(value, np.ndarray):
        return _to_python(value.tolist())

    if isinstance(value, np.generic):
        return _to_python(value.item())

    if isinstance(value, float) and not math.isfinite(value):
        return None

    return value