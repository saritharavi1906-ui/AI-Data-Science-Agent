import pandas as pd


class ProfilingAgent:

    @staticmethod
    def analyze(df: pd.DataFrame):

        result = {}

        # Basic Information
        result["rows"] = df.shape[0]
        result["columns"] = df.shape[1]

        # Target Detection
        target_column = "Churn"

        result["target_column"] = target_column

        # Problem Type
        if df[target_column].nunique() <= 10:
            result["problem_type"] = "Classification"
        else:
            result["problem_type"] = "Regression"

        # Class Distribution
        result["class_distribution"] = (
            df[target_column]
            .value_counts(normalize=True)
            .mul(100)
            .round(2)
            .to_dict()
        )

        # Missing Values
        total_missing = df.isnull().sum().sum()

        result["total_missing_values"] = int(total_missing)

        # Duplicate Rows
        result["duplicates"] = int(df.duplicated().sum())

        # Numerical Columns
        result["numerical_columns"] = len(
            df.select_dtypes(include="number").columns
        )

        # Categorical Columns
        result["categorical_columns"] = len(
            df.select_dtypes(exclude="number").columns
        )
        missing_ratio = total_missing / (df.shape[0] * df.shape[1])

        quality_score = round(
            (1 - missing_ratio) * 100,
        )
        result["data_quality_score"] = quality_score
        return result