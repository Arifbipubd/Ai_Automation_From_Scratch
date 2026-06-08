import groq
import os
from dotenv import load_dotenv

load_dotenv()

client = groq.Groq(api_key=os.environ.get("GROQ_API_KEY"))


# --- Without streaming (waits for full response) ---
print("=== WITHOUT streaming ===")
print("(waiting for full response...)\n")

response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    temperature=0.7,
    max_tokens=200,
    messages=[
        {"role": "user", "content": "Explain what a neural network is in simple terms."}
    ]
)

print(response.choices[0].message.content)


# --- With streaming (prints word by word as it arrives) ---
print("\n=== WITH streaming ===")
print("(watch it appear word by word)\n")

stream = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    temperature=0.7,
    max_tokens=200,
    stream=True,
    messages=[
        {"role": "user", "content": "Explain what a neural network is in simple terms."}
    ]
)

for chunk in stream:
    token = chunk.choices[0].delta.content
    if token is not None:
        print(token, end="", flush=True)

print("\n")
