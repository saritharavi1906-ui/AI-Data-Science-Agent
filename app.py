from utils.data_loader import DataLoader
from analysis.profiler import DataProfiler
from agents.profiling_agent import ProfilingAgent 
from analysis.schema_analyzer import SchemaAnalyzer
from agents.eda_agent import EDAAgent  
from agents.visualization_agent import VisualizationAgent
from agents.insight_agent import InsightAgent
from agents.cleaning_agent import CleaningAgent
from agents.ml_agent import MLAgent
from agents.report_agent import ReportAgent
from graph.workflow import graph
import json


def main():

    result = graph.invoke(
        {
            "dataset_path":
            "data/telecom_customer_churn_6000.csv"
        }
    )

    print("\nWorkflow Completed")

    print(
        "\nFinal Metrics:"
    )

    print(
        result["metrics"]
    )
if __name__ == "__main__":
    main()