
import math
import numpy as np


def calculate_shape(data, measures):
    x = np.asarray(data, dtype=float)
    n = len(x)

    mean = float(np.mean(x))
    deviations = x - mean

    m2 = float(np.mean(deviations ** 2))
    m3 = float(np.mean(deviations ** 3))
    m4 = float(np.mean(deviations ** 4))

    skewness = m3 / m2 ** 1.5 if m2 > 0 else None
    kurtosis = m4 / m2 ** 2 if m2 > 0 else None

    adjusted_skewness = (
        math.sqrt(n * (n - 1)) / (n - 2) * skewness
        if skewness is not None and n >= 3 else None
    )

    q1, median, q3 = np.percentile(x, [25, 50, 75])

    bowley_skewness = (
        float((q3 + q1 - 2 * median) / (q3 - q1))
        if q3 != q1 else None
    )

    result = {}

    for name in measures:
        if name == "skewness":
            result[name] = (
                float(skewness) if skewness is not None else None
            )

        elif name == "adjusted_skewness":
            result[name] = (
                float(adjusted_skewness)
                if adjusted_skewness is not None else None
            )

        elif name == "bowley_skewness":
            result[name] = bowley_skewness

        elif name == "kurtosis":
            result[name] = (
                float(kurtosis) if kurtosis is not None else None
            )

        elif name == "excess_kurtosis":
            result[name] = (
                float(kurtosis - 3)
                if kurtosis is not None else None
            )

    return result
