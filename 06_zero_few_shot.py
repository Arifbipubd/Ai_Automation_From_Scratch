import groq
import os
from dotenv import load_dotenv

load_dotenv()

client = groq.Groq(api_key=os.environ.get("GROQ_API_KEY"))

def ask(system_prompt, user_message):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        temperature=0.3,
        max_tokens=200,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user",   "content": user_message},
        ]
    )
    return response.choices[0].message.content


# --- Zero-shot: no examples, just ask ---
print("=== ZERO-SHOT ===")
print(ask(
    system_prompt="You are a sentiment analyzer.",
    user_message="Classify the sentiment of this text: 'The product broke after one day. Terrible quality.'"
))


# --- Few-shot: give examples first, then ask ---
print("\n=== FEW-SHOT ===")
print(ask(
    system_prompt="""You are a sentiment analyzer.
Here are some examples of how to respond:

Text: "I love this product, it works perfectly!"
Sentiment: POSITIVE

Text: "Okay I guess, nothing special."
Sentiment: NEUTRAL

Text: "Worst purchase I have ever made."
Sentiment: NEGATIVE

Now classify the next text in the same format.""",

    user_message="Text: 'The product broke after one day. Terrible quality.'"
))


# --- Few-shot with custom format ---
print("\n=== FEW-SHOT with custom format ===")
print(ask(
    system_prompt="""You extract key information from text.
Here are examples of the format to use:

Text: "John is a 28 year old engineer from Berlin."
Output: Name: John | Age: 28 | Job: Engineer | City: Berlin

Text: "Sara, 35, works as a designer in Tokyo."
Output: Name: Sara | Age: 35 | Job: Designer | City: Tokyo

Follow the exact same format.""",

    user_message="Text: 'Ahmed is a 42 year old doctor from Cairo.'"
))
