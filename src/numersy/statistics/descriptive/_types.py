from typing import Literal, TypeAlias


# ============================================================
# Statistical Categories and Measures
# ============================================================

StatisticsLiteral: TypeAlias = Literal[
    # Categories
    "location",
    "position",
    "dispersion",
    "shape",
    "frequency",
    "distribution",
    "data_quality",
    "outliers",
    "visualizations",
    "interpretation",

    # Location
    "mean",
    "mean_ci",
    "median",
    "median_ci",
    "mode",
    "geometric_mean",
    "harmonic_mean",
    "weighted_mean",
    "trimmed_mean",
    "winsorized_mean",
    "midrange",
    
    # Position
    "minimum",
    "maximum",
    "quartiles",
    "deciles",
    "percentiles",
    "quantiles",
    "quintiles",
    "tertiles",
    "five_number",

    # Dispersion
    "range",
    "population_variance",
    "sample_variance",
    "variance_ci",
    "population_standard_deviation",
    "sample_standard_deviation",
    "standard_deviation_ci",
    "coefficient_of_variation",
    "standard_error_of_mean",
    "interquartile_range",
    "quartile_deviation",
    "sum_of_squared_deviations",
    "relative_range",
    "relative_standard_deviation",
    "variance_to_mean_ratio",
    "mean_absolute_deviation",
    "median_absolute_deviation",

    # Shape
    "skewness",
    "adjusted_skewness",
    "bowley_skewness",
    "kelly_skewness",
    "pearson_skewness",
    "kurtosis",
    "excess_kurtosis",
    "symmetry",
    
    # Frequency
    "frequency_distribution",
    "relative_frequency",
    "cumulative_frequency",
]


# ============================================================
# Data Quality
# ============================================================

DataQualityLiteral: TypeAlias = Literal[
    "missing",
    "duplicate",
    "infinite",
    "zero",
    "negative",
    "positive",
]


# ============================================================
# Outlier Detection
# ============================================================

OutlierLiteral: TypeAlias = Literal[
    "outliers_iqr",
    "outliers_extreme_iqr",
    "outliers_z_score",
    "outliers_modified_z_score",
]


# ============================================================
# Distribution
# ============================================================

DistributionLiteral: TypeAlias = Literal[    
    "normality",
    "skewness_test",
    "kurtosis_test",
    "shapiro_wilk",
    "dagostino_pearson",
    "jarque_bera",
]

# ============================================================
# Visualization
# ============================================================

VisualizationLiteral: TypeAlias = Literal[
    "histogram",
    "box_plot",
    "density_plot",
    "violin_plot",
    "qq_plot",
    "ecdf_plot",
    "frequency_polygon",
    "stem_and_leaf_plot",
    "dot_plot",
]


# ============================================================
# Quantile and Percentile Methods
# ============================================================

QuantileMethodLiteral: TypeAlias = Literal[
    "linear",
    "lower",
    "higher",
    "midpoint",
    "nearest",
]


# ============================================================
# Mathematical Transformation Methods
# ============================================================

TransformationMethodLiteral: TypeAlias = Literal[
    "linear",
    "logarithmic",
    "exponential",
]