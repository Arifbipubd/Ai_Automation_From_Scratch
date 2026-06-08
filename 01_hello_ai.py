import groq
import os

from dotenv import load_dotenv

load_dotenv();

client = groq.Groq(
    api_key=os.environ.get("GROQ_API_KEY")
)

response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    max_tokens=1024,
    messages=[
        {"role": "user", "content": "What is AI automation in one paragraph?"}
    ]
)

reply = response.choices[0].message.content

print(reply)

print("\n--- Response Info ---")

print(f"Input tokens: {response.usage.prompt_tokens}")
print(f"Output tokens: {response.usage.completion_tokens}")

print(f"Stop reason: {response.choices[0].finish_reason}")

