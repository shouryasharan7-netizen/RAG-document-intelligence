from langchain_classic.chains.combine_documents import create_stuff_documents_chain
from langchain_classic.chains import create_retrieval_chain
from langchain_core.prompts import ChatPromptTemplate
from langchain_openrouter import ChatOpenRouter

def create_qa_chain(vectorstore, api_key):
    # Initialize the LLM
    llm = ChatOpenRouter(
        model="openrouter/free",
        openrouter_api_key=api_key
    )
    # Initialize the retriever
    retriever = vectorstore.as_retriever(search_kwargs={"k": 4})
    
    # Define a prompt template so the LLM knows how to answer
    system_prompt = (
        "Use the given context to answer the question. "
        "If you don't know the answer, say you don't know. "
        "Context: {context}"
    )
    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        ("human", "{input}"),
    ])
    
    # Create the document combining chain
    question_answer_chain = create_stuff_documents_chain(llm, prompt)
    
    # Create and return the full retrieval chain
    qa_chain = create_retrieval_chain(retriever, question_answer_chain)
    return qa_chain