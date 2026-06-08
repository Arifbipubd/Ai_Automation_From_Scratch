import groq
import os
from dotenv import load_dotenv

load_dotenv()

client = groq.Groq(api_key=os.environ.get("GROQ_API_KEY"))

def ask(system_prompt, user_message):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        temperature=0.3,
        max_tokens=400,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user",   "content": user_message},
        ]
    )
    return response.choices[0].message.content


PROBLEM = "A shop buys a item for $40 and sells it for $50. Then buys it back for $60 and sells again for $70. What is the total profit?"

# --- Without chain of thought ---
print("=== WITHOUT chain of thought ===")
print(ask(
    system_prompt="You are a math assistant. Give only the final answer.",
    user_message=PROBLEM
))

# --- With chain of thought ---
print("\n=== WITH chain of thought ===")
print(ask(
    system_prompt="You are a math assistant. Think through the problem step by step before giving the final answer.",
    user_message=PROBLEM
))

# --- Few-shot chain of thought ---
print("\n=== FEW-SHOT chain of thought ===")
print(ask(
    system_prompt="""You are a math assistant. Always think step by step.

Example:
Problem: A store buys a book for $10 and sells it for $15. What is the profit?
Step 1: Selling price = $15
Step 2: Cost price = $10
Step 3: Profit = $15 - $10 = $5
Answer: $5

Now solve the next problem in the same format.""",
    user_message=f"Problem: {PROBLEM}"
))
