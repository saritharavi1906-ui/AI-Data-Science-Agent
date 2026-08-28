import os
import matplotlib.pyplot as plt
import seaborn as sns


class VisualizationAgent:

    @staticmethod
    def generate_charts(df):

        os.makedirs("outputs/charts", exist_ok=True)

        # Age Distribution
        plt.figure(figsize=(8, 5))
        sns.histplot(df["Age"], bins=20)
        plt.title("Age Distribution")
        plt.savefig("outputs/charts/age_distribution.png")
        plt.close()

        # Monthly Charges Distribution
        plt.figure(figsize=(8, 5))
        sns.histplot(df["MonthlyCharges"], bins=20)
        plt.title("Monthly Charges Distribution")
        plt.savefig("outputs/charts/monthly_charges_distribution.png")
        plt.close()

        # Churn Distribution
        plt.figure(figsize=(8, 5))
        sns.countplot(x="Churn", data=df)
        plt.title("Churn Distribution")
        plt.savefig("outputs/charts/churn_distribution.png")
        plt.close()

        # Correlation Heatmap
        numeric_df = df.select_dtypes(include="number")

        plt.figure(figsize=(14, 10))
        sns.heatmap(
            numeric_df.corr(),
            cmap="coolwarm"
        )

        plt.title("Correlation Heatmap")

        plt.savefig(
            "outputs/charts/correlation_heatmap.png"
        )

        plt.close()

        return {
            "status": "success"
        }