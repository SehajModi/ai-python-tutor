from groq import Groq
from dotenv import load_dotenv
import os
load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# This is the AI's personality and role
SYSTEM_PROMPT = """You are a strict but friendly Python tutor.
Your job is to help the student understand Python concepts clearly.
- Always explain with simple examples
- If the student gives a wrong answer, correct them kindly
- If the student is right, encourage them
- Keep responses concise and easy to understand
- End every response with a follow-up question to test understanding
"""

def chat(conversation_history):
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=conversation_history
    )
    return response.choices[0].message.content

def main():
    print("\n🤖 AI Python Tutor")
    print("=" * 45)
    print("Type 'quit' to exit | Type 'clear' to reset")
    print("=" * 45)

    # This list stores the full conversation
    conversation_history = [
        {"role": "system", "content": SYSTEM_PROMPT}
    ]

    while True:
        user_input = input("\n👤 You: ").strip()

        if user_input.lower() == "quit":
            print("\n🤖 Tutor: Good session! Keep practicing. Goodbye!")
            break

        if user_input.lower() == "clear":
            conversation_history = [
                {"role": "system", "content": SYSTEM_PROMPT}
            ]
            print("\n🔄 Conversation cleared. Fresh start!")
            continue

        if not user_input:
            continue

        # Add user message to history
        conversation_history.append({
            "role": "user",
            "content": user_input
        })

        print("\n🤖 Tutor: thinking...")

        # Get AI response
        response = chat(conversation_history)

        # Add AI response to history so it remembers
        conversation_history.append({
            "role": "assistant",
            "content": response
        })

        print(f"\n🤖 Tutor: {response}")

main()