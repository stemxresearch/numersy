
import numpy as np


def calculate_box_plot(data):
    x = np.asarray(data, dtype=float)

    q1, median, q3 = np.percentile(x, [25, 50, 75])
    iqr = q3 - q1

    lower_fence = q1 - 1.5 * iqr
    upper_fence = q3 + 1.5 * iqr

    non_outliers = x[
        (x >= lower_fence) & (x <= upper_fence)
    ]

    outliers = x[
        (x < lower_fence) | (x > upper_fence)
    ]

    return {
        "type": "box_plot",
        "data": {
            "minimum": float(np.min(x)),
            "q1": float(q1),
            "median": float(median),
            "q3": float(q3),
            "maximum": float(np.max(x)),
            "lower_whisker": float(np.min(non_outliers)),
            "upper_whisker": float(np.max(non_outliers)),
            "interquartile_range": float(iqr),
            "lower_fence": float(lower_fence),
            "upper_fence": float(upper_fence),
            "outliers": [float(v) for v in outliers],
        },
    }
