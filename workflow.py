from typing import TypedDict

from langgraph.graph import StateGraph, START, END

from agents.research_agent import research_topic
from agents.summarization_agent import summarize_research
from agents.writing_agent import generate_report


# Define the information passed between agents
class ResearchState(TypedDict):
    topic: str
    research_results: list
    summary: str
    report: str


# Step 1: Research
def research_node(state: ResearchState):
    results = research_topic(state["topic"])
    return {"research_results": results}


# Step 2: Summarization
def summarization_node(state: ResearchState):
    summary = summarize_research(state["research_results"])
    return {"summary": summary}


# Step 3: Report writing
def writing_node(state: ResearchState):
    report = generate_report(
        state["topic"],
        state["summary"]
    )
    return {"report": report}


# Build the LangGraph workflow
graph = StateGraph(ResearchState)

graph.add_node("research", research_node)
graph.add_node("summarization", summarization_node)
graph.add_node("writing", writing_node)

graph.add_edge(START, "research")
graph.add_edge("research", "summarization")
graph.add_edge("summarization", "writing")
graph.add_edge("writing", END)

research_workflow = graph.compile()


# Run the complete workflow
def run_research_workflow(topic):
    result = research_workflow.invoke({
        "topic": topic,
        "research_results": [],
        "summary": "",
        "report": ""
    })

    return result["report"]
def run_and_export_report(topic):

    report = run_research_workflow(topic)

    from utils.pdf_generator import generate_pdf
    from utils.docx_generator import generate_docx

    pdf_path = generate_pdf(report)
    docx_path = generate_docx(report)

    return {
        "report": report,
        "pdf_path": pdf_path,
        "docx_path": docx_path
    }