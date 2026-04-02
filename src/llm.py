from groq import Groq
import os

def query_llm(context):
    client = Groq(api_key=os.getenv("GROQ_API_KEY"))

    completion = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {"role": "system", "content": "You are a financial analyst."},
            {"role": "user", "content": context}
        ],
        temperature=0.7,
        max_completion_tokens=1024,
        stream=True
    )

    output = ""
    print("\n[LLM OUTPUT]\n")

    for chunk in completion:
        delta = chunk.choices[0].delta
        if delta.content:
            print(delta.content, end="", flush=True)
            output += delta.content

    print("\n")
    return output