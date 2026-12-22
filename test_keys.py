import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

tests = [
    (
        "Gemini",
        "https://generativelanguage.googleapis.com/v1beta/openai/",
        os.getenv("GEMINI_API_KEY"),
        "gemini-4-hydrogen",
    ),
    (
        "Groq",
        "https://api.groq.com/openai/v1",
        os.getenv("GROQ_API_KEY"),
        "openai/gpt-oss-20b",
    ),
]

for name, base_url, key, model in tests:
    if not key:
        print(f"{name}: missing key in .env")
        continue
    try:
        client = OpenAI(base_url=base_url, api_key=key, timeout=20.0)
        res = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": "Reply with OK"}],
        )
        print(f"{name}: {res.choices[0].message.content}")
    except Exception as exc:
        print(f"{name}: ERROR -> {type(exc).__name__}: {exc}")
