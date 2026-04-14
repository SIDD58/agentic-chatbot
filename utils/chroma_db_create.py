import os
from langchain_text_splitters import MarkdownHeaderTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma
from dotenv import load_dotenv

load_dotenv()

def get_or_create_vector_store(file_path:str, persist_dir:str, collection_name:str="chatbot_collection"):
    """
    Loads an existing Chroma vector store or creates a new one from a markdown file.
    """
    embeddings = OpenAIEmbeddings()

    # 1. Check if the database directory already exists
    if os.path.exists(persist_dir) and os.listdir(persist_dir):
        print(f"Loading existing vector store from '{persist_dir}'...")
        return Chroma(
            persist_directory=persist_dir,
            embedding_function=embeddings,
            collection_name=collection_name
        )

    # 2. If it doesn't exist, create it
    print(f"Vector store not found. Creating new one from '{file_path}'...")
    
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Source file '{file_path}' not found.")
    with open(file_path, "r") as f:
        md_text = f.read()
    headers_to_split_on = [("#", "Header 1"), ("##", "Header 2")]
    splitter = MarkdownHeaderTextSplitter(headers_to_split_on=headers_to_split_on)
    splits = splitter.split_text(md_text)

    vector_store = Chroma.from_documents(
        documents=splits, 
        collection_name=collection_name,
        embedding=embeddings,
        persist_directory=persist_dir
    )
    print(f"Success: Vector store created with {len(splits)} chunks.")
    return vector_store