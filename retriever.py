import chromadb
from sentence_transformers import SentenceTransformer

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Setup DB (persistent)
client = chromadb.Client()
collection = client.get_or_create_collection(name="knowledge_base")


def store_chunks(chunks):
    for i, chunk in enumerate(chunks):
        embedding = model.encode(chunk).tolist()

        collection.add(documents=[chunk], embeddings=[embedding], ids=[f"chunk_{i}"])


def search(query, k=2):

    query_embedding = model.encode(query).tolist()

    results = collection.query(query_embeddings=[query_embedding], n_results=k)

    return results["documents"][0]
