import random
import string
from datetime import datetime


def chatbot_response(user_input):
    user_input = user_input.lower().strip()
    user_input = user_input.translate(
        str.maketrans("", "", string.punctuation))
    
    if any(word in user_input for word in ["hi", "hello", "hey"]):
        return random.choice([
            "Hello! Nice to meet you.",
            "Hi there!",
            "Hey! How can I help you today?"])

    if "how are you" in user_input:
        return random.choice([
            "I'm doing great! Thanks for asking.",
            "I'm fine! Hope you're having a wonderful day.",
            "Doing well! How about you?"])

    if any(phrase in user_input for phrase in [
        "what is your name",
        "whats your name",
        "who are you",
        "your name"]):
        return random.choice([
            "I'm Simple Bonsai but you can call me Simple :), a Python chatbot.",
            "My name is Bonsai.",
            "You can call me Simple!"])

    # Creator
    if any(phrase in user_input for phrase in [
        "who created you",
        "who made you"]):
        return "I was created using Python."

    if any(word in user_input for word in [
        "thanks",
        "thank you"]):
        return random.choice([
            "You're welcome!",
            "Glad I could help!",
            "Anytime!"])

    if "what can you do" in user_input:
        return ("I can greet you, tell the date and time, "
                "solve simple math, tell jokes, motivate you, "
                "and save our chat history.")

    if "help" in user_input:
        return """
I can:
• Greet you
• Tell my name
• Tell the date
• Tell the time
• Tell the day
• Solve simple math (Example: 5+10)
• Tell jokes
• Give motivation
• Respond to thanks
• Exit when you type bye
"""

    if "date" in user_input:
        return "Today's date is " + datetime.now().strftime("%d %B %Y")
    if "time" in user_input:
        return "Current time is " + datetime.now().strftime("%I:%M %p")
    if "day" in user_input:
        return "Today is " + datetime.now().strftime("%A")
    if "joke" in user_input:
        return random.choice([
            "Why do programmers prefer dark mode? Because light attracts bugs!",
            "Why did the Python programmer wear glasses? Because they couldn't C.",
            "Debugging is like being a detective in a crime movie where you're also the murderer."])

    if "motivate" in user_input or "motivation" in user_input:
        return random.choice([
            "Believe in yourself. Every expert was once a beginner.",
            "Success comes from consistency.",
            "Small progress every day adds up to big results."])

    try:
        expression = user_input.replace(" ", "")
        if any(op in expression for op in ["+", "-", "*", "/"]):
            answer = eval(expression)
            return f"The answer is {answer}"
    except:
        pass

    if any(word in user_input for word in ["bye", "exit", "quit"]):
        return random.choice([
            "Goodbye! Have a wonderful day!",
            "See you later!",
            "Bye! Take care!"])

    return "Sorry, I don't understand that. Type 'help' to see what I can do."


print("=" * 35)
print("         SIMPLE CHATBOT")
print("=" * 35)
print("Type 'help' to see available commands.")
print("Type 'bye' to exit.\n")

chat_history = []

while True:

    user_message = input("You: ")
    response = chatbot_response(user_message)
    print("Bot:", response)
    chat_history.append(f"You: {user_message}")
    chat_history.append(f"Bot: {response}")
    if user_message.lower().strip() in ["bye", "exit", "quit"]:
        break

with open("chat_history.txt", "w") as file:
    for line in chat_history:
        file.write(line + "\n")

print("\nConversation saved to chat_history.txt")