from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings 
from langchain_core.tools.retriever import create_retriever_tool
from dotenv import load_dotenv
import os
load_dotenv()

if not os.path.exists("./chroma_db"):
    print("Error: The directory ./chroma_db does not exist. Run the creation script?")

vector_db = Chroma(
    persist_directory="./chroma_db", 
    collection_name="chatbot_collection",
    embedding_function=OpenAIEmbeddings()
)

print(f"Number of documents in the DB: {vector_db._collection.count()}")

retriever = vector_db.as_retriever(
    search_type="mmr", search_kwargs={"k": 2, "fetch_k": 5}
)

retriever_tool = create_retriever_tool(
    retriever, 
    name="search_knowledge_base", 
    description="Searches and returns documents regarding company policies."
)

tools = [retriever_tool]