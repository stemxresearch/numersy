"""
Descriptive statistical calculations.

This module implements statistical measures, data-quality checks,
outlier detection, distribution tests, and visualization data
generation for NUMERSY.
"""

from collections.abc import Sequence

import numpy as np

from numersy._core.dependencies import require_dependency


# ============================================================
# Shared Helpers
# ============================================================

def _get_config(config, name, default):
    """Get a configuration value, supporting objects and dictionaries."""
    if config is None:
        return default

    if isinstance(config, dict):
        return config.get(name, default)

    return getattr(config, name, default)


def _round_value(value, output=None):
    """Round a numerical value using the configured decimal precision."""
    decimals = _get_config(output, "decimals", 4)

    if isinstance(value, (float, np.floating)):
        if not np.isfinite(value):
            return None
        return round(float(value), decimals)

    if isinstance(value, (int, np.integer)):
        return int(value)

    return value


def _round_result(result, output=None):
    """Recursively round numerical values in a result."""
    if isinstance(result, dict):
        return {
            key: _round_result(value, output)
            for key, value in result.items()
        }

    if isinstance(result, list):
        return [_round_result(value, output) for value in result]

    if isinstance(result, tuple):
        return tuple(_round_result(value, output) for value in result)

    if isinstance(result, (float, int, np.floating, np.integer)):
        return _round_value(result, output)

    return result


def _as_array(data):
    """Convert input to a one-dimensional floating-point array."""
    x = np.asarray(data, dtype=float)

    if x.ndim != 1:
        raise ValueError("Statistical calculations require one-dimensional data.")

    if x.size == 0:
        raise ValueError("At least one numerical observation is required.")

    if not np.all(np.isfinite(x)):
        raise ValueError(
            "Statistical calculations require finite observations. "
            "Apply the configured NaN and infinity policies first."
        )

    return x


def _quantile(x, q, computation=None):
    """Calculate quantiles using the configured quantile method."""
    method = _get_config(computation, "quantile_method", "linear")

    return np.quantile(x, q, method=method)


def _confidence_level(computation=None):
    """Get the configured confidence level."""
    return _get_config(computation, "confidence_level", 0.95)


def _alternative(computation=None):
    """Get the configured test alternative."""
    return _get_config(computation, "alternative", "two-sided")


def _not_applicable(reason):
    """Create a standard result for an unavailable calculation."""
    return {
        "status": "not_applicable",
        "reason": reason,
    }


def _confidence_interval(statistic, standard_error, df, computation=None):
    """Calculate a Student's t confidence interval."""
    require_dependency(
        "SciPy",
        import_name="scipy.stats",
        feature="Confidence intervals",
    )

    from scipy import stats

    confidence = _confidence_level(computation)
    alpha = 1.0 - confidence
    critical = stats.t.ppf(1.0 - alpha / 2.0, df)

    margin = critical * standard_error

    return {
        "lower": float(statistic - margin),
        "upper": float(statistic + margin),
        "confidence_level": float(confidence),
    }


def _test_result(test, method=None):
    """Standardize a statistical hypothesis-test result."""
    result = {
        "statistic": float(test.statistic),
        "p_value": float(test.pvalue),
    }

    if method is not None:
        result["method"] = method

    return result


# ============================================================
# Location
# ============================================================

