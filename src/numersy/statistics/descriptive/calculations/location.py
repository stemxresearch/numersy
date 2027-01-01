from collections import Counter
import numpy as np


def calculate_location(data, measures):
    """Location calculations."""
    x = np.asarray(data, dtype=float)
    result = {}

    for name in measures:
        if name == "mean":
            result[name] = float(np.mean(x))

        elif name == "median":
            result[name] = float(np.median(x))

        elif name == "mode":
            counts = Counter(x.tolist())
            maximum = max(counts.values())
            modes = sorted(
                value for value, count in counts.items()
                if count == maximum
            )
            result[name] = {
                "values": [float(v) for v in modes],
                "frequency": int(maximum),
                "unique_mode": len(modes) == 1,
            }

        elif name == "geometric_mean":
            result[name] = (
                float(np.exp(np.mean(np.log(x))))
                if np.all(x > 0) else None
            )

        elif name == "harmonic_mean":
            result[name] = (
                float(len(x) / np.sum(1.0 / x))
                if np.all(x != 0) else None
            )

        elif name == "midrange":
            result[name] = float((np.min(x) + np.max(x)) / 2)

    return result