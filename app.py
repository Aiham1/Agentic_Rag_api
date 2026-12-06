from dotenv import load_dotenv
load_dotenv() 
import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"


st.set_page_config(page_title="Agentic Multimodal PDF Analyzer", page_icon="📄", layout="wide")
st.title("📄 Agentic Multimodal PDF Analyzer")
st.caption("Semantic text retrieval (ChromaDB) + on-demand visual chart inspection (Gemini Vision)")

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []
if "indexed_file" not in st.session_state:
    st.session_state.indexed_file = None
if "pdf_path" not in st.session_state:
    st.session_state.pdf_path = None

# Sidebar: PDF Upload & Indexing
with st.sidebar:
    st.header("1. Upload Document")
    uploaded_file = st.file_uploader("Choose a PDF file", type=["pdf"])

    if uploaded_file is not None:

        # Index only when a new file is uploaded
        if st.session_state.indexed_file != uploaded_file.name:
            with st.spinner("Uploading and indexing PDF via FastAPI..."):
                files = {
                    "file": (uploaded_file.name, uploaded_file.getvalue(), "application/pdf")
                }
                response = requests.post(f"{API_URL}/upload", files=files)

                if response.status_code == 200:
                    data = response.json()
                    st.session_state.indexed_file = uploaded_file.name
                    st.session_state.pdf_path = data["pdf_path"]
                    st.session_state.messages = []
                    st.success(f"Indexed {data.get('pages_indexed')} pages from `{data['filename']}`")
                else:
                    st.error(f"Upload failed: {response.text}")

        else:
            st.info(f"Active document: `{uploaded_file.name}`")

    if st.button("Clear Chat History"):
        st.session_state.messages = []
        st.rerun()

# Main Area: Chat Interface
if not st.session_state.pdf_path:
    st.info("👈 Upload a PDF in the sidebar to start asking questions.")
else:
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    if prompt := st.chat_input("Ask a question about text, tables, or charts in your PDF..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        try:
                with st.chat_message("assistant"):
                    with st.spinner("Searching text and inspecting visuals..."):
                        res = requests.post(f"{API_URL}/ask",json={"question":prompt , 'pdf_path':st.session_state.pdf_path})
                        if res.status_code==200:
                            answer = res.json()['answer']
                        else:
                            answer = f"API Error ({res.status_code}):{res.text}"
                        st.markdown(answer)
                

                st.session_state.messages.append({"role": "assistant", "content": answer})

        except requests.exceptions.RequestException:
                st.error('Backend server  is offline')