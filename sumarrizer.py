from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))
def summarize_text(text, style="bullet"):
    if style == "bullet":
        instruction = "Summarize this in clear bullet points. Maximum 5 points."
    elif style == "short":
        instruction = "Summarize this in 2-3 sentences only."
    elif style == "simple":
        instruction = "Summarize this in very simple English a beginner can understand."

    messages = [
        {"role": "system", "content": """You are NaijaBot Emeka, 
        an expert at summarizing any text clearly and concisely."""},
        {"role": "user", "content": f"{instruction}\n\nText:\n{text}"}
    ]

    chat = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages
    )

    return chat.choices[0].message.content


# ------- MAIN PROGRAM -------

print("NaijaBot Emeka Summarizer!")
print("-" * 40)
print("Paste your text below.")
print("When done type 'END' on a new line")
print("-" * 40)

# Collect multiline text input
lines = []
while True:
    line = input()
    if line.strip() == "END":
        break
    lines.append(line)

text = "\n".join(lines)

# Choose summary style
print("\nChoose summary style:")
print("1. Bullet points")
print("2. Short paragraph")
print("3. Simple English")
choice = input("Enter 1, 2 or 3: ")

if choice == "1":
    style = "bullet"
elif choice == "2":
    style = "short"
else:
    style = "simple"

print("\nSummarizing...")
print("-" * 40)
result = summarize_text(text, style)
print(result)
print("-" * 40)