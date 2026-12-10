import os
import json
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def generate_answer(question, retrieved_chunks):
    if not retrieved_chunks:
        return {
            "answered": False,
            "answer": "The policy documents do not contain information about this.",
            "citations": []
        }

    context = ""

    for index, chunk in enumerate(retrieved_chunks):
        context += f"""
[Chunk {index}]
Document: {chunk['doc_id']}
Section: {chunk['section']}
Content: {chunk['text']}
"""

    prompt = f"""
You are a company policy assistant.

Answer using ONLY the policy information provided.

Rules:
1. Do not invent or assume information.
2. If the information is unavailable, refuse.
3. Return valid JSON only.
4. Include the indexes of the chunks that support your answer.
5. If refusing, return an empty list of indexes.

Policy information:
{context}

Employee question:
{question}

Return this structure:
{{
    "answered": true,
    "answer": "Your response",
    "chunk_indexes": [0]
}}
"""

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0
    )

    result = json.loads(response.choices[0].message.content)

    citations = []

    for index in result.get("chunk_indexes", []):
        if 0 <= index < len(retrieved_chunks):
            chunk = retrieved_chunks[index]

            citations.append({
                "doc_id": chunk["doc_id"],
                "section": chunk["section"],
                "quote": chunk["text"].strip()
            })

    return {
        "answered": result["answered"],
        "answer": result["answer"],
        "citations": citations
    }