from typing import Literal


MeasurementScaleLiteral = Literal[
    "auto",
    "nominal",
    "ordinal",
    "interval",
    "ratio",
]

LocationLiteral = Literal[
    "mean",
    "median",
    "mode",
    "geometricmean",
    "harmonic_mean",
    "weighted_mean",
    "trimmed_mean",
    "winsorized_mean",
    "midrange",
]

LocationDefault = [
    "mean",
    "median",
    "mode",
]

DispersionLiteral = Literal[
    "range",
    "population_variance",
    "sample_variance",
    "population_standard_deviation",
    "sample_standard_deviation",
    "coefficient_of_variation",
    "standard_error_of_mean",
    "interquartile_range",
    "quartile_deviation",
    "mean_absolute_deviation",
    "median_absolute_deviation",
    "sum_of_squared_deviations",
    "relative_range",
    "relative_standard_deviation",
    "variance_to_mean_ratio",
]

PercentilesDefault = [10, 25, 50, 75, 90]

defaultDispersion = [
    "range",
    "population_variance",
    "sample_variance",
    "population_standard_deviation",
    "sample_standard_deviation",
]

ShapeLiteral = Literal[
    "skewness",
    "adjusted_skewness",
    "bowley_skewness",
    "kelly_skewness",
    "pearson_skewness",
    "kurtosis",
    "excess_kurtosis",
    "symmetry",
]

ShapeDefault = [
    "skewness",
    "adjusted_skewness",
    "bowley_skewness",
    "kelly_skewness",
    "pearson_skewness",
    "kurtosis",
    "excess_kurtosis",
    "symmetry",
]

FrequencyLiteral = Literal[
    "auto",
    "none",
    "equal_width",
    "custom",
]

OuterlierLiteral = Literal[
    "iqr",
    "extreme_iqr",
    "z_score",
    "modified_z_score",
]

OutlierDefault = [
    "iqr",
    "extreme_iqr",
    "z_score",
    "modified_z_score",
]

DistributionLiteral = Literal[
    "shapiro_wilk",
    "skew_test",
    "kurtosis_test",
    "dagostino_pearson",
    "jarque_bera",
]

DistributionDefault = [
    "shapiro_wilk",
    "skew_test",
    "kurtosis_test",
    "dagostino_pearson",
    "jarque_bera",
]

PlotsLiteral = Literal[
    "histogram",
    "box_plot",
    "density_plot",
    "violin_plot",
    "qq_plot",
    "ecdf_plot",
    "frequency_polygon",
    "density_plot",
    "stem_and_leaf_plot",
    "dot_plot",
    "violin_plot",
    "qq_plot",
    "ecdf_plot",                                     
]

PlotsDefault = [
    "histogram",
    "box_plot",
    "density_plot",
    "violin_plot",
    "qq_plot",
    "ecdf_plot",
    "frequency_polygon",
    "density_plot",
    "stem_and_leaf_plot",
    "dot_plot",
    "violin_plot",
    "qq_plot",
    "ecdf_plot",                                     
]

InterpretationLiteral = Literal[
    "basic",
    "standard",
    "detailed",
]

StatisticalMethodLiteral = Literal[
    "linear",
    "logarithmic",
    "exponential",
    "lower",
    "higher",
    "midpoint",
    "nearest",
]
# --------------------------------------------------
# Base configuration
# --------------------------------------------------

class BaseRequestModel(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        validate_assignment=True,
    )


# --------------------------------------------------
# Dataset metadata
# --------------------------------------------------

class VariableMetadata(BaseRequestModel):
    variable_name: str | None = None
    variable_label: str | None = None
    variable_type: VariableTypeLiteral = "auto"
    measurement_scale: MeasurementScaleLiteral = "unknown"
    unit: str | None = None
    description: str | None = None


# --------------------------------------------------
# Dataset input
# --------------------------------------------------

class DatasetRequest(BaseRequestModel):
    data: list[float | str | None] = Field(
        min_length=1,
        description="Observations to analyze."
    )

    weights: list[float] | None = None

    metadata: VariableMetadata = Field(default_factory=VariableMetadata)

    @model_validator(mode="after")
    def validate_weights(self):
        if self.weights is not None:
            if len(self.weights) != len(self.data):
                raise ValueError(
                    "Weights must have the same length as data."
                )

            if any(w < 0 for w in self.weights):
                raise ValueError("Weights cannot be negative.")

        return self


# --------------------------------------------------
# Location configuration
# --------------------------------------------------

class LocationConfig(BaseRequestModel):
    enabled: bool = True

    measures: list[LocationLiteral] = Field(default_factory=lambda: defaultLocation)

    trim_percentage: float = Field(
        default=0.10,
        ge=0,
        lt=0.5,
    )


# --------------------------------------------------
# Position configuration
# --------------------------------------------------

