import math


def compute_statistics(values):
    """
    Compute core descriptive statistics for a list of numerical values.

    Handles:
    - None values (ignored)
    - Empty datasets (returns None fields)
    - Sample variance (n - 1)

    Returns:
        dict with keys:
            mean
            median
            variance
            std
    """

    # -------------------------
    # 1. CLEAN DATA
    # -------------------------
    clean_values = []

    for v in values:
        if v is not None:
            clean_values.append(v)

    n = len(clean_values)

    # -------------------------
    # 2. EMPTY DATA SAFETY
    # -------------------------
    if n == 0:
        return {
            "mean": None,
            "median": None,
            "variance": None,
            "std": None
        }

    # -------------------------
    # 3. MEAN
    # -------------------------
    mean = sum(clean_values) / n

    # -------------------------
    # 4. MEDIAN
    # -------------------------
    sorted_vals = sorted(clean_values)

    mid = n // 2

    if n % 2 == 1:
        median = sorted_vals[mid]
    else:
        median = (sorted_vals[mid - 1] + sorted_vals[mid]) / 2

    # -------------------------
    # 5. VARIANCE + STD (SAMPLE)
    # -------------------------
    if n < 2:
        variance = None
        std = None
    else:
        squared_deviations = [(x - mean) ** 2 for x in clean_values]
        variance = sum(squared_deviations) / (n - 1)
        std = math.sqrt(variance)

    # -------------------------
    # 5. MAX / MIN (SIMPLE PASS)
    # -------------------------
    max_value = clean_values[0]
    min_value = clean_values[0]

    for v in clean_values:
        if v > max_value:
            max_value = v
        if v < min_value:
            min_value = v

    # -------------------------
    # 6. RETURN STRUCTURED OUTPUT
    # -------------------------
    return {
        "mean": mean,
        "median": median,
        "variance": variance,
        "std": std,
        "max": max_value,
        "min": min_value
    }

    