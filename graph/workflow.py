from langgraph.graph import (
    StateGraph,
    END
)

from graph.state import AgentState

from graph.nodes import (
    load_data_node,
    cleaning_node,
    profiling_node,
    schema_node,
    eda_node,
    ml_node,
    insight_node,
    report_node
)

workflow = StateGraph(
    AgentState
)

workflow.add_node(
    "load",
    load_data_node
)

workflow.add_node(
    "clean",
    cleaning_node
)

workflow.add_node(
    "profile",
    profiling_node
)

workflow.add_node(
    "schema",
    schema_node
)

workflow.add_node(
    "eda",
    eda_node
)

workflow.add_node(
    "ml",
    ml_node
)

workflow.add_node(
    "insight",
    insight_node
)

workflow.add_node(
    "report",
    report_node
)

workflow.set_entry_point(
    "load"
)

workflow.add_edge(
    "load",
    "clean"
)

workflow.add_edge(
    "clean",
    "profile"
)

workflow.add_edge(
    "profile",
    "schema"
)

workflow.add_edge(
    "schema",
    "eda"
)

workflow.add_edge(
    "eda",
    "ml"
)

workflow.add_edge(
    "ml",
    "insight"
)

workflow.add_edge(
    "insight",
    "report"
)

workflow.add_edge(
    "report",
    END
)
graph=workflow.compile()