def calculate_location(
    data,
    requested,
    computation=None,
    output=None,
):
    """Calculate measures of statistical location."""
    x = _as_array(data)

    n = len(x)
    mean = float(np.mean(x))
    median = float(np.median(x))

    result = {}

    if "mean" in requested:
        result["mean"] = mean

    if "mean_ci" in requested:
        if n < 2:
            result["mean_ci"] = _not_applicable(
                "At least two observations are required."
            )
        else:
            standard_error = float(np.std(
                x,
                ddof=1,
            ) / np.sqrt(n))

            result["mean_ci"] = _confidence_interval(
                mean,
                standard_error,
                n - 1,
                computation,
            )

    if "median" in requested:
        result["median"] = median

    if "median_ci" in requested:
        result["median_ci"] = _not_applicable(
            "A nonparametric median confidence interval has not "
            "been implemented."
        )

    if "mode" in requested:
        values, counts = np.unique(x, return_counts=True)
        maximum = np.max(counts)

        modes = values[counts == maximum]

        result["mode"] = {
            "values": modes.tolist(),
            "frequency": int(maximum),
        }

    if "geometric_mean" in requested:
        if np.any(x <= 0):
            result["geometric_mean"] = _not_applicable(
                "Geometric mean requires strictly positive observations."
            )
        else:
            result["geometric_mean"] = float(
                np.exp(np.mean(np.log(x)))
            )

    if "harmonic_mean" in requested:
        if np.any(x <= 0):
            result["harmonic_mean"] = _not_applicable(
                "Harmonic mean requires strictly positive observations."
            )
        else:
            result["harmonic_mean"] = float(
                n / np.sum(1.0 / x)
            )

    if "weighted_mean" in requested:
        result["weighted_mean"] = _not_applicable(
            "Weighted mean requires observation weights. "
            "The current calculation interface does not accept weights."
        )

    if "trimmed_mean" in requested:
        proportion = 0.10
        sorted_x = np.sort(x)
        trim_count = int(np.floor(n * proportion))

        if 2 * trim_count >= n:
            result["trimmed_mean"] = _not_applicable(
                "Insufficient observations for 10% trimming."
            )
        else:
            trimmed = sorted_x[trim_count:n - trim_count]
            result["trimmed_mean"] = float(np.mean(trimmed))

    if "winsorized_mean" in requested:
        proportion = 0.10
        sorted_x = np.sort(x)
        trim_count = int(np.floor(n * proportion))

        if 2 * trim_count >= n:
            result["winsorized_mean"] = _not_applicable(
                "Insufficient observations for 10% winsorization."
            )
        else:
            winsorized = sorted_x.copy()

            if trim_count:
                winsorized[:trim_count] = sorted_x[trim_count]
                winsorized[-trim_count:] = sorted_x[-trim_count - 1]

            result["winsorized_mean"] = float(np.mean(winsorized))

    if "midrange" in requested:
        result["midrange"] = float(
            (np.min(x) + np.max(x)) / 2.0
        )

    return _round_result(result, output)


# ============================================================
# Position
# ============================================================

def calculate_position(
    data,
    requested,
    computation=None,
    output=None,
):
    """Calculate measures of statistical position."""
    x = _as_array(data)

    result = {}

    if "minimum" in requested:
        result["minimum"] = float(np.min(x))

    if "maximum" in requested:
        result["maximum"] = float(np.max(x))

    if "quartiles" in requested:
        result["quartiles"] = {
            "q1": float(_quantile(x, 0.25, computation)),
            "q2": float(_quantile(x, 0.50, computation)),
            "q3": float(_quantile(x, 0.75, computation)),
        }

    if "deciles" in requested:
        values = _quantile(
            x,
            np.arange(0.1, 1.0, 0.1),
            computation,
        )

        result["deciles"] = {
            f"d{i}": float(value)
            for i, value in enumerate(values, start=1)
        }

    if "percentiles" in requested:
        values = _quantile(
            x,
            np.arange(0.01, 1.0, 0.01),
            computation,
        )

        result["percentiles"] = {
            f"p{i}": float(value)
            for i, value in enumerate(values, start=1)
        }

    if "quantiles" in requested:
        values = _quantile(
            x,
            np.linspace(0.0, 1.0, 5),
            computation,
        )

        result["quantiles"] = {
            f"q{i}": float(value)
            for i, value in enumerate(values)
        }

    if "quintiles" in requested:
        values = _quantile(
            x,
            np.arange(0.2, 1.0, 0.2),
            computation,
        )

        result["quintiles"] = {
            f"q{i}": float(value)
            for i, value in enumerate(values, start=1)
        }

    if "tertiles" in requested:
        values = _quantile(
            x,
            [1 / 3, 2 / 3],
            computation,
        )

        result["tertiles"] = {
            "t1": float(values[0]),
            "t2": float(values[1]),
        }

    if "five_number" in requested:
        values = _quantile(
            x,
            [0.0, 0.25, 0.50, 0.75, 1.0],
            computation,
        )

        result["five_number"] = {
            "minimum": float(values[0]),
            "q1": float(values[1]),
            "median": float(values[2]),
            "q3": float(values[3]),
            "maximum": float(values[4]),
        }

    return _round_result(result, output)


# ============================================================
# Dispersion
# ============================================================

