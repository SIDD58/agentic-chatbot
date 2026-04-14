from langchain_text_splitters import MarkdownHeaderTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document
from dotenv import load_dotenv
from utils.chroma_db_create import get_or_create_vector_store
from utils.csv_to_sql import initialize_database
load_dotenv()
# Intializing CSV database

CSV_FILE = 'customer_support_tickets.csv'
DB_FILE = 'customer_support_database.db'
TABLE = 'my_table'
initialize_database(CSV_FILE, DB_FILE, TABLE)

# Creating a Chroma Database 

MD_FILE = "output.md"
CHROMA_PATH = "./chroma_db"
vector_db = get_or_create_vector_store(MD_FILE, CHROMA_PATH)



# # 1. Load the MD file you got from Colab
# with open("output.md", "r") as f:
#     md_text = f.read()

# # 2. Split by headers
# headers_to_split_on = [("#", "Header 1"), ("##", "Header 2")]
# splitter = MarkdownHeaderTextSplitter(headers_to_split_on=headers_to_split_on)
# splits = splitter.split_text(md_text)


# embeddings = OpenAIEmbeddings()

# # Create the vector store and persist it locally
# vector_store = Chroma.from_documents(
#     documents=splits, 
#     collection_name="chatbot_collection",
#     embedding=embeddings,
#     persist_directory="./chroma_db"  # This saves the data to your VS Code project folder
# )

# print(f"Vector store created with {vector_store._collection.count()} chunks.")
