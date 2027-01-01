import numpy as np

from numersy._core.exceptions import ValidationError


def validate_numeric_array(data, name="data"):
    """Validate that data is a non-empty numeric array."""

    try:
        array = np.asarray(data)
    except (TypeError, ValueError) as exc:
        raise ValidationError(
            f"{name} cannot be converted into a numerical array."
        ) from exc

    if array.size == 0:
        raise ValidationError(f"{name} cannot be empty.")

    if not np.issubdtype(array.dtype, np.number):
        raise ValidationError(f"{name} must contain numerical values.")

    if not np.issubdtype(array.dtype, np.number):
        raise ValidationError(f"{name} must be numerical.")

    if np.iscomplexobj(array):
        raise ValidationError(f"{name} must contain real values.")

    return array


def validate_equal_lengths(x, y):
    """Ensure two datasets have equal lengths."""

    if len(x) != len(y):
        raise ValidationError(
            "The datasets must have equal lengths."
        )


def validate_minimum_sample_size(data, minimum=2):
    """Ensure a dataset meets the minimum sample size."""

    if len(data) < minimum:
        raise ValidationError(
            f"At least {minimum} observations are required."
        )