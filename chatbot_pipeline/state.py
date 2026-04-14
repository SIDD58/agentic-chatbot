from typing import Annotated, Sequence, TypedDict
from langchain_core.messages import BaseMessage
from langgraph.graph.message import add_messages

class AgentState(TypedDict):
    # This keeps track of the conversation history
    messages: Annotated[Sequence[BaseMessage], add_messages]
    # This stores the chunks found by the retriever for the grader to check
    documents: list[str]