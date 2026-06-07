from typing import TypedDict

from langgraph.graph import StateGraph, END

from app.rag_engine import retrieve_context
from app.sql_agent import generate_sql, generate_answer
from app.sql_validator import validate_sql
from app.query_engine import run_query
from app.visualization_agent import generate_visualization
from app.statistics_agent import analyze_results
from app.executive_report_agent import build_report
from app.monitoring_agent import log_execution
from app.router_agent import classify_question
from app.revenue_agent import revenue_sql
from app.product_agent import top_products_sql


class AgentState(TypedDict):
    question: str
    route: str
    context: str
    sql: str
    result: list
    statistics: dict
    answer: str
    visualization: str
    report_path: str
    monitoring_status: str
    error: str


def router_agent(state: AgentState):
    route = classify_question(
        state["question"]
    )

    state["route"] = route

    return state


def rag_agent(state: AgentState):
    context = retrieve_context(
        state["question"]
    )

    state["context"] = context

    return state


def sql_agent(state: AgentState):

    if state["route"] == "revenue":
        state["sql"] = revenue_sql()
        return state

    if state["route"] == "product":
        state["sql"] = top_products_sql()
        return state

    enriched_question = f"""
Business Context:

{state["context"]}

Question:

{state["question"]}
"""

    sql = generate_sql(
        enriched_question
    )

    state["sql"] = sql

    return state


def validation_agent(state: AgentState):
    sql = state["sql"]

    if not validate_sql(sql):
        state["error"] = "Unsafe SQL detected"

    return state


def database_agent(state: AgentState):
    if state.get("error"):
        return state

    result = run_query(
        state["sql"]
    )

    state["result"] = result

    return state


def statistics_agent(state: AgentState):
    if state.get("error"):
        return state

    stats = analyze_results(
        state["result"]
    )

    state["statistics"] = stats

    return state


def visualization_agent(state: AgentState):
    if state.get("error"):
        return state

    chart = generate_visualization(
        state["question"]
    )

    state["visualization"] = chart

    return state


def report_agent(state: AgentState):
    if state.get("error"):
        state["answer"] = state["error"]
        return state

    enriched_question = f"""
Business Context:

{state["context"]}

Question:

{state["question"]}

Route:

{state["route"]}

Statistics:

{state["statistics"]}
"""

    answer = generate_answer(
        enriched_question,
        state["sql"],
        state["result"]
    )

    state["answer"] = answer

    return state


def executive_report_agent(state: AgentState):
    if state.get("error"):
        return state

    report_path = build_report(
        state
    )

    state["report_path"] = report_path

    return state


def monitoring_agent(state: AgentState):
    if state.get("error"):
        return state

    status = log_execution(
        state
    )

    state["monitoring_status"] = status

    return state


def build_graph():
    graph = StateGraph(AgentState)

    graph.add_node("router_agent", router_agent)
    graph.add_node("rag_agent", rag_agent)
    graph.add_node("sql_agent", sql_agent)
    graph.add_node("validation_agent", validation_agent)
    graph.add_node("database_agent", database_agent)
    graph.add_node("statistics_agent", statistics_agent)
    graph.add_node("visualization_agent", visualization_agent)
    graph.add_node("report_agent", report_agent)
    graph.add_node("executive_report_agent", executive_report_agent)
    graph.add_node("monitoring_agent", monitoring_agent)

    graph.set_entry_point("router_agent")

    graph.add_edge("router_agent", "rag_agent")
    graph.add_edge("rag_agent", "sql_agent")
    graph.add_edge("sql_agent", "validation_agent")
    graph.add_edge("validation_agent", "database_agent")
    graph.add_edge("database_agent", "statistics_agent")
    graph.add_edge("statistics_agent", "visualization_agent")
    graph.add_edge("visualization_agent", "report_agent")
    graph.add_edge("report_agent", "executive_report_agent")
    graph.add_edge("executive_report_agent", "monitoring_agent")
    graph.add_edge("monitoring_agent", END)

    return graph.compile()


agent_graph = build_graph()


def run_multi_agent(question):
    state = {
        "question": question,
        "route": "",
        "context": "",
        "sql": "",
        "result": [],
        "statistics": {},
        "answer": "",
        "visualization": "",
        "report_path": "",
        "monitoring_status": "",
        "error": ""
    }

    final_state = agent_graph.invoke(state)

    return final_state