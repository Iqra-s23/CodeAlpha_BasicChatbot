# CodeAlpha Task 4
# Basic Chatbot using Python

def show_menu():
    print("\n========== CHATBOT COMMANDS ==========")
    print("hello")
    print("how are you")
    print("what is your name")
    print("who made you")
    print("python")
    print("time")
    print("date")
    print("help")
    print("thank you")
    print("bye")
    print("======================================")

def chatbot_reply(message):

    if message == "hello":
        return "Hi! Nice to meet you."

    elif message == "hi":
        return "Hello! How can I help you?"

    elif message == "how are you":
        return "I am fine, thanks for asking."

    elif message == "what is your name":
        return "My name is CodeAlpha ChatBot."

    elif message == "who made you":
        return "I was created by a Python student."

    elif message == "python":
        return "Python is a popular programming language."

    elif message == "time":
        return "Sorry, I cannot check real time, but you can see it on your system."

    elif message == "date":
        return "Sorry, I cannot check the current date."

    elif message == "help":
        return "You can ask me simple questions like hello, python, or my name."

    elif message == "thank you":
        return "You are welcome!"

    elif message == "good morning":
        return "Good Morning! Have a great day."

    elif message == "good evening":
        return "Good Evening!"

    elif message == "bye":
        return "Goodbye! Have a nice day."

    else:
        return "Sorry, I don't understand that command."

print("========================================")
print("      WELCOME TO BASIC CHATBOT")
print("========================================")
print("This is a simple rule-based chatbot.")
print("Type 'help' to see available commands.")
print("Type 'bye' to exit the chatbot.")

chat_history = []

while True:

    user_input = input("\nYou: ").lower()

    chat_history.append("User: " + user_input)

    response = chatbot_reply(user_input)

    print("Bot:", response)

    chat_history.append("Bot: " + response)

    if user_input == "help":
        show_menu()

    if user_input == "bye":
        break

print("\n========== CHAT HISTORY ==========")

for message in chat_history:
    print(message)

print("==================================")
print("Chatbot Closed Successfully!")