def calculate_dispersion(
    data,
    requested,
    computation=None,
    output=None,
):
    """Calculate measures of statistical dispersion."""
    x = _as_array(data)

    n = len(x)
    mean = float(np.mean(x))
    median = float(np.median(x))

    ddof = _get_config(computation, "ddof", 1)

    result = {}

    q1, q3 = _quantile(x, [0.25, 0.75], computation)
    iqr = float(q3 - q1)

    if "range" in requested:
        result["range"] = float(np.max(x) - np.min(x))

    if "population_variance" in requested:
        result["population_variance"] = float(np.var(x, ddof=0))

    if "sample_variance" in requested:
        if n < 2:
            result["sample_variance"] = _not_applicable(
                "At least two observations are required."
            )
        else:
            result["sample_variance"] = float(np.var(x, ddof=1))

    if "variance_ci" in requested:
        if n < 2:
            result["variance_ci"] = _not_applicable(
                "At least two observations are required."
            )
        else:
            require_dependency(
                "SciPy",
                import_name="scipy.stats",
                feature="Variance confidence intervals",
            )

            from scipy import stats

            variance = float(np.var(x, ddof=1))
            df = n - 1
            alpha = 1.0 - _confidence_level(computation)

            result["variance_ci"] = {
                "lower": float(
                    df * variance /
                    stats.chi2.ppf(1 - alpha / 2, df)
                ),
                "upper": float(
                    df * variance /
                    stats.chi2.ppf(alpha / 2, df)
                ),
                "confidence_level": float(
                    _confidence_level(computation)
                ),
            }

    if "population_standard_deviation" in requested:
        result["population_standard_deviation"] = float(
            np.std(x, ddof=0)
        )

    if "sample_standard_deviation" in requested:
        if n < 2:
            result["sample_standard_deviation"] = _not_applicable(
                "At least two observations are required."
            )
        else:
            result["sample_standard_deviation"] = float(
                np.std(x, ddof=1)
            )

    if "standard_deviation_ci" in requested:
        if n < 2:
            result["standard_deviation_ci"] = _not_applicable(
                "At least two observations are required."
            )
        else:
            variance_ci = calculate_dispersion(
                x,
                ["variance_ci"],
                computation,
                None,
            )["variance_ci"]

            if variance_ci.get("status") == "not_applicable":
                result["standard_deviation_ci"] = variance_ci
            else:
                result["standard_deviation_ci"] = {
                    "lower": float(np.sqrt(variance_ci["lower"])),
                    "upper": float(np.sqrt(variance_ci["upper"])),
                    "confidence_level": variance_ci["confidence_level"],
                }

    if "coefficient_of_variation" in requested:
        standard_deviation = float(np.std(x, ddof=1)) if n > 1 else None

        if mean == 0:
            result["coefficient_of_variation"] = _not_applicable(
                "Coefficient of variation is undefined when the mean is zero."
            )
        elif standard_deviation is None:
            result["coefficient_of_variation"] = _not_applicable(
                "At least two observations are required."
            )
        else:
            result["coefficient_of_variation"] = float(
                standard_deviation / abs(mean)
            )

    if "standard_error_of_mean" in requested:
        if n < 2:
            result["standard_error_of_mean"] = _not_applicable(
                "At least two observations are required."
            )
        else:
            result["standard_error_of_mean"] = float(
                np.std(x, ddof=1) / np.sqrt(n)
            )

    if "interquartile_range" in requested:
        result["interquartile_range"] = iqr

    if "quartile_deviation" in requested:
        result["quartile_deviation"] = iqr / 2.0

    if "sum_of_squared_deviations" in requested:
        result["sum_of_squared_deviations"] = float(
            np.sum((x - mean) ** 2)
        )

    if "relative_range" in requested:
        data_range = float(np.max(x) - np.min(x))

        if mean == 0:
            result["relative_range"] = _not_applicable(
                "Relative range is undefined when the mean is zero."
            )
        else:
            result["relative_range"] = float(data_range / abs(mean))

    if "relative_standard_deviation" in requested:
        if n < 2:
            result["relative_standard_deviation"] = _not_applicable(
                "At least two observations are required."
            )
        elif mean == 0:
            result["relative_standard_deviation"] = _not_applicable(
                "Relative standard deviation is undefined when the mean is zero."
            )
        else:
            result["relative_standard_deviation"] = float(
                np.std(x, ddof=1) / abs(mean)
            )

    if "variance_to_mean_ratio" in requested:
        if mean == 0:
            result["variance_to_mean_ratio"] = _not_applicable(
                "Variance-to-mean ratio is undefined when the mean is zero."
            )
        else:
            result["variance_to_mean_ratio"] = float(
                np.var(x, ddof=1 if n > 1 else 0) / abs(mean)
            )

    if "mean_absolute_deviation" in requested:
        result["mean_absolute_deviation"] = float(
            np.mean(np.abs(x - mean))
        )

    if "median_absolute_deviation" in requested:
        result["median_absolute_deviation"] = float(
            np.median(np.abs(x - median))
        )

    return _round_result(result, output)


