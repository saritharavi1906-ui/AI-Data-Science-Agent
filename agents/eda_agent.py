import pandas as pd


class EDAAgent:

    @staticmethod
    def analyze(df: pd.DataFrame):

        numerical_cols = df.select_dtypes(
            include=["number"]
        ).columns

        results = {}

        for col in numerical_cols:
            q1 = df[col].quantile(0.25)
            q3 = df[col].quantile(0.75)

            iqr = q3 - q1

            lower = q1 - 1.5 * iqr
            upper = q3 + 1.5 * iqr

            outliers = (
                (
                    (df[col] < lower)
                    |
                    (df[col] > upper)
                )
                .sum()
            )
            results[col] = {
                "mean": float(round(df[col].mean(), 2)),
                "median": float(round(df[col].median(), 2)),
                "min": float(round(df[col].min(), 2)),
                "max": float(round(df[col].max(), 2)),
                "std": float(round(df[col].std(), 2)),
                "missing_values": int(df[col].isna().sum()),
                "missing_pct": float(
                    round(
                        (df[col].isna().sum() / len(df)) * 100,
                        2
                    )
                ),
                "outlier_count": int(outliers)
            }
            results[col]["outlier_count"] = int(outliers)
        

        return results