class PositionConfig(BaseRequestModel):
    enabled: bool = True

    quartiles: bool = True
    deciles: bool = True
    percentiles: bool = True
    quantiles: bool = True
    quintiles: bool = True
    tertiles: bool = True

    requested_percentiles: list[int] = Field(
        default_factory=lambda: defaultPercentiles
    )

    requested_quantiles: int = Field(
        default=4,
        ge=2,
        le=100,
    )

    percentile_rank: bool = True
    z_scores: bool = True
    five_number_summary: bool = True


# --------------------------------------------------
# Dispersion configuration
# --------------------------------------------------

class DispersionConfig(BaseRequestModel):
    enabled: bool = True

    measures: list[DispersionLiteral] = Field(default_factory=lambda: defaultDispersion)


# --------------------------------------------------
# Shape configuration
# --------------------------------------------------

class ShapeConfig(BaseRequestModel):
    enabled: bool = True

    measures: list[ShapeLiteral] = Field(default_factory=lambda: defaultShape)


# --------------------------------------------------
# Frequency configuration
# --------------------------------------------------

class FrequencyConfig(BaseRequestModel):
    enabled: bool = True

    include_frequency_table: bool = True
    include_relative_frequency: bool = True
    include_cumulative_frequency: bool = True

    grouping: FrequencyLiteral = "auto"

    number_of_bins: int | None = Field(
        default=None,
        ge=1,
    )

    class_intervals: list[float] | None = None


# --------------------------------------------------
# Data quality configuration
# --------------------------------------------------

class DataQualityConfig(BaseRequestModel):
    enabled: bool = True

    check_missing: bool = True
    check_duplicates: bool = True
    check_infinite: bool = True
    check_zero: bool = True
    check_negative: bool = True
    check_positive: bool = True
    check_invalid: bool = True


# --------------------------------------------------
# Outlier configuration
# --------------------------------------------------

class OutlierConfig(BaseRequestModel):
    enabled: bool = True

    methods: list[OutlierLiteral] = Field(default_factory=lambda: defaultOutlier)

    iqr_multiplier: float = Field(
        default=1.5,
        gt=0,
    )

    extreme_iqr_multiplier: float = Field(
        default=3.0,
        gt=0,
    )

    z_score_threshold: float = Field(
        default=3.0,
        gt=0,
    )

    modified_z_score_threshold: float = Field(
        default=3.5,
        gt=0,
    )


# --------------------------------------------------
# Distribution diagnostics configuration
# --------------------------------------------------

class DistributionConfig(BaseRequestModel):
    enabled: bool = True

    normality_tests: list[DistributionLiteral] = Field(default_factory=lambda: defaultDistribution)

    significance_level: float = Field(
        default=0.05,
        gt=0,
        lt=1,
    )

    include_density_estimation: bool = True
    include_empirical_distribution: bool = True
    include_histogram: bool = True


# --------------------------------------------------
# Visualization configuration
# --------------------------------------------------

class VisualizationConfig(BaseRequestModel):
    enabled: bool = True

    plots: list[PlotsLiteral] = Field(default_factory=lambda: defaultPlots)

    include_data_points: bool = True
    include_annotations: bool = True

    histogram_bins: int = Field(
        default=10,
        ge=1,
        le=500,
    )


# --------------------------------------------------
# Interpretation configuration
# --------------------------------------------------

class InterpretationConfig(BaseRequestModel):
    enabled: bool = True

    detail_level: InterpretationLiteral = "detailed"

    include_formulas: bool = True
    include_methodology: bool = True
    include_assumptions: bool = True
    include_limitations: bool = True


# --------------------------------------------------
# Statistical method configuration
# --------------------------------------------------

class StatisticalMethodConfig(BaseRequestModel):
    percentile_method: StatisticalMethodLiteral = "linear"

    variance_ddof: Literal[0, 1] = 1

    skewness_bias_corrected: bool = True

    kurtosis_fisher: bool = True

    confidence_level: float = Field(
        default=0.95,
        gt=0,
        lt=1,
    )


# --------------------------------------------------
# Main descriptive statistics request
# --------------------------------------------------

class DescriptiveStatisticsRequest(BaseRequestModel):

    dataset: DatasetRequest

    location: LocationConfig = Field(
        default_factory=LocationConfig
    )

    position: PositionConfig = Field(
        default_factory=PositionConfig
    )

    dispersion: DispersionConfig = Field(
        default_factory=DispersionConfig
    )

    shape: ShapeConfig = Field(
        default_factory=ShapeConfig
    )

    distribution: DistributionConfig = Field(
        default_factory=DistributionConfig
    )

    frequency: FrequencyConfig = Field(
        default_factory=FrequencyConfig
    )

    data_quality: DataQualityConfig = Field(
        default_factory=DataQualityConfig
    )
    outliers: OutlierConfig = Field(
        default_factory=OutlierConfig
    )

    visualizations: VisualizationConfig = Field(
        default_factory=VisualizationConfig
    )

    interpretation: InterpretationConfig = Field(
        default_factory=InterpretationConfig
    )

    methods: StatisticalMethodConfig = Field(
        default_factory=StatisticalMethodConfig
    )