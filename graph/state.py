from typing import TypedDict


class AgentState(TypedDict):

    dataset_path: str

    df: object

    cleaning_report: dict

    profile: dict

    schema: dict

    eda_results: dict

    metrics: dict

    insights: list

    report: str