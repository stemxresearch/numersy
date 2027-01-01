
from collections import Counter
import math


def calculate_data_quality(data, requested):
    result = {}

    numeric_values = []

    for value in data:
        if value is None or isinstance(value, bool):
            continue

        try:
            numeric_values.append(float(value))
        except (TypeError, ValueError):
            continue

    for name in requested:

        if name == "missing_values":
            indices = [
                i for i, value in enumerate(data)
                if value is None
            ]
            result[name] = {
                "count": len(indices),
                "indices": indices,
            }

        elif name == "duplicate_values":
            counts = Counter(
                repr(value) for value in data if value is not None
            )
            duplicates = {
                value: count
                for value, count in counts.items()
                if count > 1
            }
            result[name] = {
                "duplicate_groups": duplicates,
                "duplicate_observations": sum(
                    count - 1 for count in duplicates.values()
                ),
            }

        elif name == "infinite_values":
            indices = [
                i for i, value in enumerate(data)
                if isinstance(value, (int, float))
                and not isinstance(value, bool)
                and math.isinf(float(value))
            ]
            result[name] = {
                "count": len(indices),
                "indices": indices,
            }

        elif name == "zero_values":
            indices = [
                i for i, value in enumerate(data)
                if isinstance(value, (int, float))
                and not isinstance(value, bool)
                and math.isfinite(float(value))
                and float(value) == 0
            ]
            result[name] = {
                "count": len(indices),
                "indices": indices,
            }

        elif name == "negative_values":
            indices = [
                i for i, value in enumerate(data)
                if isinstance(value, (int, float))
                and not isinstance(value, bool)
                and math.isfinite(float(value))
                and float(value) < 0
            ]
            result[name] = {
                "count": len(indices),
                "indices": indices,
            }

        elif name == "positive_values":
            indices = [
                i for i, value in enumerate(data)
                if isinstance(value, (int, float))
                and not isinstance(value, bool)
                and math.isfinite(float(value))
                and float(value) > 0
            ]
            result[name] = {
                "count": len(indices),
                "indices": indices,
            }

    return result
