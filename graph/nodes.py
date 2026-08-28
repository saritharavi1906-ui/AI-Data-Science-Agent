from utils.data_loader import DataLoader

from agents.cleaning_agent import CleaningAgent
from agents.profiling_agent import ProfilingAgent
from agents.eda_agent import EDAAgent
from agents.insight_agent import InsightAgent
from agents.ml_agent import MLAgent

from analysis.schema_analyzer import SchemaAnalyzer

from agents.report_agent import ReportAgent

def load_data_node(state):

    df = DataLoader.load_file(
        state["dataset_path"]
    )

    state["df"] = df

    return state

def cleaning_node(state):

    df, report = CleaningAgent.clean(
        state["df"]
    )

    state["df"] = df
    state["cleaning_report"] = report

    return state

def profiling_node(state):

    profile = ProfilingAgent.analyze(
        state["df"]
    )

    state["profile"] = profile

    return state
def schema_node(state):

    schema = SchemaAnalyzer.analyze(
        state["df"]
    )

    state["schema"] = schema

    return state
def eda_node(state):

    eda = EDAAgent.analyze(
        state["df"]
    )

    state["eda_results"] = eda

    return state

def ml_node(state):

    metrics = MLAgent.train(
        state["df"]
    )

    state["metrics"] = metrics

    return state

def insight_node(state):

    insights = InsightAgent.generate_insights(
        state["eda_results"]
    )

    state["insights"] = insights

    return state
def report_node(state):

    report = ReportAgent.generate(
        state["profile"],
        state["schema"],
        state["metrics"],
        state["insights"]
    )

    state["report"] = report

    return state