# ============================================================
# Shape
# ============================================================

def calculate_shape(
    data,
    requested,
    computation=None,
    output=None,
):
    """Calculate measures of distribution shape."""
    x = _as_array(data)

    n = len(x)
    mean = float(np.mean(x))
    median = float(np.median(x))

    standard_deviation = float(np.std(x, ddof=0))

    result = {}

    if standard_deviation == 0:
        for name in requested:
            result[name] = _not_applicable(
                "Shape measures are undefined for constant data."
            )

        return result

    q1, q2, q3 = _quantile(
        x,
        [0.25, 0.50, 0.75],
        computation,
    )

    if "skewness" in requested or "adjusted_skewness" in requested:
        require_dependency(
            "SciPy",
            import_name="scipy.stats",
            feature="Skewness calculations",
        )

        from scipy import stats

        if "skewness" in requested:
            result["skewness"] = float(
                stats.skew(x, bias=True)
            )

        if "adjusted_skewness" in requested:
            if n < 3:
                result["adjusted_skewness"] = _not_applicable(
                    "At least three observations are required."
                )
            else:
                result["adjusted_skewness"] = float(
                    stats.skew(x, bias=False)
                )

    if "bowley_skewness" in requested:
        denominator = float(q3 - q1)

        if denominator == 0:
            result["bowley_skewness"] = _not_applicable(
                "Bowley skewness is undefined when Q3 equals Q1."
            )
        else:
            result["bowley_skewness"] = float(
                (q3 + q1 - 2 * q2) / denominator
            )

    if "kelly_skewness" in requested:
        p10, p50, p90 = _quantile(
            x,
            [0.10, 0.50, 0.90],
            computation,
        )

        denominator = float(p90 - p10)

        if denominator == 0:
            result["kelly_skewness"] = _not_applicable(
                "Kelly skewness is undefined when P90 equals P10."
            )
        else:
            result["kelly_skewness"] = float(
                (p90 + p10 - 2 * p50) / denominator
            )

    if "pearson_skewness" in requested:
        mode_values, mode_counts = np.unique(
            x,
            return_counts=True,
        )
        mode = float(mode_values[np.argmax(mode_counts)])

        result["pearson_skewness"] = float(
            (mean - mode) / standard_deviation
        )

    if "kurtosis" in requested or "excess_kurtosis" in requested:
        require_dependency(
            "SciPy",
            import_name="scipy.stats",
            feature="Kurtosis calculations",
        )

        from scipy import stats

        if "kurtosis" in requested:
            result["kurtosis"] = float(
                stats.kurtosis(x, fisher=False, bias=True)
            )

        if "excess_kurtosis" in requested:
            result["excess_kurtosis"] = float(
                stats.kurtosis(x, fisher=True, bias=True)
            )

    if "symmetry" in requested:
        skewness = float(
            np.mean(((x - mean) / standard_deviation) ** 3)
        )

        result["symmetry"] = {
            "is_symmetric": bool(np.isclose(skewness, 0.0, atol=0.1)),
            "skewness": skewness,
            "interpretation": (
                "Approximately symmetric"
                if np.isclose(skewness, 0.0, atol=0.1)
                else "Asymmetric"
            ),
        }

    return _round_result(result, output)


# ============================================================
# Frequency Distribution
# ============================================================

def calculate_frequency(
    data,
    requested,
    computation=None,
    output=None,
):
    """Calculate requested frequency distributions."""
    x = _as_array(data)

    unique, counts = np.unique(x, return_counts=True)
    total = int(len(x))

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

    return _round_result(result, output)


# ============================================================
# Data Quality
# ============================================================

