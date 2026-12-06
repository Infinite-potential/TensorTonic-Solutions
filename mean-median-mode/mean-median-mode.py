from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    # Write code here
    counts = Counter(x)
    maxf = max(counts.values())
    mode = min(value for value,count in counts.items() if count==maxf)
    return {
        "mean":np.mean(x),
        "median":np.median(x),
        "mode": mode,
    }
    pass