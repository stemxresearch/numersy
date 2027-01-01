import numpy as np


def calculate_histogram(data, bins="auto"):
    x = np.asarray(data, dtype=float)

    frequencies, edges = np.histogram(x, bins=bins)
    total = int(np.sum(frequencies))

    records = []

    for i, frequency in enumerate(frequencies):
        records.append({
            "bin": i + 1,
            "lower": float(edges[i]),
            "upper": float(edges[i + 1]),
            "midpoint": float((edges[i] + edges[i + 1]) / 2),
            "frequency": int(frequency),
            "relative_frequency": (
                float(frequency / total) if total else 0.0
            ),
        })

    return {
        "type": "histogram",
        "data": records,
        "metadata": {
            "number_of_bins": len(records),
            "total_frequency": total,
        },
    }