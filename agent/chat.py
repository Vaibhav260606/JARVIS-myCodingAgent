import os 
from groq import Groq
from dotenv import load_dotenv
from agent.memory import (load_history, save_history, clear_history, teach, forget, show_knowledge, build_knowledge_prompt)

load_dotenv()

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

BASE_SYSTEM_PROMPT = """You are a personal coding assistant built specifically for me.
You help me review code, explain concepts, complete code, and debug problems.
You remember things I teach you and adapt to my learning style.
When explaining things, be clear and beginner-friendly."""

def get_system_prompt():
    # Build the system prompt by combining the base prompt with current knowledge from the knowledge base
    return BASE_SYSTEM_PROMPT + build_knowledge_prompt()

# conversation_history = []

def chat(user_message, history):
    history.append({"role": "user", 
                                 "content": user_message
                                })
    
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        max_tokens = 1000,
        messages = [
            {"role": "system", "content": get_system_prompt()},
            *history
        ]
    )

    assistant_message = response.choices[0].message.content

    history.append({"role": "assistant", 
                    "content": assistant_message
                    })
    
    save_history(history)
    return assistant_message

def print_help():
    print("""
Commands:
  /teach <fact>     Teach the agent something about you
  /forget <index>   Remove a fact by its number
  /knowledge        Show everything the agent knows
  /clear            Clear conversation history
  /help             Show this menu
  quit              Exit
""")

def main():
    print("Your Coding Agent is ready!")
    print("Type /help to see commands.\n")

    history = load_history()
    if history:
        print(f"Loaded {len(history)} messages from last session.\n")

    while True:
        user_input = input("You: ").strip()

        if not user_input:
            continue

        elif user_input.lower() in ["quit", "exit"]:
            print("Goodbye!")
            break

        elif user_input.lower() == "/help":
            print_help()

        elif user_input.lower() == "/knowledge":
            show_knowledge()

        elif user_input.lower() == "/clear":
            clear_history()
            history = []

        elif user_input.lower().startswith("/teach "):
            fact = user_input[7:].strip()
            teach(fact)

        elif user_input.lower().startswith("/forget "):
            try:
                index = int(user_input[8:].strip())
                forget(index)
            except ValueError:
                print("Usage: /forget <number>")

        else:
            response = chat(user_input, history)
            print(f"\nAgent: {response}\n")

if __name__ == "__main__":
    main()