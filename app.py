import streamlit as st
import os
from rag_pipeline import process_document, query_system

st.title("📚 Offline AI Knowledge Assistant")

# Upload file
uploaded_file = st.file_uploader("Upload PDF", type=["pdf"])

if uploaded_file:
    file_path = os.path.join("data/documents", uploaded_file.name)

    with open(file_path, "wb") as f:
        f.write(uploaded_file.read())

    process_document(file_path)
    st.success("Document processed successfully!")

# Ask question
query = st.text_input("Ask your question")

if query:
    answer, docs = query_system(query)

    st.write("### 🤖 Answer:")
    st.write(answer)

    st.write("### 📄 Source Context:")
    for doc in docs:
        st.write("-", doc[:200])
