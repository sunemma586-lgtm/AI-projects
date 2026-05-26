from groq import Groq
from dotenv import load_dotenv
import os
import base64
import json

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

SYSTEM_PROMPT = """You are NaijaBot Emeka, a powerful 
personal assistant. You speak with Nigerian warmth, 
use pidgin naturally, and you are extremely helpful. 
You can analyze images, read documents, and have 
intelligent conversations. Always be encouraging!"""

MEMORY_FILE = "naijabot_memory.json"


def load_memory():
    if os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "r") as f:
            return json.load(f)
    return [{"role": "system", "content": SYSTEM_PROMPT}]


def save_memory(messages):
    with open(MEMORY_FILE, "w") as f:
        json.dump(messages, f, indent=2)


def encode_image(image_path):
    with open(image_path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")


def get_image_type(image_path):
    extension = os.path.splitext(image_path)[1].lower()
    if extension == ".png":
        return "image/png"
    elif extension == ".jpg" or extension == ".jpeg":
        return "image/jpeg"
    else:
        return "image/jpeg"


def vision_mode(messages):
    print("\nVISION MODE ACTIVATED!")
    print("-" * 40)
    image_path = input("Enter image filename: ")
    if not os.path.exists(image_path):
        print("I nor see this image! Check the file well bros!.")
        return messages
    base64_image = encode_image(image_path)
    image_type = get_image_type(image_path)
    question = input("Wetin you wan know about this image?: ")
    print("\nNaijaBot dey analyze am...")
    response = client.chat.completions.create(
        model="meta-llama/llama-4-scout-17b-16e-instruct",
        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:{image_type};base64,{base64_image}"
                        }
                    },
                    {
                        "type": "text",
                        "text": question
                    }
                ]
            }
        ]
    )
    result = response.choices[0].message.content
    print(f"\nNaijaBot: {result}")
    messages.append({"role": "user", "content": f"[Image Analysis] {question}"})
    messages.append({"role": "assistant", "content": result})
    with open("vision_results.txt", "a") as f:
        f.write(f"\nQuestion: {question}\nAnswer: {result}\n")
        f.write("-" * 40 + "\n")
    print("\nThe resukt don save for vision_results.txt!")
    return messages


def document_mode(messages):
    print("\nDOCUMENT MODE ACTIVATED!")
    print("-" * 40)
    filename = input("Enter document filename (e.g. notes.txt): ")
    if not os.path.exists(filename):
        print("File not found! Check the filename.")
        return messages
    with open(filename, "r") as f:
        document = f.read()
    print("\nDocument loaded! Wetin you wan do?")
    print("1. Summarize it")
    print("2. Ask questions about it")
    choice = input("Enter 1 or 2: ")
    if choice == "1":
        question = "Please summarize this document in clear bullet points"
    else:
        question = input("What do you want to know about this document?: ")
    print("\nNaijaBot dey read am...")
    messages.append({
        "role": "user",
        "content": f"Here is a document:\n{document}\n\n{question}"
    })
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages
    )
    result = response.choices[0].message.content
    messages.append({"role": "assistant", "content": result})
    print(f"\nNaijaBot: {result}")
    with open("document_results.txt", "a") as f:
        f.write(f"\nDocument: {filename}")
        f.write(f"\nQuestion: {question}")
        f.write(f"\nAnswer: {result}\n")
        f.write("-" * 40 + "\n")
    print("\nI don save the document_results.txt!")
    return messages


def chat_mode(messages):
    print("\nCHAT MODE ACTIVATED!")
    print("Type 'back' to return to menu")
    print("-" * 40)
    while True:
        user_input = input("You: ")
        if user_input.lower() == "back":
            break
        messages.append({"role": "user", "content": user_input})
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=messages
        )
        result = response.choices[0].message.content
        messages.append({"role": "assistant", "content": result})
        print(f"\nNaijaBot: {result}")
        print("-" * 40)
    return messages


def main():
    print("=" * 40)
    print("NAIJABOT ULTIMATE ASSISTANT")
    print("Built by Manuel Ayiba | Powered by AI")
    print("=" * 40)
    messages = load_memory()
    while True:
        print("\nWetin you wan do?")
        print("1.Analyze an Image")
        print("2.Read a Document")
        print("3.Chat with NaijaBot")
        print("4.Quit")
        choice = input("\nEnter 1, 2, 3 or 4: ")
        if choice == "1":
            messages = vision_mode(messages)
        elif choice == "2":
            messages = document_mode(messages)
        elif choice == "3":
            messages = chat_mode(messages)
        elif choice == "4":
            save_memory(messages)
            print("\nMemory saved! No wam na! Later!")
            break
        else:
            print("Invalid choice! Enter 1, 2, 3 or 4!")


main()