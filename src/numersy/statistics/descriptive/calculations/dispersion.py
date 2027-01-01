
import math
import numpy as np


def calculate_dispersion(data, measures):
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
