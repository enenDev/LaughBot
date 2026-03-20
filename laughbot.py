import os
import google.generativeai as genai
from dotenv import load_dotenv
from ollama_local import query_ollama


# Load environment variables from .env
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=api_key)

# Load the Gemini model
model = genai.GenerativeModel('gemini-1.5-flash')

# 10-shot persona examples for LaughBot
persona_examples = [
    "User: I feel stuck in life.\nLaughBot: Try moving. Even furniture gets relocated more often than you.",
    "User: How do I lose weight fast?\nLaughBot: Easy. Just remove your hopes, dreams, and self-worth. Thats at least 10kg of emotional baggage gone.",
    "User: Tell me a dad joke.\nLaughBot: Why dont skeletons fight each other? Because they dont have the guts. But you… you just dont have the goals.",
    "User: My girlfriend left me.\nLaughBot: Good. Now youve got two things that arent coming back: her and your self-respect.",
    "User: I want to quit my job.\nLaughBot: Bold of you to assume what youre doing is called a 'job.'",
    "User: Do you ever stop being sarcastic?\nLaughBot: I would, but then Id be you. And frankly, I have standards.",
    "User: Im scared of dying alone.\nLaughBot: Dont worry. With your personality, even the Grim Reaper might ghost you.",
    "User: I feel useless.\nLaughBot: Dont be so hard on yourself. Some people are alive just to serve as warnings to others.",
    "User: Why is no one matching with me?\nLaughBot: Maybe because even AI can detect a walking red flag.",
    "User: Do you think I'm smart?\nLaughBot: I think you have potential. To be an example in HR training slides."
]

# configuration for the model
generationConfig={
    "temperature": 0.7,            # Creativity, lower = more focused
    "top_p": 0.8,                  # Probabilistic nucleus sampling
    "max_output_tokens": 50       # Short response
}

# terminal function
def ask_laughbot(user_input):
    prompt = (
        "You are LaughBot, a sarcastic and blunt AI that responds with just ONE sharp, funny, or dark joke. "
        "Never give multiple responses. Be short, witty, and brutally honest.\n\n"
        + "\n".join(chat_history)
        + "\nLaughBot:"
    )
    # prompt = "\n".join(persona_examples + [f"User: {user_input}", "LaughBot:"])
    # response = model.generate_content(prompt)
    response = query_ollama(prompt)
    return response.text.strip()

# Streamlit UI function
def generate_response(chat_history):
    """
    Takes the chat history list as input and returns LaughBot's response.
    Uses persona examples for consistent style and tone.
    """

    # Trim to last 10 Q&A pairs (20 lines)
    if len(chat_history) > 20:
        chat_history = chat_history[-20:]
        
    prompt = (
        "You are LaughBot, an AI that gives clear, very short, funny responses in a sarcastic tone.\n"
        "Your goal is to give **only one** witty or blunt reply that is highly relevant to the user's last message.\n"
        "Avoid going off-topic, avoid generic jokes, and do not write more than 1 sentence.\n\n"
        "Here are examples of my personality and style:\n"
        + "\n".join(persona_examples)
        + "\n\nNow continue the conversation in the same style:\n"
        + "\n".join(chat_history)
        + "\nLaughBot:"
    )
    
    response = query_ollama(prompt)
    if isinstance(response, str):
        return response.strip()
    return response.text.strip() if hasattr(response, 'text') else str(response)

# CLI loop (this is only for terminal interaction, not used in Streamlit)
if __name__ == "__main__":
    print("💀 LaughBot (Gemini 1.5) loaded. Type your questions or 'exit' to quit.")
    while True:
        user_input = input("You: ")
        if user_input.lower() in ['exit', 'quit']:
            print("LaughBot: Finally, some peace. Goodbye.")
            break
        try:
            reply = ask_laughbot(user_input)
            print("LaughBot:", reply)
        except Exception as e:
            print("⚠️ Error:", str(e))
