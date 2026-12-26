
print("===== MY FIRST AI CHATBOT =====")

name = input("Enter your name: ")

print("Welcome", name)

def chatbot(question):

    question = question.lower()

    if "hello" in question:
        return "Hello! How can I help you?"

    elif "ai" in question:
        return "AI means Artificial Intelligence."

    elif "cybersecurity" in question:
        return "Cybersecurity protects computers and networks."

    elif "python" in question:
        return "Python is a programming language."

    else:
        return "Sorry, I don't know that answer yet."


while True:

    user_question = input("\nAsk something (type exit to stop): ")

    if user_question.lower() == "exit":
        print("Goodbye!")
        break

    answer = chatbot(user_question)

    print("Chatbot:", answer)
