class SchemaAnalyzer:

    @staticmethod
    def analyze(df):

        schema = {
            "demographics": [],
            "billing": [],
            "contract": [],
            "usage": [],
            "support": [],
            "network": [],
            "target": []
        }

        for col in df.columns:

            col_lower = col.lower()

            if col == "Churn":
                schema["target"].append(col)

            elif any(x in col_lower for x in [
                "age", "gender", "region",
                "city", "segment"
            ]):
                schema["demographics"].append(col)

            elif any(x in col_lower for x in [
                "charge", "payment",
                "discount", "billing"
            ]):
                schema["billing"].append(col)

            elif any(x in col_lower for x in [
                "contract",
                "tenure",
                "plan"
            ]):
                schema["contract"].append(col)

            elif any(x in col_lower for x in [
                "usage",
                "voice",
                "sms",
                "streaming",
                "overage"
            ]):
                schema["usage"].append(col)

            elif any(x in col_lower for x in [
                "support",
                "complaint",
                "ticket"
            ]):
                schema["support"].append(col)

            elif any(x in col_lower for x in [
                "internet",
                "network",
                "speed",
                "downtime"
            ]):
                schema["network"].append(col)

        return schema