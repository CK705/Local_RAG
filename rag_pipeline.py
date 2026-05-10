from ingestion import extract_text_from_pdf, chunk_text
from retriever import store_chunks, search
from llm import generate_answer


def process_document(file_path):
    text = extract_text_from_pdf(file_path)
    chunks = chunk_text(text)
    store_chunks(chunks)


def query_system(question):
    docs = search(question)
    context = "\n".join(docs)
    answer = generate_answer(question, context)
    return answer, docs
