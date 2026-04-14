from langgraph.graph import StateGraph, END,START
from chatbot_pipeline.nodes.agent_node import call_model
from chatbot_pipeline.nodes.grade_node import grade_documents
from chatbot_pipeline.nodes.llm_nodes import generate_answer
from langgraph.prebuilt import ToolNode
from chatbot_pipeline.state import AgentState
from chatbot_pipeline.tools import retriever_tool
from langchain_core.messages import HumanMessage

# 1. Initialize the Graph
workflow = StateGraph(AgentState)

# 2. Add Nodes
workflow.add_node("agent", call_model)
workflow.add_node("retrieve", ToolNode([retriever_tool]))
workflow.add_node("grade", grade_documents)
workflow.add_node("generate", generate_answer)

# Add Edges
workflow.add_edge(START,"agent")
workflow.add_edge("agent", END)

# 4. Define Logic
# If agent node gives tool call then execute retrieve node else END 
def should_continue(state):
    last_message = state["messages"][-1]
    # If agent didn't call a tool, it's a direct response (e.g., "Hello")
    if not last_message.tool_calls:
        return END
    return "retrieve"

# if documents do not have anything then go back to agent node else GENERATE
def check_relevance(state):
    # If documents were graded as 'no' (cleared in state), loop back
    if not state.get("documents"):
        return "agent" 
    # If documents are relevant, go to GENERATE
    return "generate"

# 5. Add Edges
workflow.add_conditional_edges("agent", should_continue)
workflow.add_edge("retrieve", "grade")
workflow.add_conditional_edges("grade", check_relevance)
workflow.add_edge("generate", END) # The final step

# 6. Compile
app = workflow.compile()

initial_state = {
    "messages": [HumanMessage(content="What is pay period of employees and what is benefit package for full time employee")],
    "documents": []  # Start with an empty list for the retriever to populate
}

if __name__ == "__main__":
    final_state = app.invoke(initial_state)
    print(final_state["messages"][-1].content)
    # print("Message History")
    # print("\nFinal State:", final_state)





















# # 1. Initialize the Graph
# workflow = StateGraph(AgentState)

# # 2. Add Nodes
# workflow.add_node("agent", call_model)
# workflow.add_node("retrieve", ToolNode([retriever_tool]))
# workflow.add_node("grade", grade_documents)

# # 3. Set Entry Point
# workflow.set_entry_point("agent")

# # 4. Define Logic
# def should_continue(state):
#     last_message = state["messages"][-1]
#     if not last_message.tool_calls:
#         return END
#     return "retrieve"

# def check_relevance(state):
#     if not state["documents"]:
#         return "agent" # Loop back to try a different search or give up
#     return END

# # 5. Add Edges
# workflow.add_conditional_edges("agent", should_continue)
# workflow.add_edge("retrieve", "grade")
# workflow.add_conditional_edges("grade", check_relevance)

# # 6. Compile
# app = workflow.compile()