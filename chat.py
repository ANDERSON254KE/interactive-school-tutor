import os
from dotenv import load_dotenv
from groq import Groq




load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

client = Groq(api_key=GROQ_API_KEY)

def chat_groq(messages, model="gemma2-9b-it"):
    """
    Send a chat message to Groq API and return the response.
    """
    try:
        response = client.chat.completions.create(
            model=model,
            messages=messages
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"❌ Error: {str(e)}"
