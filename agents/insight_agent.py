class InsightAgent:

    @staticmethod
    def generate_insights(eda_results):

        insights = []

        for column, stats in eda_results.items():

            mean = stats["mean"]
            outliers = stats["outlier_count"]
            missing = stats["missing_pct"]
            if column == "Tenure":
                insights.append(
                    f"Customers stay on average {mean} months with the company."
                )

            elif column == "MonthlyCharges":
                insights.append(
                    f"The average monthly charge is {mean}."
                )

            elif column == "SatisfactionScore":
                insights.append(
                    f"Average customer satisfaction score is {mean}/10."
                )

            else:
                insights.append(
                    f"{column} has an average value of {mean}."
                )
            if outliers > 0:
                insights.append(
                    f"{column} contains {outliers} potential outliers."
                )

            if missing > 5:
                insights.append(
                    f"{column} has {missing}% missing values."
                )

        return insights