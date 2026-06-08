import groq
import os
from dotenv import load_dotenv

load_dotenv()

client = groq.Groq(api_key=os.environ.get("GROQ_API_KEY"))

conversation_history = []

def chat(user_message):
    conversation_history.append({"role": "user", "content": user_message})

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        temperature=0.7,
        max_tokens=300,
        messages=[
            {"role": "system", "content": "You are a helpful assistant. Keep answers brief."}
        ] + conversation_history
    )

    ai_reply = response.choices[0].message.content
    conversation_history.append({"role": "assistant", "content": ai_reply})

    return ai_reply


print("Chatbot ready. Type 'quit' to exit.\n")

while True:
    user_input = input("You: ")

    if user_input.lower() == "quit":
        print("Goodbye!")
        break

    reply = chat(user_input)
    print(f"AI: {reply}\n")
