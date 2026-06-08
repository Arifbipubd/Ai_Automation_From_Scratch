import groq
import os
import json
from dotenv import load_dotenv

load_dotenv()

client = groq.Groq(api_key=os.environ.get("GROQ_API_KEY"))

def ask(system_prompt, user_message):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        temperature=0.1,
        max_tokens=300,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user",   "content": user_message},
        ]
    )
    return response.choices[0].message.content


# --- Plain text output (hard to use in code) ---
print("=== PLAIN TEXT output ===")
plain = ask(
    system_prompt="You are a product reviewer.",
    user_message="Review this product: Wireless Headphones"
)
print(plain)


# --- Forced JSON output ---
print("\n=== FORCED JSON output ===")
raw_json = ask(
    system_prompt="""You are a product reviewer.
Always respond with valid JSON only. No extra text before or after.
Use this exact structure:
{
  "product": "product name",
  "rating": a number from 1 to 10,
  "pros": ["pro1", "pro2"],
  "cons": ["con1", "con2"],
  "verdict": "one sentence summary"
}""",
    user_message="Review this product: Wireless Headphones"
)
print(raw_json)


# --- Parse the JSON and use it in code ---
print("\n=== PARSED JSON — using values in code ===")
data = json.loads(raw_json)

print(f"Product : {data['product']}")
print(f"Rating  : {data['rating']}/10")
print(f"Pros    : {', '.join(data['pros'])}")
print(f"Cons    : {', '.join(data['cons'])}")
print(f"Verdict : {data['verdict']}")
