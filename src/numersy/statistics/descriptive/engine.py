"""
Descriptive statistical analysis engine.

This module coordinates descriptive statistical calculations,
data-quality checks, outlier detection, distribution tests,
and visualization data generation.

The engine returns structured dataclass results that can be
converted into dictionaries or JSON.
"""

from collections.abc import Sequence
from dataclasses import fields, is_dataclass
import math

import numpy as np
from numpy.typing import ArrayLike

from ._defaults import (
    DEFAULT_STATISTICS,
    DEFAULT_DATA_QUALITY,
    DEFAULT_OUTLIERS,
    DEFAULT_VISUALIZATION,
)

from ._validation import (
    validate_statistics,
    validate_data_quality,
    validate_outliers,
    validate_distribution,
    validate_visualization,
)

from ._registry import STATISTICS_REGISTRY, resolve_statistics

from .calculations import (
    calculate_location,
    calculate_position,
    calculate_dispersion,
    calculate_shape,
)

from .diagnostics.data_quality import calculate_data_quality
from .diagnostics.outliers import calculate_outliers

from .visualization import (
    calculate_histogram,
    calculate_box_plot,
)

from .models import (
    DatasetResult,
    LocationResult,
    PositionResult,
    DispersionResult,
    ShapeResult,
    FrequencyResult,
    DataQualityResult,
    OutlierResult,
    DistributionResult,
    VisualizationResult,
    DescriptiveStatisticsResponse,
)


# ============================================================
# Statistical Measure Groups
# ============================================================

LOCATION_NAMES = STATISTICS_REGISTRY["location"]

POSITION_NAMES = STATISTICS_REGISTRY["position"]

DISPERSION_NAMES = STATISTICS_REGISTRY["dispersion"]

SHAPE_NAMES = STATISTICS_REGISTRY["shape"]

FREQUENCY_NAMES = STATISTICS_REGISTRY["frequency"]


# ============================================================
# Main Analysis Function
# ============================================================

