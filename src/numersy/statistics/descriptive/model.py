"""
Result models for descriptive statistical analysis.

This module defines the structured response objects returned by
Numersy's descriptive statistics engine.
"""

from dataclasses import dataclass, field
import json
from typing import Any

from numersy._config import DEFAULT_CONFIDENCE_LEVEL, DEFAULT_OUTPUT
from numersy._core import to_python


MEAN_CI_ASSUMPTIONS = [
    "Observations are independent of one another.",
    "The sample is randomly selected from the population.",
]

MEDIAN_CI_ASSUMPTIONS = [
    "Observations are independent of one another.",
    "The sample is randomly selected from the population.",
    "The population distribution is continuous.",
]

VARIANCE_AND_STANDARD_DEVIATION_CI_ASSUMPTIONS = [
    "Observations are independent of one another.",
    "The sample is randomly selected from the population.",
    "The population follows a normal distribution.",
]


@dataclass
class DatasetResult:
    n: int = 0
    valid: int = 0
    missing: int = 0
    excluded: int = 0
    unique: int = 0
    
    
@dataclass
class MeanConfidenceIntervalResult:
    lower: float | None = None
    upper: float | None = None
    confidence_level: float = DEFAULT_CONFIDENCE_LEVEL
    margin_of_error: float | None = None
    standard_error: float | None = None
    critical_value: float | None = None
    degrees_of_freedom: int | None = None
    method: str | None = None
    assumptions: list[str] = field(
        default_factory=lambda: MEAN_CI_ASSUMPTIONS.copy()
    )
    
@dataclass
class MedianConfidenceIntervalResult:
    """Confidence interval for the population median."""

    lower: float | None = None
    upper: float | None = None
    confidence_level: float = 0.95
    actual_confidence_level: float | None = None
    lower_order: int | None = None
    upper_order: int | None = None
    method: str | None = None
    assumptions: list[str] = field(
        default_factory=lambda: MEDIAN_CI_ASSUMPTIONS.copy()
    )
    
    
@dataclass
class VarianceConfidenceIntervalResult:
    """Confidence interval for the population variance."""

    lower: float | None = None
    upper: float | None = None
    confidence_level: float = DEFAULT_CONFIDENCE_LEVEL
    degrees_of_freedom: int | None = None
    chi_square_lower_quantile: float | None = None
    chi_square_upper_quantile: float | None = None
    method: str | None = None
    assumptions: list[str] = field(
        default_factory=lambda: VARIANCE_AND_STANDARD_DEVIATION_CI_ASSUMPTIONS.copy()
    )


@dataclass
class StandardDeviationConfidenceIntervalResult:
    """Confidence interval for the population standard deviation."""

    lower: float | None = None
    upper: float | None = None
    confidence_level: float = DEFAULT_CONFIDENCE_LEVEL
    degrees_of_freedom: int | None = None
    chi_square_lower_quantile: float | None = None
    chi_square_upper_quantile: float | None = None
    method: str | None = None
    assumptions: list[str] = field(
        default_factory=lambda: VARIANCE_AND_STANDARD_DEVIATION_CI_ASSUMPTIONS.copy()
    )
    

@dataclass
class ModeResult:
    values: list[Any] = field(default_factory=list)
    number_of_modes: int = 0
    frequency: int = 0
    is_unimodal: bool = False
    is_bimodal: bool = False
    is_multimodal: bool = False


@dataclass
class LocationResult:
    mean: float | None = None
    mean_ci: MeanConfidenceIntervalResult | None = None
    median: float | None = None
    median_ci: MedianConfidenceIntervalResult | None = None
    mode: ModeResult | None = None
    geometric_mean: float | None = None
    harmonic_mean: float | None = None
    weighted_mean: float | None = None
    trimmed_mean: float | None = None
    winsorized_mean: float | None = None
    midrange: float | None = None


@dataclass
class PositionResult:
    minimum: float | None = None
    maximum: float | None = None
    quartiles: dict[str, float] = field(default_factory=dict)
    deciles: dict[str, float] = field(default_factory=dict)
    percentiles: dict[str, float] = field(default_factory=dict)
    quantiles: dict[str, float] = field(default_factory=dict)
    quintiles: dict[str, float] = field(default_factory=dict)
    tertiles: dict[str, float] = field(default_factory=dict)
    five_number: dict[str, float] = field(default_factory=dict)


