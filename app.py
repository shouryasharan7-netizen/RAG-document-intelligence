__import__('pysqlite3')
import sys
sys.modules['sqlite3'] = sys.modules.pop('pysqlite3')

import streamlit as st
from processor import load_and_chunk
# ... rest of your imports ...
import streamlit as st
from processor import load_and_chunk
from vectorstore import create_vector_store
from rag_engine import create_qa_chain

st.title("📄 RAG Document Intelligence")
st.write("Upload a PDF and ask questions about its content.")

# Input for OpenRouter API Key in the sidebar
openrouter_key = st.sidebar.text_input("OpenRouter API Key", type="password")

uploaded_file = st.file_uploader("Choose a PDF", type="pdf")

if uploaded_file and openrouter_key:
    with open("temp.pdf", "wb") as f:
        f.write(uploaded_file.getvalue())
    
    if "qa_chain" not in st.session_state:
        with st.spinner("Processing document & generating embeddings..."):
            chunks = load_and_chunk("temp.pdf")
            vectorstore = create_vector_store(chunks)
            st.session_state["qa_chain"] = create_qa_chain(vectorstore, openrouter_key)
            st.success(f"Document processed into {len(chunks)} chunks!")
    
    query = st.text_input("Ask a question about the document:")
    if query:
        with st.spinner("Retrieving answer..."):
            result = st.session_state["qa_chain"].invoke({"input": query})
            
            # Extract answer using the modern key 'answer'
            answer = result.get("answer") or result.get("result")
            st.write("**Answer:**", answer)
            
            # Extract retrieved sources using the modern key 'context'
            sources = result.get("context") or result.get("source_documents", [])
            with st.expander("Source chunks used"):
                for doc in sources:
                    st.write(doc.page_content[:300] + "...")

elif uploaded_file and not openrouter_key:
    st.warning("Please enter your OpenRouter API Key in the sidebar to proceed.")