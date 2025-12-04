import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
# FIX: Importing directly from core to avoid version issues
from langchain_core.tools import Tool
from langchain_community.tools.tavily_search import TavilySearchResults
from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import tools_condition, ToolNode
from langgraph.graph.message import add_messages
from typing import Annotated, TypedDict
from langchain_core.messages import SystemMessage 

# Load environment variables
load_dotenv()

# --- HELPER FUNCTION ---
def create_retriever_tool(retriever, name, description):
    """
    Manually wraps the retriever into a Tool that the Agent can use.
    """
    def retrieve_func(query: str):
        # The retriever returns documents, we need to join them into a string
        docs = retriever.invoke(query)
        return "\n\n".join([d.page_content for d in docs])

    return Tool(
        name=name,
        func=retrieve_func,
        description=description
    )

# --- 1. Define the State ---
class AgentState(TypedDict):
    messages: Annotated[list, add_messages]

def get_agent_graph(retriever):
    """
    Builds the agent graph.
    """
    
    # --- 2. Define Tools ---
    
    # Tool A: The PDF Retriever
    retriever_tool = create_retriever_tool(
        retriever,
        "pdf_search",
        "PRIORITY TOOL. Search this FIRST. Contains the user's uploaded document, or paper."
    )
    
    # Tool B: Web Search
    web_search_tool = TavilySearchResults(max_results=3)
    
    tools = [retriever_tool, web_search_tool]

    # --- 3. Initialize the Model (Gemini) ---
    llm = ChatGoogleGenerativeAI(model="gemini-2.0-flash", temperature=0)
    llm_with_tools = llm.bind_tools(tools)

    # --- 4. Define Nodes ---
    
    def agent_node(state: AgentState):
        # 1. Create a "Rule Book" (System Message)
        system_instruction = SystemMessage(content=(
            "You are a research assistant. "
            "Your PRIMARY source of truth is the 'pdf_search' tool. "
            "ALWAYS check the 'pdf_search' tool first before using web search, "
            "especially if the user asks about a specific person, topic, or document content. "
            "Only use 'tavily_search_results_json' if the PDF yields absolutely no results."
        ))
        
        # 2. Combine rules with conversation history
        # We put the system message at the front of the list
        messages = [system_instruction] + state["messages"]
        
        # 3. Invoke the model
        result = llm_with_tools.invoke(messages)
        
        return {"messages": [result]}

    tool_node = ToolNode(tools)

    # --- 5. Build the Graph ---
    
    workflow = StateGraph(AgentState)

    workflow.add_node("agent", agent_node)
    workflow.add_node("tools", tool_node)

    workflow.add_edge(START, "agent")
    workflow.add_conditional_edges("agent", tools_condition)
    workflow.add_edge("tools", "agent")

    app = workflow.compile()
    
    return app

# --- Quick Test ---
if __name__ == "__main__":
    from rag_engine import build_vector_store
    
    # Ensure you have a PDF named "Deep Compression.pdf" or change the name below
    try:
        print("--- Initializing Retriever ---")
        # Make sure this file actually exists in your folder!
        retriever = build_vector_store("Deep Compression.pdf")
        
        print("--- Building Agent Graph ---")
        app = get_agent_graph(retriever)
        
        print("\n--- TEST 1: PDF Question ---")
        query1 = "What is the main idea of Deep Compression?"
        inputs1 = {"messages": [("user", query1)]}
        result1 = app.invoke(inputs1)
        print(f"Agent Answer: {result1['messages'][-1].content}")

        print("\n--- TEST 2: General Question (Web Search) ---")
        query2 = "What is the current stock price of Google?"
        inputs2 = {"messages": [("user", query2)]}
        result2 = app.invoke(inputs2)
        print(f"Agent Answer: {result2['messages'][-1].content}")
        
    except Exception as e:
        print(f"\nERROR: {e}")