@dataclass
class DispersionResult:
    range: float | None = None
    population_variance: float | None = None
    sample_variance: float | None = None
    variance_ci: VarianceConfidenceIntervalResult | None = None
    population_standard_deviation: float | None = None
    sample_standard_deviation: float | None = None
    standard_deviation_ci: StandardDeviationConfidenceIntervalResult | None = None
    coefficient_of_variation: float | None = None
    standard_error_of_mean: float | None = None
    interquartile_range: float | None = None
    quartile_deviation: float | None = None
    sum_of_squared_deviations: float | None = None
    relative_range: float | None = None
    relative_standard_deviation: float | None = None
    variance_to_mean_ratio: float | None = None
    mean_absolute_deviation: float | None = None
    median_absolute_deviation: float | None = None


@dataclass
class ShapeResult:
    skewness: float | None = None
    adjusted_skewness: float | None = None
    bowley_skewness: float | None = None
    kelly_skewness: float | None = None
    pearson_skewness: float | None = None
    kurtosis: float | None = None
    excess_kurtosis: float | None = None
    symmetry: dict[str, Any] | None = None


@dataclass
class FrequencyResult:
    frequency_distribution: dict[str, int] = field(default_factory=dict)
    relative_frequency: dict[str, float] = field(default_factory=dict)
    cumulative_frequency: dict[str, int] = field(default_factory=dict)


@dataclass
class DataQualityResult:
    missing: dict[str, Any] = field(default_factory=dict)
    duplicate: dict[str, Any] = field(default_factory=dict)
    infinite: dict[str, Any] = field(default_factory=dict)
    zero: dict[str, Any] = field(default_factory=dict)
    negative: dict[str, Any] = field(default_factory=dict)
    positive: dict[str, Any] = field(default_factory=dict)


@dataclass
class OutlierResult:
    outliers_iqr: dict[str, Any] = field(default_factory=dict)
    outliers_extreme_iqr: dict[str, Any] = field(default_factory=dict)
    outliers_z_score: dict[str, Any] = field(default_factory=dict)
    outliers_modified_z_score: dict[str, Any] = field(default_factory=dict)


@dataclass
class DistributionResult:
    normality: dict[str, Any] = field(default_factory=dict)
    skewness_test: dict[str, Any] = field(default_factory=dict)
    kurtosis_test: dict[str, Any] = field(default_factory=dict)
    shapiro_wilk: dict[str, Any] = field(default_factory=dict)
    dagostino_pearson: dict[str, Any] = field(default_factory=dict)
    jarque_bera: dict[str, Any] = field(default_factory=dict)


@dataclass
class VisualizationResult:
    histogram: dict[str, Any] | None = None
    box_plot: dict[str, Any] | None = None
    density_plot: dict[str, Any] | None = None
    violin_plot: dict[str, Any] | None = None
    qq_plot: dict[str, Any] | None = None
    ecdf_plot: dict[str, Any] | None = None
    frequency_polygon: dict[str, Any] | None = None
    stem_and_leaf_plot: dict[str, Any] | None = None
    dot_plot: dict[str, Any] | None = None


@dataclass
class InterpretationResult:
    summary: str | None = None
    findings: list[str] = field(default_factory=list)
    observations: list[str] = field(default_factory=list)
    assumptions: list[str] = field(default_factory=list)
    limitations: list[str] = field(default_factory=list)


@dataclass
class DescriptiveStatisticsResponse:
    dataset: DatasetResult = field(default_factory=DatasetResult)
    location: LocationResult | None = None
    position: PositionResult | None = None
    dispersion: DispersionResult | None = None
    shape: ShapeResult | None = None
    frequency: FrequencyResult | None = None
    data_quality: DataQualityResult | None = None
    outliers: OutlierResult | None = None
    distribution: DistributionResult | None = None
    visualizations: VisualizationResult | None = None
    interpretation: InterpretationResult | None = None
    methods: dict[str, Any] = field(default_factory=dict)
    output: str = DEFAULT_OUTPUT


    def to_dict(self) -> dict[str, Any]:
        return to_python(self)


    def to_json(self, *, indent: int | None = 2) -> str:
        return json.dumps(
            self.to_dict(),
            indent=indent,
            allow_nan=False,
        )