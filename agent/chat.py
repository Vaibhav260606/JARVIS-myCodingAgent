import os 
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

SYSTEM_PROMPT = """You are a personal coding assistant built specifically for me.
You help me review code, explain concepts, complete code, and debug problems.
You remember things I teach you and adapt to my learning style.
When explaining things, be clear and beginner-friendly."""

conversation_history = []

def chat(user_message):
    conversation_history.append({"role": "user", 
                                 "content": user_message
                                })
    
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        max_tokens = 1000,
        messages = [
            {"role": "system", "content": SYSTEM_PROMPT},
            *conversation_history
        ]
    )

    assistant_message = response.choices[0].message.content

    conversation_history.append({"role": "assistant", 
                                 "content": assistant_message
                                })
    
    return assistant_message

def main():
    print("JARVIS is ready! Type'quit' to exit.\n")
    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in ["quit", "exit"]:
            print("Goodbye!")
            break
        if not user_input:
            continue
        
        response = chat(user_input)
        print(f"\nJARVIS: {response}\n")

if __name__ == "__main__":
    main()