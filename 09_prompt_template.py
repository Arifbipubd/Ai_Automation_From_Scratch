import groq
import os
from dotenv import load_dotenv

load_dotenv()

client = groq.Groq(api_key=os.environ.get("GROQ_API_KEY"))

def ask(system_prompt, user_message):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        temperature=0.7,
        max_tokens=300,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user",   "content": user_message},
        ]
    )
    return response.choices[0].message.content


# --- Prompt template using f-strings ---
def review_prompt(product, audience):
    return f"""You are a product reviewer writing for {audience}.
Keep the review under 3 sentences.
Always end with a rating out of 10."""


def email_prompt(tone, sender_name):
    return f"""You are an email writer.
Write in a {tone} tone.
Sign off the email as: {sender_name}"""


# --- Reusing the same template with different inputs ---
print("=== Product review for tech enthusiasts ===")
print(ask(
    system_prompt=review_prompt(product="Wireless Headphones", audience="tech enthusiasts"),
    user_message="Write a review for Wireless Headphones."
))

print("\n=== Same product, different audience ===")
print(ask(
    system_prompt=review_prompt(product="Wireless Headphones", audience="elderly people who are not tech savvy"),
    user_message="Write a review for Wireless Headphones."
))


print("\n=== Professional email ===")
print(ask(
    system_prompt=email_prompt(tone="formal and professional", sender_name="Arif"),
    user_message="Write an email requesting a meeting with a client."
))

print("\n=== Same email, casual tone ===")
print(ask(
    system_prompt=email_prompt(tone="casual and friendly", sender_name="Arif"),
    user_message="Write an email requesting a meeting with a client."
))
