
import numpy as np


def calculate_position(data, measures):
    x = np.asarray(data, dtype=float)
    result = {}

    for name in measures:
        if name == "minimum":
            result[name] = float(np.min(x))

        elif name == "maximum":
            result[name] = float(np.max(x))

        elif name == "quartiles":
            result[name] = {
                "q1": float(np.percentile(x, 25)),
                "q2": float(np.percentile(x, 50)),
                "q3": float(np.percentile(x, 75)),
            }

        elif name == "deciles":
            result[name] = {
                str(i): float(np.percentile(x, i * 10))
                for i in range(1, 10)
            }

        elif name == "percentiles":
            result[name] = {
                str(i): float(np.percentile(x, i))
                for i in range(1, 100)
            }

        elif name == "quantiles":
            result[name] = {
                str(i): float(v)
                for i, v in enumerate(np.quantile(x, np.linspace(0, 1, 5)))
            }

        elif name == "quintiles":
            result[name] = {
                str(i): float(np.percentile(x, i * 20))
                for i in range(1, 5)
            }

        elif name == "tertiles":
            result[name] = {
                str(i): float(np.percentile(x, i * 100 / 3))
                for i in range(1, 3)
            }

        elif name == "five_number_summary":
            values = np.percentile(x, [0, 25, 50, 75, 100])
            result[name] = {
                "minimum": float(values[0]),
                "q1": float(values[1]),
                "median": float(values[2]),
                "q3": float(values[3]),
                "maximum": float(values[4]),
            }

    return result