def calculate_data_quality(
    data,
    requested,
    computation=None,
    output=None,
):
    """Calculate requested data-quality measures.

    Pass the original, uncleaned input so missing and infinite
    observations can be detected.
    """
    x = np.asarray(data)

    if x.ndim != 1:
        raise ValueError("Data-quality calculations require one-dimensional data.")

    numeric = np.asarray(x, dtype=float)

    finite = np.isfinite(numeric)
    valid = numeric[finite]

    result = {}

    if "missing" in requested:
        missing = np.isnan(numeric)

        result["missing"] = {
            "count": int(np.sum(missing)),
            "percentage": float(np.mean(missing) * 100),
            "indices": np.flatnonzero(missing).tolist(),
        }

    if "duplicate" in requested:
        _, counts = np.unique(valid, return_counts=True)
        duplicate_count = int(np.sum(counts[counts > 1] - 1))

        result["duplicate"] = {
            "count": duplicate_count,
            "percentage": float(
                duplicate_count / len(numeric) * 100
            ) if len(numeric) else 0.0,
        }

    if "infinite" in requested:
        infinite = np.isinf(numeric)

        result["infinite"] = {
            "count": int(np.sum(infinite)),
            "positive": int(np.sum(np.isposinf(numeric))),
            "negative": int(np.sum(np.isneginf(numeric))),
            "indices": np.flatnonzero(infinite).tolist(),
        }

    if "zero" in requested:
        zeros = valid == 0

        result["zero"] = {
            "count": int(np.sum(zeros)),
            "percentage": float(
                np.mean(zeros) * 100
            ) if len(valid) else 0.0,
        }

    if "negative" in requested:
        negative = valid < 0

        result["negative"] = {
            "count": int(np.sum(negative)),
            "percentage": float(
                np.mean(negative) * 100
            ) if len(valid) else 0.0,
        }

    if "positive" in requested:
        positive = valid > 0

        result["positive"] = {
            "count": int(np.sum(positive)),
            "percentage": float(
                np.mean(positive) * 100
            ) if len(valid) else 0.0,
        }

    return _round_result(result, output)


# ============================================================
# Outlier Detection
# ============================================================

def calculate_outliers(
    data,
    requested,
    computation=None,
    output=None,
):
    """Detect outliers using registered detection methods."""
    x = _as_array(data)

    n = len(x)
    mean = float(np.mean(x))
    standard_deviation = float(np.std(x, ddof=0))
    median = float(np.median(x))

    q1, q3 = _quantile(x, [0.25, 0.75], computation)
    iqr = float(q3 - q1)

    result = {}

    def build_outlier_result(mask, lower=None, upper=None, scores=None):
        indices = np.flatnonzero(mask)

        item = {
            "count": int(len(indices)),
            "percentage": float(len(indices) / n * 100),
            "indices": indices.tolist(),
            "values": x[indices].tolist(),
        }

        if lower is not None:
            item["lower_bound"] = float(lower)

        if upper is not None:
            item["upper_bound"] = float(upper)

        if scores is not None:
            item["scores"] = scores[indices].tolist()

        return item

    if "outliers_iqr" in requested:
        lower = q1 - 1.5 * iqr
        upper = q3 + 1.5 * iqr

        mask = (x < lower) | (x > upper)

        result["outliers_iqr"] = build_outlier_result(
            mask,
            lower,
            upper,
        )

    if "outliers_extreme_iqr" in requested:
        lower = q1 - 3.0 * iqr
        upper = q3 + 3.0 * iqr

        mask = (x < lower) | (x > upper)

        result["outliers_extreme_iqr"] = build_outlier_result(
            mask,
            lower,
            upper,
        )

    if "outliers_z_score" in requested:
        if standard_deviation == 0:
            result["outliers_z_score"] = _not_applicable(
                "Z-scores are undefined for constant data."
            )
        else:
            scores = (x - mean) / standard_deviation
            threshold = 3.0
            mask = np.abs(scores) > threshold

            item = build_outlier_result(
                mask,
                scores=scores,
            )
            item["threshold"] = threshold

            result["outliers_z_score"] = item

    if "outliers_modified_z_score" in requested:
        mad = float(np.median(np.abs(x - median)))

        if mad == 0:
            result["outliers_modified_z_score"] = _not_applicable(
                "Modified Z-scores are undefined when the median "
                "absolute deviation is zero."
            )
        else:
            scores = 0.6745 * (x - median) / mad
            threshold = 3.5
            mask = np.abs(scores) > threshold

            item = build_outlier_result(
                mask,
                scores=scores,
            )
            item["threshold"] = threshold

            result["outliers_modified_z_score"] = item

    return _round_result(result, output)


