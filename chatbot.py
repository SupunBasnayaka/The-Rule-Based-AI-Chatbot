def run_chatbot():
    # Knowledge Base: Dictionary with 5+ intents (Key-Value pairs)
    responses = {
        "hello": "Hello there! Welcome to DecodeLabs. How can I assist you today?",
        "hi": "Hi! Ready to build some logic engines?",
        "how are you": "I am operating at peak efficiency, thank you!",
        "help": "I can answer basic questions about our AI tracks, greetings, or project info. Try asking about 'projects' or 'skills'.",
        "projects": "Project 1 focuses on Rule-Based Chatbots, while upcoming modules cover vector embeddings and LLM guardrails.",
        "skills": "Key skills for this module include: Control Flow, Sanitization Logic, and Hash Map Lookups ($O(1)$).",
        "exit": "Goodbye! Shutting down the logic engine."
    }

    print("--- DecodeLabs AI Guardrail System Online ---")
    print("Type 'exit' to terminate the session.\n")

    # The Heartbeat: Continuous Loop
    while True:
        # Phase 1: Input & Sanitization
        raw_input_str = input("You: ")
        clean_input = raw_input_str.lower().strip()

        # Check for Exit Strategy explicitly or via dictionary lookup
        if clean_input == "exit" or clean_input == "quit":
            print(f"Bot: {responses['exit']}")
            break

        # Professional Approach: Atomic operation using .get() for lookup + fallback
        reply = responses.get(clean_input, "I do not understand. Try typing 'help' for options.")
        
        print(f"Bot: {reply}\n")

if __name__ == "__main__":
    run_chatbot()