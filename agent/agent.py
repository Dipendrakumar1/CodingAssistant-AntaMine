import ollama
from retriever.vector_store import search_code


def build_context(results):
    """
    Build context from retrieved files
    """

    context = ""

    for doc, meta in zip(results["documents"][0], results["metadatas"][0]):
        file_path = meta["file_path"]

        context += f"\nFILE: {file_path}\n"
        context += doc
        context += "\n\n"

    return context


def ask_agent(user_prompt):
    """
    Main function to interact with Gemma
    """

    # retrieve relevant files
    results = search_code(user_prompt)

    context = build_context(results)

    prompt = f"""
You are an AI coding assistant.

Use the following project files to answer the question.

PROJECT FILES:
{context}

USER QUESTION:
{user_prompt}

Answer clearly and provide code if necessary.
"""
    # print(prompt)
    response = ollama.chat(
        model="gemma3",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    print('I got you: ',response)
    return response["message"]["content"]