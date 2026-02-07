import openai
import os

openai.api_key = os.getenv("OPENAI_API_KEY")

def extract_freight_data(email_body: str):
    prompt = f"""
Extract freight details from this email.
Return JSON with keys:
rate, equipment, pickup, dropoff.

Email:
{email_body}
"""

    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )

    return response.choices[0].message.content
