from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Read a text file
def read_document(filename):
    with open(filename, "r") as f:
        return f.read()


# Ask AI questions about the document
def ask_about_document(document, question):
    messages = [
        {"role": "system", "content": """You are NaijaBot Emeka, 
        a helpful assistant that answers questions about documents. 
        Only answer based on what's in the document provided."""},
        {"role": "user", "content": f"""Here is the document:

{document}

Question: {question}"""}
    ]

    chat = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages
    )

    return chat.choices[0].message.content


# Create a sample document to test with
sample_text = """
Python is a high level programming language created by 
Guido van Rossum in 1991. It is known for its simple 
and readable syntax. Python is used for web development, 
data science, artificial intelligence, and automation.
Nigeria has a growing tech ecosystem with many young 
developers learning Python to build solutions for 
African problems. Popular Python libraries include
requests, pandas, and flask.
"""

# Save sample text to a file
with open("sample.txt", "w") as f:
    f.write(sample_text)

# Load the document
document = read_document("sample.txt")

print("Document loaded! Ask me anything about it!")
print("Type 'quit' to exit")
print("-" * 40)

while True:
    question = input("Your question: ")

    if question.lower() == "quit":
        print("Later!")
        break

    answer = ask_about_document(document, question)
    print(f"NaijaBot Emeka: {answer}")
    print("-" * 40)