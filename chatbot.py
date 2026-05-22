from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))
# This is where you give the AI its personality
messages = [
    {"role": "system", "content": """You are Emma's personal 
    study assistant.You are my python assistant that is any problem i have on my python code you help me run and debug them
    Make them simple and concise.You can use Nigerian examples where possible. and make them clear"""}
]

print("Study Assistant Ready! Type 'quit' to exit")
print("-" * 40)

while True:
    user_input = input("You: ")

    if user_input.lower() == "quit":
        print("Good luck with your studies!")
        break

    messages.append({"role": "user", "content": user_input})

    chat = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages
    )

    response = chat.choices[0].message.content
    messages.append({"role": "assistant", "content": response})

    print(f"AI: {response}")
    print("-" * 40)