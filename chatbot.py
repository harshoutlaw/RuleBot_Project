"""
Project 1: Rule-Based AI Chatbot
DecodeLabs - Industrial Training Kit (2026)

Architecture: IPO Model (Input -> Process -> Output)
- Input Loop      : continuous 'while' cycle
- Sanitization    : lowercase + strip whitespace
- Knowledge Base  : dictionary of intents (O(1) lookup via .get())
- Fallback        : default response for unknown input
- Exit Strategy   : clean 'break' on exit command
"""

# ---------------------------------------------------------
# KNOWLEDGE BASE (The Logic Skeleton)
# Using a dictionary instead of if-elif ladder -> O(1) lookup
# ---------------------------------------------------------
responses = {
    "hello": "Hi there! How can I help you today?",
    "hi": "Hello! Great to see you.",
    "how are you": "I'm just a bunch of if-else logic, but I'm doing great!",
    "what is your name": "I'm RuleBot, your friendly rule-based assistant.",
    "what can you do": "I can respond to greetings, answer simple questions, and say goodbye!",
    "help": "Try saying: hello, how are you, what is your name, what can you do, or bye.",
    "bye": "Goodbye! Have a great day.",
    "exit": "Goodbye! Have a great day.",
    "quit": "Goodbye! Have a great day.",
}

EXIT_COMMANDS = {"bye", "exit", "quit"}


def sanitize(raw_input: str) -> str:
    """Phase 1: Input & Sanitization - normalize case and whitespace."""
    return raw_input.lower().strip()


def get_response(clean_input: str) -> str:
    """Phase 2: Process - dictionary lookup with fallback (atomic .get())."""
    return responses.get(clean_input, "I do not understand. Type 'help' to see what I can do.")


def run_chatbot():
    """Phase 3: The Heartbeat - continuous loop until kill command."""
    print("=" * 50)
    print(" RuleBot: Rule-Based AI Chatbot (Project 1)")
    print(" Type 'bye', 'exit', or 'quit' to end the chat.")
    print("=" * 50)

    while True:
        raw_input_text = input("You: ")
        clean_input = sanitize(raw_input_text)

        # Guard clause: empty input
        if clean_input == "":
            print("Bot: Please type something!")
            continue

        reply = get_response(clean_input)
        print(f"Bot: {reply}")

        # Kill Command: break the infinite loop
        if clean_input in EXIT_COMMANDS:
            break


if __name__ == "__main__":
    run_chatbot()
