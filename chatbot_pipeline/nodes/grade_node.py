from chatbot_pipeline.pipeline_schemas.grade_schema import GradeRetrieval
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

def grade_documents(state):
    """
    Determines whether the retrieved documents are relevant to the question.
    """
    print("---CHECKING DOCUMENT RELEVANCE---")
    messages = state["messages"]
    question = messages[0].content
    docs = state["documents"]
    
    # Initialize a smaller, faster model for grading
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
    structured_llm = llm.with_structured_output(GradeRetrieval)
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a grader assessing relevance of a retrieved document to a user question. \n"
                   "If the document contains keyword(s) or semantic meaning related to the question, grade it as relevant. \n"
                   "Give a binary score 'yes' or 'no' to indicate whether the document is relevant."),
        ("human", f"Retrieved document: \n\n {docs} \n\n User question: {question}")
    ])
    
    grader = prompt | structured_llm
    score = grader.invoke({})
    
    # If irrelevant, we clear the documents so the agent knows it found nothing useful
    if score.binary_score == "no":
        print("---GRADE: DOCUMENT NOT RELEVANT---")
        return {"documents": []}
    
    print("---GRADE: DOCUMENT RELEVANT---")
    return {"documents": docs}