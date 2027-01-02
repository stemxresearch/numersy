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

from numersy._core.dependencies import require_dependency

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
    validate_visualization,
    validation_descriptive
)

from ._registry import STATISTICS_REGISTRY, resolve_statistics


# ============================================================
# Main Analysis Function
# ============================================================

def eda(
    data: ArrayLike,
    statistics: Sequence[str] | None = None,
    data_quality: Sequence[str] | None = None,
    outliers: Sequence[str] | None = None,
    distribution: Sequence[str] | None = None,
    visualization: Sequence[str] | None = None,
    computation: ComputationConfig | None = None,
    output: OutputConfig | None = None,
) -> DescriptiveStatisticsResponse:
    """
    Perform exploratory data analysis.

    Parameters
    ----------
    data : ArrayLike
        Numerical observations to analyse.

    statistics : Sequence[str] or None, default=None
        Statistical categories or individual statistical measures
        to calculate.

    data_quality : Sequence[str] or None, default=None
        Data-quality checks to perform.

    outliers : Sequence[str] or None, default=None
        Outlier detection methods to apply.

    distribution : Sequence[str] or None, default=None
        Distribution and normality tests to perform.

    visualization : Sequence[str] or None, default=None
        Visualization types for which data should be generated.

    computation : ComputationConfig or None, default=None
        Configuration controlling computational methods,
        confidence levels, missing-value handling, and
        numerical precision.

    output : OutputConfig or None, default=None
        Configuration controlling numerical formatting,
        interpretations, metadata, and computational steps.

    Returns
    -------
    DescriptiveStatisticsResponse
        Structured exploratory data analysis results.
    """

    # --------------------------------------------------------
    # Resolve configurations
    # --------------------------------------------------------

    computation = (
        ComputationConfig() if computation is None else computation
    )

    output = OutputConfig() if output is None else output

    # --------------------------------------------------------
    # Validate configurations
    # --------------------------------------------------------

    if not isinstance(computation, ComputationConfig):
        raise TypeError(
            "computation must be a ComputationConfig instance or None; "
            f"got {type(computation).__name__}."
        )

    if not isinstance(output, OutputConfig):
        raise TypeError(
            "output must be an OutputConfig instance or None; "
            f"got {type(output).__name__}."
        )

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

    # --------------------------------------------------------
    # Validate analysis requests
    # --------------------------------------------------------

    (
        statistics,
        data_quality,
        outliers,
        distribution,
        visualization,
    ) = validate_descriptive_options(
        statistics=statistics,
        data_quality=data_quality,
        outliers=outliers,
        distribution=distribution,
        visualization=visualization,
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
            raise TypeError(f"Boolean value found at index {index}.")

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

    location_requested = [
        name for name in resolved if name in LOCATION_NAMES
    ]

    location = None

    if location_requested:
        calculated = _calculate(
            function=calculate_location,
            data=x,
            requested=location_requested,
            computation=computation,
            output=output,
        )

        location = _build_result(
            model=LocationResult,
            calculated=calculated,
        )

    # --------------------------------------------------------
    # Position
    # --------------------------------------------------------

    position_requested = [
        name for name in resolved if name in POSITION_NAMES
    ]

    position = None

    if position_requested:
        calculated = _calculate(
            function=calculate_position,
            data=x,
            requested=position_requested,
            computation=computation,
            output=output,
        )

        position = _build_result(
            model=PositionResult,
            calculated=calculated,
        )

    # --------------------------------------------------------
    # Dispersion
    # --------------------------------------------------------

    dispersion_requested = [
        name for name in resolved if name in DISPERSION_NAMES
    ]

    dispersion = None

    if dispersion_requested:
        calculated = _calculate(
            function=calculate_dispersion,
            data=x,
            requested=dispersion_requested,
            computation=computation,
            output=output,
        )

        dispersion = _build_result(
            model=DispersionResult,
            calculated=calculated,
        )

    # --------------------------------------------------------
    # Shape
    # --------------------------------------------------------

    shape_requested = [
        name for name in resolved if name in SHAPE_NAMES
    ]

    shape = None

    if shape_requested:
        calculated = _calculate(
            function=calculate_shape,
            data=x,
            requested=shape_requested,
            computation=computation,
            output=output,
        )

        shape = _build_result(
            model=ShapeResult,
            calculated=calculated,
        )

    # --------------------------------------------------------
    # Frequency
    # --------------------------------------------------------

    frequency_requested = [
        name for name in resolved if name in FREQUENCY_NAMES
    ]

    frequency = None

    if frequency_requested:
        frequency = _calculate_frequency(
            data=x,
            requested=frequency_requested,
            computation=computation,
            output=output,
        )

    # --------------------------------------------------------
    # Distribution
    # --------------------------------------------------------

    distribution_result = None

    if distribution:
        calculated = _calculate_distribution(
            data=x,
            requested=distribution,
            computation=computation,
            output=output,
        )

        distribution_result = _build_result(
            model=DistributionResult,
            calculated=calculated,
        )

    # --------------------------------------------------------
    # Data quality
    # --------------------------------------------------------

    data_quality_result = None

    if data_quality:
        calculated = calculate_data_quality(
            raw_data,
            data_quality,
            computation=computation,
            output=output,
        )

        data_quality_result = _build_result(
            model=DataQualityResult,
            calculated=calculated,
        )

    # --------------------------------------------------------
    # Outlier detection
    # --------------------------------------------------------

    outlier_result = None

    if outliers:
        calculated = calculate_outliers(
            x,
            outliers,
            computation=computation,
            output=output,
        )

        outlier_result = _build_result(
            model=OutlierResult,
            calculated=calculated,
        )

    # --------------------------------------------------------
    # Visualizations
    # --------------------------------------------------------

    visualization_result = None

    if visualization:
        calculated = _calculate_visualizations(
            data=x,
            requested=visualization,
            computation=computation,
            output=output,
        )

        visualization_result = _build_result(
            model=VisualizationResult,
            calculated=calculated,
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
        steps=output.steps,
    )


# ============================================================
# Calculation Adapter
# ============================================================

def _calculate(
    function,
    data,
    requested,
    computation: ComputationConfig,
    output: OutputConfig,
):
    """
    Execute a statistical calculation using the supplied
    computational and output configurations.
    """

    return function(
        data,
        requested,
        computation=computation,
        output=output,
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
        key: value for key, value in calculated.items() if key in valid_fields
    }

    return model(**values)


# ============================================================
# Frequency Distribution
# ============================================================

def _calculate_frequency(data, requested):
    """
    Calculate requested frequency distributions.
    """

    unique, counts = np.unique(data, return_counts=True)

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

    return _build_result(FrequencyResult, result)


# ============================================================
# Distribution Tests
# ============================================================

def _calculate_distribution(data, requested, steps=False):
    """
    Perform distribution and normality tests.

    SciPy is required for these tests.
    """

    require_dependency(
        "SciPy",
        import_name="scipy.stats",
        feature="Distribution tests",
    )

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