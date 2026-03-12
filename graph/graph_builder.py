import logging

from langgraph.graph import StateGraph, END

from graph.state import MeetingState
from graph.nodes import (
    tone_node,
    action_node,
    retrieval_node,
    email_node
)


logger = logging.getLogger(__name__)


def build_graph():

    logger.info("Building LangGraph workflow")

    # Create StateGraph with MeetingState schema
    workflow = StateGraph(MeetingState)

    # -----------------------------------
    # Add Nodes
    # -----------------------------------
    workflow.add_node("tone_node", tone_node)
    workflow.add_node("action_node", action_node)
    workflow.add_node("retrieval_node", retrieval_node)
    workflow.add_node("email_node", email_node)

    # -----------------------------------
    # Define Flow (Edges)
    # -----------------------------------
    workflow.set_entry_point("tone_node")

    workflow.add_edge("tone_node", "action_node")
    workflow.add_edge("action_node", "retrieval_node")
    workflow.add_edge("retrieval_node", "email_node")
    workflow.add_edge("email_node", END)

    # -----------------------------------
    # Compile Graph
    # -----------------------------------
    app = workflow.compile()

    logger.info("LangGraph workflow compiled successfully")

    return app
