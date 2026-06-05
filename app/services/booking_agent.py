from openai import OpenAI
import json

client = OpenAI()


def extract_booking_info(message: str):

    prompt = f"""
Extract booking details from text.

Return ONLY JSON:
{
 "name": "Bibek panday",
 "email": "bibekpanday9899@gmail.com",
 "date": "19/04/2026",
 "time": "6pm"
}

Text:
{message}
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return json.loads(response.choices[0].message.content)