from collections.abc import Iterable
from typing import TypeAlias

from numersy.statistics.descriptive._defaults import (
    DEFAULT_DATA_QUALITY,
    DEFAULT_DISTRIBUTION,
    DEFAULT_OUTLIERS,
    DEFAULT_STATISTICS,
    DEFAULT_VISUALIZATION,
)

from ._registry import (
    DATA_QUALITY_REGISTRY,
    DISTRIBUTION_REGISTRY,
    OUTLIER_REGISTRY,
    STATISTICS_MEASURE_NAMES,
    STATISTICS_REGISTRY,
    VISUALIZATION_REGISTRY,
)


OptionValues: TypeAlias = Iterable[str] | None


def validate_options(
    values: OptionValues,
    allowed: Iterable[str],
    parameter: str,
) -> tuple[str, ...]:
    """Validate requested options against supported values.

    Parameters
    ----------
    values : iterable of str or None
        Requested option values.

    allowed : iterable of str
        Supported option values.

    parameter : str
        Name of the parameter being validated.

    Returns
    -------
    tuple of str
        Validated option values with duplicates removed.

    Raises
    ------
    TypeError
        If values is not an iterable of strings.
    ValueError
        If unsupported option values are provided.
    """
    if values is None:
        return ()

    if isinstance(values, (str, bytes)):
        raise TypeError(
            f"{parameter} must be an iterable of strings, not a string."
        )

    if not isinstance(values, Iterable):
        raise TypeError(
            f"{parameter} must be an iterable of strings."
        )

    options = tuple(values)

    if not all(isinstance(value, str) for value in options):
        raise TypeError(
            f"All values in {parameter} must be strings."
        )

    allowed_values = frozenset(allowed)

    unknown = set(options) - allowed_values

    if unknown:
        raise ValueError(
            f"Unsupported {parameter}: {sorted(unknown)}. "
            f"Supported values: {sorted(allowed_values)}."
        )

    # Ensure deterministic ordering for set inputs.
    if isinstance(values, (set, frozenset)):
        options = tuple(sorted(options))

    return tuple(dict.fromkeys(options))


def validate_statistics(
    values: OptionValues,
) -> tuple[str, ...]:
    """Validate requested statistical measures."""
    allowed = frozenset(STATISTICS_REGISTRY) | frozenset(
        STATISTICS_MEASURE_NAMES
    )

    return validate_options(values, allowed, "statistics")


def validate_data_quality(
    values: OptionValues,
) -> tuple[str, ...]:
    """Validate requested data quality measures."""
    return validate_options(
        values, DATA_QUALITY_REGISTRY, "data_quality"
    )


def validate_outliers(
    values: OptionValues,
) -> tuple[str, ...]:
    """Validate requested outlier detection methods."""
    return validate_options(
        values, OUTLIER_REGISTRY, "outliers"
    )


def validate_distribution(
    values: OptionValues,
) -> tuple[str, ...]:
    """Validate requested distribution analyses."""
    return validate_options(
        values, DISTRIBUTION_REGISTRY, "distribution"
    )


def validate_visualization(
    values: OptionValues,
) -> tuple[str, ...]:
    """Validate requested visualization types."""
    return validate_options(
        values, VISUALIZATION_REGISTRY, "visualization"
    )


def validate_descriptive_options(
    statistics: OptionValues = None,
    data_quality: OptionValues = None,
    outliers: OptionValues = None,
    distribution: OptionValues = None,
    visualization: OptionValues = None,
) -> tuple[
    tuple[str, ...],
    tuple[str, ...],
    tuple[str, ...],
    tuple[str, ...],
    tuple[str, ...],
]:
    """Validate all descriptive analysis options."""

    return (
        validate_statistics(
            DEFAULT_STATISTICS if statistics is None else statistics
        ),
        validate_data_quality(
            DEFAULT_DATA_QUALITY
            if data_quality is None
            else data_quality
        ),
        validate_outliers(
            DEFAULT_OUTLIERS if outliers is None else outliers
        ),
        validate_distribution(
            DEFAULT_DISTRIBUTION
            if distribution is None
            else distribution
        ),
        validate_visualization(
            DEFAULT_VISUALIZATION
            if visualization is None
            else visualization
        ),
    )