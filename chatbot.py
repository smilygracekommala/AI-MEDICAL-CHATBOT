import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(
    api_key=os.getenv("GOOGLE_API_KEY")
)

model = genai.GenerativeModel("gemini-1.5-flash")

def medical_chat(query):

    prompt = f"""
    You are a medical assistant.

    User Question:
    {query}

    Give educational medical advice.
    Mention doctor consultation when needed.
    """

    response = model.generate_content(prompt)

    return response.text
