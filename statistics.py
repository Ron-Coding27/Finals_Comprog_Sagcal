import numpy as np


def calculate_statistics(df):

    power = df["LV ActivePower (kW)"]

    results = {
        "count": len(power),
        "mean": power.mean(),
        "median": power.median(),
        "std": power.std(),
        "variance": power.var(),
        "minimum": power.min(),
        "maximum": power.max()
    }

    return results