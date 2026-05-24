import json
import os
from datetime import datetime

HISTORY_FILE = "memory/history.json"
KNOWLEDGE_FILE = "memory/knowledge.json"

def load_json(filepath, default):
    # Load JSON data from a file, or return default if file doesn't exist
    if os.path.exists(filepath):
        with open(filepath, "r") as f:
            return json.load(f)
    try:
        with open(filepath, "r") as f:

            content = f.read().strip()

            if not content:
                return default

            return json.loads(content)

    except json.JSONDecodeError:
        return default

def save_json(filepath, data):
    # Save data to a JSON file
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    with open(filepath, "w") as f:
        json.dump(data, f, indent=4)


# Conversation History

def load_history():
    # Load past conversations from history file
    return load_json(HISTORY_FILE, [])  

def save_history(history):
    # Save conversation history to file
    save_json(HISTORY_FILE, history)

def clear_history():
    # Clear conversation history
    save_json(HISTORY_FILE, [])
    print("Conversation history cleared.")


# Knowledge Base

def load_knowledge():
    # Load knowledge base from file
    knowledge = load_json(KNOWLEDGE_FILE, {"facts": []})

    if not isinstance(knowledge, dict):
        knowledge = {"facts": []}

    if "facts" not in knowledge:
        knowledge["facts"] = []

    return knowledge

def teach(fact):
    # Teach the agent a a new fact about your preferences
    knowledge = load_knowledge()
    entry = {
        "fact": fact,
        "added": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    knowledge["facts"].append(entry)
    save_json(KNOWLEDGE_FILE, knowledge)
    print(f"Learned: {fact}"); 

def forget(index):
    # Forget a fact from the knowledge base by index
    knowledge = load_knowledge()
    if 0 <= index < len(knowledge["facts"]):
        removed = knowledge["facts"].pop(index)
        save_json(KNOWLEDGE_FILE, knowledge)
        print(f"Forgot: {removed['fact']}")
    else:
        print("Invalid index. No fact removed.")

def show_knowledge():
    # Display all facts in the knowledge base
    knowledge = load_knowledge()
    facts = knowledge["facts"]
    if not facts:
        print("Knowledge base is empty. Use \teach to add\n")
        return
    else:
        print("Knowledge Base:")
        for i, entry in enumerate(knowledge["facts"]):
            print(f"{i}: {entry['fact']} (added on {entry['added']})")
        print()

def build_knowledge_prompt():
    # Build a prompt string from the knowledge base to provide context to the agent
    knowledge = load_knowledge()
    facts = knowledge["facts"]
    if not facts:
        return ""
    lines = "\n".join(f"- {e['fact']}" for e in facts)
    return f"\n\nHere is what you know about the user:\n{lines}"