def analyze(
    data: ArrayLike,
    statistics: Sequence[str] | None = None,
    data_quality: Sequence[str] | None = None,
    outliers: Sequence[str] | None = None,
    distribution: Sequence[str] | None = None,
    visualization: Sequence[str] | None = None,
    steps: bool = False,
) -> DescriptiveStatisticsResponse:
    """
    Perform descriptive statistical analysis.

    Parameters
    ----------
    data:
        Iterable of numerical observations. None and non-finite
        observations are excluded from numerical calculations.

    statistics:
        Statistical categories or individual statistical measures.

    data_quality:
        Data-quality checks to perform.

    outliers:
        Outlier detection methods to apply.

    distribution:
        Distribution and normality tests to perform.

    visualization:
        Visualization types for which data should be generated.

    steps:
        Whether to include calculation steps and intermediate
        results in the returned analysis.

    Returns
    -------
    DescriptiveStatisticsResponse
        Structured descriptive statistical analysis results.
    """

    # --------------------------------------------------------
    # Validate input
    # --------------------------------------------------------

    if isinstance(data, (str, bytes)):
        raise TypeError("data must be a numerical iterable.")

    try:
        raw_data = list(data)
    except TypeError as exc:
        raise TypeError("data must be iterable.") from exc

    if not raw_data:
        raise ValueError("data cannot be empty.")

    if not isinstance(steps, bool):
        raise TypeError("steps must be a boolean.")

    # --------------------------------------------------------
    # Validate analysis requests
    # --------------------------------------------------------

    statistics = validate_statistics(
        DEFAULT_STATISTICS if statistics is None else statistics
    )

    data_quality = validate_data_quality(
        DEFAULT_DATA_QUALITY if data_quality is None else data_quality
    )

    outliers = validate_outliers(
        DEFAULT_OUTLIERS if outliers is None else outliers
    )

    distribution = validate_distribution(
        [] if distribution is None else distribution
    )

    visualization = validate_visualization(
        DEFAULT_VISUALIZATION if visualization is None else visualization
    )

    # --------------------------------------------------------
    # Prepare numerical observations
    # --------------------------------------------------------

    numeric_values = []
    missing_count = 0
    excluded_count = 0

    for index, value in enumerate(raw_data):

        if value is None:
            missing_count += 1
            continue

        if isinstance(value, (bool, np.bool_)):
            raise TypeError(
                f"Boolean value found at index {index}."
            )

        try:
            numeric_value = float(value)
        except (TypeError, ValueError) as exc:
            raise TypeError(
                f"Non-numeric value found at index {index}: {value!r}"
            ) from exc

        if math.isfinite(numeric_value):
            numeric_values.append(numeric_value)
        else:
            excluded_count += 1

    x = np.asarray(numeric_values, dtype=float)

    if len(x) == 0:
        raise ValueError(
            "No finite numerical observations are available for analysis."
        )

    # --------------------------------------------------------
    # Dataset result
    # --------------------------------------------------------

    dataset = DatasetResult(
        n=len(raw_data),
        valid=len(x),
        missing=missing_count,
        excluded=excluded_count,
        unique=int(len(np.unique(x))),
    )

    # --------------------------------------------------------
    # Resolve statistical categories
    # --------------------------------------------------------

    resolved = resolve_statistics(statistics)

    # --------------------------------------------------------
    # Location
    # --------------------------------------------------------

    location_requested = [name for name in resolved if name in LOCATION_NAMES]

    location = None

    if location_requested:
        calculated = _calculate(
            calculate_location,
            x,
            location_requested,
            steps,
        )

        location = _build_result(
            LocationResult,
            calculated,
        )

    # --------------------------------------------------------
    # Position
    # --------------------------------------------------------

    position_requested = [name for name in resolved if name in POSITION_NAMES]

    position = None

    if position_requested:
        calculated = _calculate(
            calculate_position,
            x,
            position_requested,
            steps,
        )

        position = _build_result(
            PositionResult,
            calculated,
        )

    # --------------------------------------------------------
    # Dispersion
    # --------------------------------------------------------

    dispersion_requested = [name for name in resolved if name in DISPERSION_NAMES]

    dispersion = None

    if dispersion_requested:
        calculated = _calculate(
            calculate_dispersion,
            x,
            dispersion_requested,
            steps,
        )

        dispersion = _build_result(
            DispersionResult,
            calculated,
        )

    # --------------------------------------------------------
    # Shape
    # --------------------------------------------------------

    shape_requested = [name for name in resolved if name in SHAPE_NAMES]

    shape = None

    if shape_requested:
        calculated = _calculate(
            calculate_shape,
            x,
            shape_requested,
            steps,
        )

        shape = _build_result(
            ShapeResult,
            calculated,
        )

    # --------------------------------------------------------
    # Frequency
    # --------------------------------------------------------

    frequency_requested = [name for name in resolved if name in FREQUENCY_NAMES]

    frequency = None

    if frequency_requested:
        frequency = _calculate_frequency(
            x,
            frequency_requested,
        )

    # --------------------------------------------------------
    # Distribution
    # --------------------------------------------------------

    distribution_result = None

    if distribution:
        calculated = _calculate_distribution(
            x,
            distribution,
            steps,
        )

        distribution_result = _build_result(
            DistributionResult,
            calculated,
        )

    # --------------------------------------------------------
    # Data quality
    # --------------------------------------------------------

    data_quality_result = None

    if data_quality:
        calculated = calculate_data_quality(
            raw_data,
            data_quality,
        )

        data_quality_result = _build_result(
            DataQualityResult,
            calculated,
        )

    # --------------------------------------------------------
    # Outlier detection
    # --------------------------------------------------------

    outlier_result = None

    if outliers:
        calculated = calculate_outliers(
            x,
            outliers,
        )

        outlier_result = _build_result(
            OutlierResult,
            calculated,
        )

    # --------------------------------------------------------
    # Visualizations
    # --------------------------------------------------------

    visualization_result = None

    if visualization:
        calculated = _calculate_visualizations(
            x,
            visualization,
        )

        visualization_result = _build_result(
            VisualizationResult,
            calculated,
        )

    # --------------------------------------------------------
    # Response
    # --------------------------------------------------------

    return DescriptiveStatisticsResponse(
        dataset=dataset,
        location=location,
        position=position,
        dispersion=dispersion,
        shape=shape,
        frequency=frequency,
        data_quality=data_quality_result,
        outliers=outlier_result,
        distribution=distribution_result,
        visualizations=visualization_result,
        methods={},
        steps=steps,
    )


# ============================================================
# Calculation Adapter
# ============================================================

def _calculate(function, data, requested, steps):
    """
    Execute a calculation function.

    Calculation functions must accept the steps argument
    when they implement detailed calculation output.
    """

    return function(data, requested, steps=steps)


# ============================================================
# Result Model Builder
# ============================================================

def _build_result(model, calculated):
    """
    Construct a result dataclass from calculated values.

    Supports dictionaries and existing dataclass instances.
    """

    if calculated is None:
        return model()

    if isinstance(calculated, model):
        return calculated

    if is_dataclass(calculated) and not isinstance(calculated, type):
        calculated = {
            item.name: getattr(calculated, item.name)
            for item in fields(calculated)
        }

    if not isinstance(calculated, dict):
        raise TypeError(
            f"Expected a dictionary or {model.__name__} instance, "
            f"got {type(calculated).__name__}."
        )

    valid_fields = {
        item.name for item in fields(model)
    }

    values = {
        key: value
        for key, value in calculated.items()
        if key in valid_fields
    }

    return model(**values)


