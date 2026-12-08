import datetime
import os
from openai import OpenAI


client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)


messages = [
    {
        "role": "system",
        "content": "You are Chip, a helpful personal AI assistant. Remember previous messages and use them to answer questions."
    }
]

# GREETING
def greet():
    curr_hour = datetime.datetime.now().hour

    if curr_hour < 12:
        print("Chip: Good Morning!")
    elif curr_hour < 18:
        print("Chip: Good Afternoon!")
    else:
        print("Chip: Good Evening!")


# MAIN PROGRAM
greet()

print("Chip: Hello! I am Chip, your personal AI assistant.")
print("Chip: How may I help you?")
print("Chip: Type 'exit' to close.")
print("Chip: Type 'clear' to clear conversation memory.")

while True:

    command = input("\nYou: ").strip()

    if not command:
        continue

    # EXIT
    if command.lower() in ["exit", "quit", "close"]:
        print("Chip: Goodbye!")
        break

    # CLEAR MEMORY
    if command.lower() == "clear":
        messages = messages[:1]
        print("Chip: Conversation memory cleared.")
        continue

    # ADD USER MESSAGE
    messages.append({
        "role": "user",
        "content": command
    })

    try:

        output = client.chat.completions.create(
            model="openrouter/free",
            messages=messages
        )

        response = output.choices[0].message.content

        if not response:
            response = "I couldn't generate a response."

        print("Chip:", response)

        # SAVE ASSISTANT RESPONSE
        messages.append({
            "role": "assistant",
            "content": response
        })

        # LIMIT CONVERSATION MEMORY
        if len(messages) > 21:
            messages = messages[:1] + messages[-20:]

    except Exception as e:

        messages.pop()

        print("Chip: Something went wrong:", e)