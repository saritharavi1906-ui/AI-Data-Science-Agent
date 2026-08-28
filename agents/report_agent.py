import os


class ReportAgent:

    @staticmethod
    def generate(
        profile,
        schema,
        metrics,
        insights
    ):

        os.makedirs(
            "reports",
            exist_ok=True
        )

        report = []

        report.append(
            "# Telecom Customer Churn Analysis Report\n"
        )

        report.append(
            "## Dataset Overview\n"
        )

        report.append(
            f"- Rows: {profile['rows']}"
        )

        report.append(
            f"- Columns: {profile['columns']}"
        )

        report.append(
            f"- Problem Type: {profile['problem_type']}"
        )

        report.append(
            f"- Target Column: {profile['target_column']}\n"
        )

        report.append(
            "## Data Quality\n"
        )

        report.append(
            f"- Quality Score: {profile['data_quality_score']}"
        )

        report.append(
            f"- Missing Values: {profile['total_missing_values']}"
        )

        report.append(
            f"- Duplicates: {profile['duplicates']}\n"
        )

        report.append(
            "## Feature Groups\n"
        )

        for category, cols in schema.items():

            report.append(
                f"- {category}: {len(cols)} columns"
            )

        report.append("\n## Model Performance\n")

        for metric, value in metrics.items():

            report.append(
                f"- {metric}: {value}"
            )

        report.append("\n## Key Insights\n")

        for insight in insights[:20]:

            report.append(
                f"- {insight}"
            )

        report_text = "\n".join(report)

        with open(
            "reports/final_report.md",
            "w",
            encoding="utf-8"
        ) as f:

            f.write(report_text)

        return report_text