# ============================================================
# Frequency Distribution
# ============================================================

def _calculate_frequency(data, requested):
    """
    Calculate requested frequency distributions.
    """

    unique, counts = np.unique(
        data,
        return_counts=True,
    )

    total = int(len(data))

    result = {}

    if "frequency_distribution" in requested:
        result["frequency_distribution"] = {
            str(float(value)): int(count)
            for value, count in zip(unique, counts)
        }

    if "relative_frequency" in requested:
        result["relative_frequency"] = {
            str(float(value)): float(count / total)
            for value, count in zip(unique, counts)
        }

    if "cumulative_frequency" in requested:
        result["cumulative_frequency"] = {
            str(float(value)): int(count)
            for value, count in zip(unique, np.cumsum(counts))
        }

    return _build_result(
        FrequencyResult,
        result,
    )


# ============================================================
# Distribution Tests
# ============================================================

def _calculate_distribution(data, requested, steps=False):
    """
    Perform distribution and normality tests.

    SciPy is required for these tests.
    """

    try:
        from scipy import stats as scipy_stats
    except ImportError as exc:
        raise ImportError(
            "Distribution tests require SciPy. "
            "Install it with: pip install scipy"
        ) from exc

    x = np.asarray(data, dtype=float)

    result = {}

    for name in requested:

        # ----------------------------------------------------
        # Normality
        # ----------------------------------------------------

        if name == "normality":

            if len(x) < 8:
                result[name] = {
                    "status": "not_applicable",
                    "reason": "At least 8 observations are required.",
                }
            else:
                test = scipy_stats.normaltest(x)

                result[name] = {
                    "method": "D'Agostino-Pearson",
                    "statistic": float(test.statistic),
                    "p_value": float(test.pvalue),
                }

        # ----------------------------------------------------
        # Skewness test
        # ----------------------------------------------------

        elif name == "skewness_test":

            if len(x) < 8:
                result[name] = {
                    "status": "not_applicable",
                    "reason": "At least 8 observations are required.",
                }
            else:
                test = scipy_stats.skewtest(x)

                result[name] = {
                    "statistic": float(test.statistic),
                    "p_value": float(test.pvalue),
                }

        # ----------------------------------------------------
        # Kurtosis test
        # ----------------------------------------------------

        elif name == "kurtosis_test":

            if len(x) < 20:
                result[name] = {
                    "status": "not_applicable",
                    "reason": "At least 20 observations are required.",
                }
            else:
                test = scipy_stats.kurtosistest(x)

                result[name] = {
                    "statistic": float(test.statistic),
                    "p_value": float(test.pvalue),
                }

        # ----------------------------------------------------
        # Shapiro-Wilk
        # ----------------------------------------------------

        elif name == "shapiro_wilk":

            if len(x) < 3 or len(x) > 5000:
                result[name] = {
                    "status": "not_applicable",
                    "reason": (
                        "Shapiro-Wilk is supported here "
                        "for 3–5000 observations."
                    ),
                }
            else:
                test = scipy_stats.shapiro(x)

                result[name] = {
                    "statistic": float(test.statistic),
                    "p_value": float(test.pvalue),
                }

        # ----------------------------------------------------
        # D'Agostino-Pearson
        # ----------------------------------------------------

        elif name == "dagostino_pearson":

            if len(x) < 8:
                result[name] = {
                    "status": "not_applicable",
                    "reason": "At least 8 observations are required.",
                }
            else:
                test = scipy_stats.normaltest(x)

                result[name] = {
                    "statistic": float(test.statistic),
                    "p_value": float(test.pvalue),
                }

        # ----------------------------------------------------
        # Jarque-Bera
        # ----------------------------------------------------

        elif name == "jarque_bera":

            test = scipy_stats.jarque_bera(x)

            result[name] = {
                "statistic": float(test.statistic),
                "p_value": float(test.pvalue),
            }

    return result


# ============================================================
# Visualization
# ============================================================

def _calculate_visualizations(data, requested):
    """
    Generate data for requested visualizations.
    """

    result = {}

    for name in requested:

        if name == "histogram":
            result["histogram"] = calculate_histogram(data)

        elif name == "box_plot":
            result["box_plot"] = calculate_box_plot(data)

        else:
            raise NotImplementedError(
                f"Visualization '{name}' has not been implemented yet."
            )

    return result