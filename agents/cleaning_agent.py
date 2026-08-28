import pandas as pd


class CleaningAgent:

    @staticmethod
    def clean(df: pd.DataFrame):

        report = {}

        # Duplicate removal
        duplicates = df.duplicated().sum()

        if duplicates > 0:
            df = df.drop_duplicates()

        report["duplicates_removed"] = int(duplicates)

        # Missing values before cleaning
        report["missing_before"] = int(
            df.isnull().sum().sum()
        )

        # Numerical columns
        numerical_cols = df.select_dtypes(
            include=["number"]
        ).columns

        # Categorical columns
        categorical_cols = df.select_dtypes(
            exclude=["number"]
        ).columns

        # Fill numeric missing values
        for col in numerical_cols:
            df[col] = df[col].fillna(
                df[col].median()
            )

        # Fill categorical missing values
        for col in categorical_cols:
            df[col] = df[col].fillna(
                df[col].mode()[0]
            )

        report["missing_after"] = int(
            df.isnull().sum().sum()
        )

        return df, report