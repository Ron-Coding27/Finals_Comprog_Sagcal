import pandas as pd

def export_statistics(stats):

    df = pd.DataFrame([stats])

    df.to_csv(
        "outputs/tables/statistics.csv",
        index=False
    )