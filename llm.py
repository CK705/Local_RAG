import ollama


def generate_answer(query, context):

    if not context.strip():
        return "I don't know."

    prompt = f"""
You are a document assistant.

Rules:
1. Answer ONLY from the context.
2. Keep answers short.
3. If answer is missing, say:
"I don't know."

Context:
{context}

Question:
{query}
"""

    response = ollama.chat(
        model="phi",
        messages=[{"role": "user", "content": prompt}],
        options={"temperature": 0.2, "num_predict": 100},
    )

    return response["message"]["content"]
