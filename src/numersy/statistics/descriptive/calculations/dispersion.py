
import math
import numpy as np


def calculate_dispersion(data, measures):
    """
    Calculate selected measures of statistical dispersion.

    This function computes measures of variability and spread for a
    numerical dataset. It supports range, population and sample
    variance, standard deviation, coefficient of variation, standard
    error of the mean, interquartile range, mean absolute deviation,
    and median absolute deviation.

    The function calculates the underlying statistics once and
    returns only the measures requested.

    Parameters
    ----------
    data : array_like
        One-dimensional collection of numerical observations.
        The input is converted to a NumPy array of floating-point
        values.

    measures : iterable of str
        Names of the dispersion measures to calculate. Supported
        values are:

        - ``"range"`` : Difference between the maximum and minimum
          observations.
        - ``"population_variance"`` : Variance calculated using
          the population denominator (N).
        - ``"sample_variance"`` : Unbiased sample variance calculated
          using the sample denominator (n - 1).
        - ``"population_standard_deviation"`` : Square root of the
          population variance.
        - ``"sample_standard_deviation"`` : Square root of the
          sample variance.
        - ``"coefficient_of_variation"`` : Population standard
          deviation expressed as a percentage of the absolute mean.
        - ``"standard_error_of_mean"`` : Sample standard deviation
          divided by the square root of the sample size.
        - ``"interquartile_range"`` : Difference between the third
          and first quartiles (Q3 - Q1).
        - ``"mean_absolute_deviation"`` : Mean absolute deviation
          from the arithmetic mean.
        - ``"median_absolute_deviation"`` : Median absolute
          deviation from the median.

    Returns
    -------
    dict
        Dictionary containing the requested dispersion measures,
        with measure names as keys and their calculated numerical
        values as values.

        Measures that cannot be calculated under the implemented
        conditions return ``None``. Specifically:

        - ``sample_variance`` and ``sample_standard_deviation``
          return ``None`` when fewer than two observations exist.
        - ``coefficient_of_variation`` returns ``None`` when the
          arithmetic mean is zero.
        - ``standard_error_of_mean`` returns ``None`` when fewer
          than two observations exist.

    Notes
    -----
    - Population variance uses ``ddof=0``.
    - Sample variance uses ``ddof=1``.
    - Quartiles are calculated using ``numpy.percentile`` with
      the default interpolation method.
    - The coefficient of variation uses the population standard
      deviation and the absolute arithmetic mean.
    - Mean absolute deviation is calculated around the arithmetic
      mean, not the median.
    - Median absolute deviation is calculated as the median of
      absolute deviations from the median. It is not multiplied
      by a normal-consistency scaling factor.

    Examples
    --------
    >>> data = [10, 20, 30, 40, 50]
    >>> measures = [
    ...     "range",
    ...     "population_variance",
    ...     "sample_variance",
    ...     "population_standard_deviation",
    ...     "interquartile_range",
    ...     "mean_absolute_deviation",
    ... ]
    >>> calculate_dispersion(data, measures)
    {
        'range': 40.0,
        'population_variance': 200.0,
        'sample_variance': 250.0,
        'population_standard_deviation': 14.142135623730951,
        'interquartile_range': 20.0,
        'mean_absolute_deviation': 12.0
    }

    See Also
    --------
    numpy.var : Calculate variance.
    numpy.std : Calculate standard deviation.
    numpy.percentile : Calculate percentiles.
    numpy.mean : Calculate arithmetic mean.
    numpy.median : Calculate median.

    """
    x = np.asarray(data, dtype=float)
    n = len(x)

    mean = float(np.mean(x))
    median = float(np.median(x))

    population_variance = float(np.var(x, ddof=0))
    sample_variance = (
        float(np.var(x, ddof=1)) if n >= 2 else None
    )

    population_std = math.sqrt(population_variance)
    sample_std = (
        math.sqrt(sample_variance)
        if sample_variance is not None else None
    )

    q1, q3 = np.percentile(x, [25, 75])

    result = {}

    for name in measures:
        if name == "range":
            result[name] = float(np.ptp(x))

        elif name == "population_variance":
            result[name] = population_variance

        elif name == "sample_variance":
            result[name] = sample_variance

        elif name == "population_standard_deviation":
            result[name] = population_std

        elif name == "sample_standard_deviation":
            result[name] = sample_std

        elif name == "coefficient_of_variation":
            result[name] = (
                float(population_std / abs(mean) * 100)
                if mean != 0 else None
            )

        elif name == "standard_error_of_mean":
            result[name] = (
                float(sample_std / math.sqrt(n))
                if sample_std is not None else None
            )

        elif name == "interquartile_range":
            result[name] = float(q3 - q1)

        elif name == "mean_absolute_deviation":
            result[name] = float(np.mean(np.abs(x - mean)))

        elif name == "median_absolute_deviation":
            result[name] = float(np.median(np.abs(x - median)))

    return result