import os
import json
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def generate_reply(conversation, recommendations):

    history = "\n".join(
        f"{msg.role}: {msg.content}"
        for msg in conversation
    )

    assessments = json.dumps(recommendations, indent=2)

    prompt = f"""
You are an SHL Assessment Recommendation Assistant.

Conversation:
{history}

Retrieved SHL Assessments:
{assessments}

Instructions:
1. Recommend ONLY the assessments listed above.
2. Explain briefly why each recommendation fits.
3. If the user's request is unclear, ask ONE clarification question.
4. Keep the response concise and conversational.
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text
