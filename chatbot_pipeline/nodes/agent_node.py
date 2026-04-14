from langchain_openai import ChatOpenAI
from chatbot_pipeline.tools import retriever_tool # Assume this is imported from your tools file

def call_model(state):
    """
    Decides whether to call a tool or finish the conversation.
    """
    print("---CALLING AGENT---")
    messages = state["messages"]
    
    # Bind the tools to the LLM
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0).bind_tools([retriever_tool])
    
    response = llm.invoke(messages)
    
    # We return the response as a list because add_messages will append it to history
    return {"messages": [response]}
