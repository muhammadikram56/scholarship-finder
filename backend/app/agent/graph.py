from langgraph.graph import StateGraph, END
from backend.app.agent.state import AgentState
from backend.app.agent.nodes import AgentNodes
from backend.app.agent.tools import MockSearchTool, SimpleScraperTool
from backend.app.services.llm_service import OpenAILLMService

def create_scholarship_agent_graph():
    """
    Factory function to create the runnable graph.
    """
    # Initialize Tools & Services
    # In a real app, use Dependency Injection container
    search_tool = MockSearchTool() 
    scraper_tool = SimpleScraperTool()
    llm_service = OpenAILLMService()
    
    nodes = AgentNodes(search_tool, scraper_tool, llm_service)
    
    # Define Graph
    workflow = StateGraph(AgentState)
    
    # Add Nodes
    workflow.add_node("search", nodes.search_node)
    workflow.add_node("extract", nodes.extract_node)
    workflow.add_node("filter", nodes.filter_node)
    
    # Define Edges
    workflow.set_entry_point("search")
    workflow.add_edge("search", "extract")
    workflow.add_edge("extract", "filter")
    workflow.add_edge("filter", END)
    
    # Compile
    app = workflow.compile()
    return app