# ============================================================
# Distribution Tests
# ============================================================

def calculate_distribution(
    data,
    requested,
    computation=None,
    output=None,
):
    """Perform registered distribution and normality tests."""
    x = _as_array(data)

    require_dependency(
        "SciPy",
        import_name="scipy.stats",
        feature="Distribution tests",
    )

    from scipy import stats

    result = {}

    for name in requested:

        if name == "normality":
            if len(x) < 8:
                result[name] = _not_applicable(
                    "At least 8 observations are required."
                )
            else:
                test = stats.normaltest(x)
                result[name] = _test_result(
                    test,
                    "D'Agostino-Pearson",
                )

        elif name == "skewness_test":
            if len(x) < 8:
                result[name] = _not_applicable(
                    "At least 8 observations are required."
                )
            else:
                test = stats.skewtest(x)
                result[name] = _test_result(test)

        elif name == "kurtosis_test":
            if len(x) < 20:
                result[name] = _not_applicable(
                    "At least 20 observations are required."
                )
            else:
                test = stats.kurtosistest(x)
                result[name] = _test_result(test)

        elif name == "shapiro_wilk":
            if len(x) < 3 or len(x) > 5000:
                result[name] = _not_applicable(
                    "Shapiro-Wilk is supported here for 3–5000 observations."
                )
            else:
                test = stats.shapiro(x)
                result[name] = _test_result(
                    test,
                    "Shapiro-Wilk",
                )

        elif name == "dagostino_pearson":
            if len(x) < 8:
                result[name] = _not_applicable(
                    "At least 8 observations are required."
                )
            else:
                test = stats.normaltest(x)
                result[name] = _test_result(
                    test,
                    "D'Agostino-Pearson",
                )

        elif name == "jarque_bera":
            if len(x) < 2:
                result[name] = _not_applicable(
                    "At least two observations are required."
                )
            else:
                test = stats.jarque_bera(x)
                result[name] = _test_result(
                    test,
                    "Jarque-Bera",
                )

    return _round_result(result, output)


# ============================================================
# Visualization Data
# ============================================================

def calculate_histogram(data, bins="auto"):
    """Generate histogram data."""
    x = _as_array(data)

    counts, edges = np.histogram(x, bins=bins)

    return {
        "type": "histogram",
        "counts": counts.tolist(),
        "bin_edges": edges.tolist(),
        "bin_centers": (
            (edges[:-1] + edges[1:]) / 2
        ).tolist(),
        "bin_widths": np.diff(edges).tolist(),
    }


def calculate_box_plot(data, computation=None):
    """Generate box-plot summary data."""
    x = _as_array(data)

    q1, median, q3 = _quantile(
        x,
        [0.25, 0.50, 0.75],
        computation,
    )

    iqr = float(q3 - q1)

    lower_fence = float(q1 - 1.5 * iqr)
    upper_fence = float(q3 + 1.5 * iqr)

    outliers = x[(x < lower_fence) | (x > upper_fence)]

    whisker_values = x[
        (x >= lower_fence) & (x <= upper_fence)
    ]

    return {
        "type": "box_plot",
        "minimum": float(np.min(x)),
        "q1": float(q1),
        "median": float(median),
        "q3": float(q3),
        "maximum": float(np.max(x)),
        "lower_whisker": float(np.min(whisker_values)),
        "upper_whisker": float(np.max(whisker_values)),
        "lower_fence": lower_fence,
        "upper_fence": upper_fence,
        "outliers": outliers.tolist(),
    }


def calculate_qq_plot(data):
    """Generate normal quantile-quantile plot data."""
    x = np.sort(_as_array(data))

    require_dependency(
        "SciPy",
        import_name="scipy.stats",
        feature="Q-Q plot",
    )

    from scipy import stats

    theoretical, ordered = stats.probplot(
        x,
        dist="norm",
        fit=False,
    )

    return {
        "type": "qq_plot",
        "theoretical_quantiles": np.asarray(theoretical).tolist(),
        "sample_quantiles": np.asarray(ordered).tolist(),
    }


