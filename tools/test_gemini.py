
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
model = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing from .env")

client = genai.Client(api_key=api_key)

try:
    response = client.interactions.create(
        model=model,
        input="Explain what an autonomous AI agent is in 3 sentences."
    )

    print("\nGEMINI CONNECTION TEST")
    print("Model:", model)
    print("Success:", bool(response.output_text))
    print("\nResponse:\n")
    print(response.output_text)

finally:
    client.close()
