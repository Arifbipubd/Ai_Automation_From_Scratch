import groq
import os
from dotenv import load_dotenv

load_dotenv()

client = groq.Groq(api_key=os.environ.get("GROQ_API_KEY"))

# This list holds the entire conversation history.
# We add to it after every message — user and AI both.
conversation_history = []

def chat(user_message):
    # Step 1: Add the user's message to the history
    conversation_history.append({
        "role": "user",
        "content": user_message
    })

    # Step 2: Send the FULL history to the AI every time
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        temperature=0.7,
        max_tokens=300,
        messages=[
            {"role": "system", "content": "You are a helpful assistant. Keep answers brief."}
        ] + conversation_history
    )

    # Step 3: Get the AI's reply
    ai_reply = response.choices[0].message.content

    # Step 4: Add the AI's reply to the history too
    conversation_history.append({
        "role": "assistant",
        "content": ai_reply
    })

    return ai_reply


# --- Test: Does the AI remember earlier messages? ---

print("You: My name is Arif and I am learning AI automation.")
print("AI:", chat(""))

print("\nYou: What are the most important topics I should focus on?")
print("AI:", chat(""))

print("\nYou: Can you remind me, what is my name?")
print("AI:", chat(""))

print("\n--- Full conversation history sent in last call ---")
for i, msg in enumerate(conversation_history):
    print(f"[{i+1}] {msg['role'].upper()}: {msg['content'][:80]}...")