def calculate_ecdf_plot(data):
    """Generate empirical cumulative distribution function data."""
    x = np.sort(_as_array(data))

    n = len(x)

    values, counts = np.unique(x, return_counts=True)
    cumulative = np.cumsum(counts) / n

    return {
        "type": "ecdf_plot",
        "x": values.tolist(),
        "y": cumulative.tolist(),
    }


def calculate_frequency_polygon(data, bins="auto"):
    """Generate frequency polygon data."""
    histogram = calculate_histogram(data, bins=bins)

    return {
        "type": "freq_polygon",
        "x": histogram["bin_centers"],
        "y": histogram["counts"],
    }


def calculate_density_plot(data, points=200):
    """Generate kernel density estimation data."""
    x = _as_array(data)

    require_dependency(
        "SciPy",
        import_name="scipy.stats",
        feature="Density plot",
    )

    from scipy.stats import gaussian_kde

    if len(x) < 2 or np.std(x) == 0:
        return _not_applicable(
            "Density estimation requires at least two non-constant observations."
        )

    kde = gaussian_kde(x)

    margin = 0.1 * (np.max(x) - np.min(x))

    grid = np.linspace(
        np.min(x) - margin,
        np.max(x) + margin,
        points,
    )

    density = kde(grid)

    return {
        "type": "density_plot",
        "x": grid.tolist(),
        "density": density.tolist(),
    }


def calculate_stem_leaf_plot(data):
    """Generate stem-and-leaf plot data."""
    x = _as_array(data)

    stems = {}

    for value in np.sort(x):
        stem = int(np.floor(value / 10))
        leaf = int(abs(value)) % 10

        stems.setdefault(stem, []).append(leaf)

    return {
        "type": "stem_leaf_plot",
        "stems": [
            {
                "stem": stem,
                "leaves": leaves,
            }
            for stem, leaves in sorted(stems.items())
        ],
        "key": "Stem represents tens; leaf represents units.",
    }


def calculate_dot_plot(data):
    """Generate dot-plot data."""
    x = _as_array(data)

    values, counts = np.unique(x, return_counts=True)

    return {
        "type": "dot_plot",
        "values": values.tolist(),
        "counts": counts.tolist(),
    }


def calculate_violin_plot(data, points=200):
    """Generate violin-plot density data."""
    density = calculate_density_plot(
        data,
        points=points,
    )

    if density.get("status") == "not_applicable":
        return density

    return {
        "type": "violin_plot",
        "x": density["x"],
        "density": density["density"],
        "summary": calculate_box_plot(data),
    }


def calculate_visualizations(
    data,
    requested,
    computation=None,
    output=None,
):
    """Generate data for all registered visualization types."""
    x = _as_array(data)

    result = {}

    dispatch = {
        "histogram": lambda: calculate_histogram(x),
        "box_plot": lambda: calculate_box_plot(x, computation),
        "qq_plot": lambda: calculate_qq_plot(x),
        "ecdf_plot": lambda: calculate_ecdf_plot(x),
        "freq_polygon": lambda: calculate_frequency_polygon(x),
        "density_plot": lambda: calculate_density_plot(x),
        "stem_leaf_plot": lambda: calculate_stem_leaf_plot(x),
        "dot_plot": lambda: calculate_dot_plot(x),
        "violin_plot": lambda: calculate_violin_plot(x),
    }

    for name in requested:
        if name not in dispatch:
            raise ValueError(
                f"Unsupported visualization: {name!r}"
            )

        result[name] = dispatch[name]()

    return _round_result(result, output)


# ============================================================
# Statistical Calculation Dispatcher
# ============================================================

def calculate_statistics(
    data,
    requested,
    computation=None,
    output=None,
):
    """Calculate requested statistical measures."""
    from ._registry import STATISTICS_REGISTRY

    measures = set(requested)

    result = {}

    dispatch = {
        "location": calculate_location,
        "position": calculate_position,
        "dispersion": calculate_dispersion,
        "shape": calculate_shape,
        "frequency": calculate_frequency,
    }

    for category, category_measures in STATISTICS_REGISTRY.items():
        selected = tuple(
            measure
            for measure in category_measures
            if measure in measures
        )

        if selected:
            result[category] = dispatch[category](
                data,
                selected,
                computation=computation,
                output=output,
            )

    return result