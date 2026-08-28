import os
import joblib
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score
)


class MLAgent:

    @staticmethod
    def train(df: pd.DataFrame):

        target = "Churn"

        model_df = df.copy()
        # Drop ID columns
        model_df = model_df.loc[
            :,
            ~model_df.columns.str.contains(
                "id",
                case=False
            )
        ]
        label_encoders = {}
        # Encode all object columns
        object_cols = model_df.select_dtypes(
            include=["object"]
        ).columns

        for col in object_cols:

            le = LabelEncoder()

            model_df[col] = le.fit_transform(
                model_df[col].astype(str)
            )

            label_encoders[col] = le

        

        X = model_df.drop(columns=[target])
        y = model_df[target]

        scaler = StandardScaler()
        X = scaler.fit_transform(X)

        X_train, X_test, y_train, y_test = train_test_split(
            X,
            y,
            test_size=0.2,
            random_state=42
        )
        model = LogisticRegression(
    max_iter=10000,
    random_state=42,
    class_weight="balanced"
)
        model.fit(X_train, y_train)
        print("\nData Types Before Training:")
        print(model_df.dtypes)

        print("\nRemaining Object Columns:")
        print(
            model_df.select_dtypes(
                include=["object"]
            ).columns.tolist()
        )

        predictions = model.predict(X_test)

        metrics = {
            "accuracy": round(
                accuracy_score(y_test, predictions),
                4
            ),
            "precision": round(
                precision_score(y_test, predictions),
                4
            ),
            "recall": round(
                recall_score(y_test, predictions),
                4
            ),
            "f1_score": round(
                f1_score(y_test, predictions),
                4
            )
        }

        os.makedirs(
            "models",
            exist_ok=True
        )

        joblib.dump(
            model,
            "models/churn_model.pkl"
        )

        return metrics