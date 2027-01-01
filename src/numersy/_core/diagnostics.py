import numpy as np

from numersy._core.exceptions import NormalizationError


def normalize_array(data, *, dtype=float):
    """Convert input data into a standardized NumPy array."""

    try:
        return np.asarray(data, dtype=dtype)
    except (TypeError, ValueError) as exc:
        raise NormalizationError("Unable to normalize input data.") from exc


def normalize_pair(x, y, *, dtype=float):
    """Normalize two related datasets."""

    x_array = normalize_array(x, dtype=dtype)
    y_array = normalize_array(y, dtype=dtype)

    if x_array.shape != y_array.shape:
        raise NormalizationError(
            "The normalized datasets must have matching shapes."
        )

    return x_array, y_array