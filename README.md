# 📄 RAG Document Intelligence
[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://rag-document-intelligence-n683jexmnu2xouhzzxfzc4.streamlit.app)
![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B.svg)
![LangChain](https://img.shields.io/badge/LangChain-Integration-green.svg)

A robust Retrieval-Augmented Generation (RAG) application that enables users to interactively converse with PDF documents. The system extracts text, generates local vector embeddings, and leverages state-of-the-art Large Language Models (LLMs) to provide precise, context-aware answers. 

## 🚀 Features
- **Local Document Processing:** Securely loads and chunks PDF documents without sending raw files to proprietary APIs.
- **Efficient Vector Search:** Utilizes HuggingFace's `all-MiniLM-L6-v2` for fast, lightweight local embeddings stored in ChromaDB.
- **Dynamic LLM Routing:** Integrates with OpenRouter to automatically fetch high-quality, free-tier AI models for inference.
- **Interactive Web Interface:** Built with Streamlit for a seamless and responsive user experience.

## 🛠️ Technology Stack
- **Frontend:** Streamlit
- **AI/Orchestration:** LangChain, LangChain-Classic
- **Embeddings:** HuggingFace (`sentence-transformers`)
- **Vector Database:** ChromaDB
- **LLM Provider:** OpenRouter

## ⚙️ Local Installation
1. **Clone the repository:**
   ```bash
   git clone https://github.com/shouryasharan7-netizen/RAG-document-intelligence.git
   cd RAG-document-intelligence
   ```
2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use: venv\Scripts\activate
   ```
3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
4. **Run the application:**
   ```bash
   python -m streamlit run app.py
   ```

## 💡 Usage
1. Obtain a free API key from [OpenRouter](https://openrouter.ai/).
2. Launch the Streamlit app.
3. Enter your OpenRouter API key in the sidebar.
4. Upload a PDF document (e.g., a resume, research paper, or report).
5. Ask questions and get instant, context-grounded answers!

## 👨‍💻 Author
**Shourya Sharan**
