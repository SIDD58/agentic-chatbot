# nodes/llm_nodes.py
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage

def generate_answer(state):
    print("---GENERATING FINAL ANSWER---")
    messages = state["messages"]
    question = messages[0].content # The original query
    docs = state["documents"]
    
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
    
    # Construct a prompt that forces the LLM to use the retrieved context
    system_prompt = (
        "You are a helpful support assistant. Use the following retrieved context "
        "to answer the user's request. If you don't know the answer, say you don't know. "
        f"\n\nContext: {docs}"
    )
    
    response = llm.invoke([SystemMessage(content=system_prompt)] + messages)
    
    return {"messages": [response]}
