
import numpy as np


def calculate_outliers(data, requested):
    x = np.asarray(data, dtype=float)
    result = {}

    q1, q3 = np.percentile(x, [25, 75])
    iqr = q3 - q1

    mean = float(np.mean(x))
    std = float(np.std(x, ddof=0))

    median = float(np.median(x))
    mad = float(np.median(np.abs(x - median)))

    for name in requested:

        if name == "iqr_outliers":
            lower = q1 - 1.5 * iqr
            upper = q3 + 1.5 * iqr

            mask = (x < lower) | (x > upper)

        elif name == "extreme_iqr_outliers":
            lower = q1 - 3.0 * iqr
            upper = q3 + 3.0 * iqr

            mask = (x < lower) | (x > upper)

        elif name == "z_score_outliers":
            if std == 0:
                mask = np.zeros(len(x), dtype=bool)
            else:
                scores = (x - mean) / std
                mask = np.abs(scores) > 3.0

        elif name == "modified_z_score_outliers":
            if mad == 0:
                mask = np.zeros(len(x), dtype=bool)
            else:
                scores = 0.67448975 * (x - median) / mad
                mask = np.abs(scores) > 3.5

        else:
            continue

        result[name] = {
            "values": [float(v) for v in x[mask]],
            "indices": np.flatnonzero(mask).tolist(),
            "count": int(np.sum(mask)),
        }

    return result