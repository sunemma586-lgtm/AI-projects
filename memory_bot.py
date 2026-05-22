from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))
# File where conversations are saved
MEMORY_FILE = "chat_memory.json"

# Load previous conversations if they exist
def load_memory():
    if os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "r") as f:
            return json.load(f)
    return [{"role": "system", "content": """You are NaijaBot Emeka, 
    Emma's personal Python coding assistant. You speak with Nigerian 
    warmth, use pidgin where natural, and help debug Python code. 
    Keep responses clear and encouraging."""}]

# Save conversations to file
def save_memory(messages):
    with open(MEMORY_FILE, "w") as f:
        json.dump(messages, f, indent=2)

# Load existing memory
messages = load_memory()

print("NaijaBot Emeka Ready! Type 'quit' to exit, 'forget' to clear memory")
print("-" * 40)

while True:
    user_input = input("You: ")

    if user_input.lower() == "quit":
        save_memory(messages)
        print("Memory saved! Later!")
        break

    if user_input.lower() == "forget":
        os.remove(MEMORY_FILE)
        print("Memory cleared! Fresh start!")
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