import pandas as pd


class DataProfiler:

    @staticmethod
    def generate_profile(df: pd.DataFrame):

        profile = {
            "rows": df.shape[0],
            "columns": df.shape[1],
            "duplicates": df.duplicated().sum(),
            "missing_values": df.isnull().sum().to_dict(),
            "numerical_columns": df.select_dtypes(
                include=["number"]
            ).columns.tolist(),
            "categorical_columns": df.select_dtypes(
                exclude=["number"]
            ).columns.tolist()
        }

        return profile