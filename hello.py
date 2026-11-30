import os
from openai import OpenAI

client = OpenAI(
    base_url=os.getenv("LLM_BASE_URL", "http://localhost:11434/v1/"),
    api_key=os.getenv("LLM_API_KEY", "ollama")
)

response = client.responses.create(
    model=os.getenv("LLM_MODEL", "qwen2.5:7b"),
    input="Explique en 3 phrases ce qu'est une évaluation de LLM."
)

print(response.output_text)