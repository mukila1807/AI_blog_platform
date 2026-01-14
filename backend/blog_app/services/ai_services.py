import openai
from flask import current_app

def generate_content(prompt):
    """Generate blog content using OpenAI GPT API"""
    openai.api_key = current_app.config["OPENAI_API_KEY"]

    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message["content"]
