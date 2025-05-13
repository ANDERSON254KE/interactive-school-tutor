import openai

openai.api_key = "YOUR_GROQ_API_KEY"
openai.api_base = "https://api.groq.com/openai/v1"

def ask_groq(file_text, question):
    system_prompt = f"""
You are Yandex, a helpful study assistant like a teacher  for university students in Kenya. 
Answer questions based on the content below and dont put stars in your answer also ask in the end if they have any questions for you :

{file_text[:8000]}  # LLaMA3 supports 8k tokens max; can optimize later
    """
    try:
        response = openai.ChatCompletion.create(
            model="llama3-70b-8192",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": question}
            ]
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Something went wrong: {e}"
