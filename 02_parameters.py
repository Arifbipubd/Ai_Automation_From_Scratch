import groq
import os
from dotenv import load_dotenv

load_dotenv()

client = groq.Groq(api_key=os.environ.get("GROQ_API_KEY"))

def ask(system_prompt, user_message, temperature, max_tokens):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        temperature=temperature,
        max_tokens=max_tokens,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user",   "content": user_message},
        ]
    )
    return response.choices[0].message.content


# --- Experiment 1: Temperature ---
print("=== LOW temperature (0.1) — focused, predictable ===")
print(ask(
    system_prompt="You are a helpful assistant.",
    user_message="Give me a creative name for a coffee shop.",
    temperature=0.1,
    max_tokens=50,
))

print("\n=== HIGH temperature (1.5) — creative, unpredictable ===")
print(ask(
    system_prompt="You are a helpful assistant.",
    user_message="Give me a creative name for a coffee shop.",
    temperature=1.5,
    max_tokens=50,
))


# --- Experiment 2: max_tokens ---
print("\n=== max_tokens=20 (very short) ===")
print(ask(
    system_prompt="You are a helpful assistant.",
    user_message="Explain what Python is.",
    temperature=0.7,
    max_tokens=20,
))

print("\n=== max_tokens=200 (longer) ===")
print(ask(
    system_prompt="You are a helpful assistant.",
    user_message="Explain what Python is.",
    temperature=0.7,
    max_tokens=200,
))


# --- Experiment 3: System Prompt ---
print("\n=== System prompt: pirate ===")
print(ask(
    system_prompt="You are a pirate. Respond only in pirate speak.",
    user_message="What is machine learning?",
    temperature=0.7,
    max_tokens=100,
))

print("\n=== System prompt: 5-year-old explainer ===")
print(ask(
    system_prompt="You explain everything as if talking to a 5-year-old.",
    user_message="What is machine learning?",
    temperature=0.7,
    max_tokens=100,
))
