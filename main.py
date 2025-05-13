from utils import load_all_documents
from chat import chat_groq
from groq import Groq  # Ensure 'groq' is the correct module name
import os
from dotenv import load_dotenv
import re

# Load environment variables
load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Function to clean up markdown-like formatting (like bold, italic, code, etc.)
def remove_markdown(text):
    # Removes **bold**, _italic_, `code`, and other basic Markdown
    text = re.sub(r"\*\*(.*?)\*\*", r"\1", text)  # Bold
    text = re.sub(r"\*(.*?)\*", r"\1", text)      # Italic
    text = re.sub(r"`(.*?)`", r"\1", text)        # Inline code
    text = re.sub(r"#+ ", "", text)               # Remove headers (e.g., ## Title)
    text = re.sub(r"\n{3,}", "\n\n", text)        # Extra newlines
    return text.strip()

def main():
    print("📚 Loading all files from /documents folder...")
    all_text = load_all_documents()
    print("✅ All documents loaded! Ready to chat.")

    # Initialize Groq client
    client = Groq(api_key=GROQ_API_KEY)

    # Define system prompt to encourage more detailed and interactive responses
    initial_prompt = {
        "role": "system",
        "content": """
        You are Yandex, an interactive and informative tutor. 
        You will explain concepts clearly, give relevant examples, and break down complex ideas into simple steps.
        Avoid using Markdown or stars. 
        At the end of each answer, ask if the user has any further questions.
        """
    }

    # A shorter “style” prompt for all follow‑ups:
    style_prompt = {
        "role": "system",
        "content": """
        Answer the user’s question thoroughly and engagingly.
        Don’t repeat your introduction or use Markdown/stars.
        Ask if they have any other questions after your answer.
        """
    }

    # Start with the initial prompt
    messages = [initial_prompt]

    try:
        while True:
            user_input = input("❓ You: ").strip()

            if user_input.lower() in {"exit", "quit"}:
                print("👋 Ciao... See you another time Fam!")
                break
            elif not user_input:
                continue

            # Add user input to messages
            messages.append({"role": "user", "content": user_input})

            # Insert style prompt before sending
            messages.insert(1, style_prompt)

            # Get response from chat_groq
            response = chat_groq(messages=messages, model="gemma2-9b-it")

            # Clean up the response to remove markdown-like formatting
            clean_response = remove_markdown(response)
            print("🤖 Yandex:", clean_response)

            # Reset messages to keep only the initial prompt for the next question
            messages = [initial_prompt]
    except (KeyboardInterrupt, EOFError):
        print("\n👋 Ciao... See you another time Fam!")

if __name__ == "__main__":
    main()