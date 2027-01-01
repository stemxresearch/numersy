from ._registry import (
    STATISTICS_REGISTRY,
    STATISTICS_MEASURE_NAMES,
    DATA_QUALITY_REGISTRY,
    OUTLIER_REGISTRY,
    VISUALIZATION_REGISTRY,
)


def validate_options(values, allowed, parameter):
    if values is None:
        return ()

    if isinstance(values, str):
        raise TypeError(
            f"{parameter} must be an iterable of strings, not a string."
        )

    if not isinstance(values, (list, tuple, set)):
        raise TypeError(
            f"{parameter} must be a list, tuple or set."
        )

    unknown = set(values) - set(allowed)

    if unknown:
        raise ValueError(
            f"Unsupported {parameter}: {sorted(unknown)}. "
            f"Supported values: {sorted(allowed)}"
        )

    return tuple(dict.fromkeys(values))


def validate_statistics(values):
    allowed = set(STATISTICS_REGISTRY) | STATISTICS_MEASURE_NAMES

    return validate_options(
        values,
        allowed,
        "statistics",
    )


def validate_data_quality(values):
    return validate_options(
        values,
        DATA_QUALITY_REGISTRY,
        "data_quality",
    )


def validate_outliers(values):
    return validate_options(
        values,
        OUTLIER_REGISTRY,
        "outliers",
    )


def validate_visualization(values):
    return validate_options(
        values,
        VISUALIZATION_REGISTRY,
        "visualization",
    )


def validate_output(output):
    if output not in ("summary", "detailed"):
        raise ValueError(
            "output must be 'summary' or 'detailed'."
        )

    return output