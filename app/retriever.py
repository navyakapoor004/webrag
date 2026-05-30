import os
from groq import Groq
from app.embeddings import search_similar

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def get_answer(question: str, url: str) -> str:
    relevant_chunks = search_similar(question, url, top_k=5)
    context = "\n\n".join(relevant_chunks)

    prompt = f"""You are a helpful assistant. Answer using ONLY the context below.
If answer is not in context, say "I don't have enough information."

CONTEXT:
{context}

QUESTION: {question}

ANSWER:"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2,
        max_tokens=500
    )

    return response.choices[0].message.content