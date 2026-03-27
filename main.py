import datetime
import time

name = input("Welcome,Enter your name : ")
presentHour = datetime.datetime.now().hour

if 5 <= presentHour <= 11:
    print("Good Morning, ", name)
elif 11 <= presentHour <= 17:
    print("Good afternoon, ", name)
elif 17 <= presentHour <= 20:
    print("Good Night, ", name)


print("Hello Welcome to your persinal  AI Chatbot")
print(
    "You can ask me any question and i will answer you, Type bye to 'exit' from the bot "
)

responses = {
    "hi": "Hello! 👋",
    "hey": "Hey there!",
    "good morning": "Good morning! ☀️",
    "good evening": "Good evening! 🌙",
    "bye": "Goodbye! Have a great day!",
    "thank you": "You're welcome 😊",
    "hello": "Hi, welcome. how can I help you",
    "how are you": "I am very fine. Thank you, How about you",
    "who are you": "I am smart AI chatbot",
    "motivate me": "Keep going. Every bug of your project makes you a best Developer",
    "happy": "Great to hear that",
    "What is function": "A function in Python is a block of reusable code that performs a specific task.",
    "what is python": "Python is a high-level, easy-to-learn programming language.",
    "what is variable": "A variable is used to store data in a program.",
    "what is loop": "A loop is used to repeat a block of code multiple times.",
    "what is list": "A list is a collection of items stored in a single variable.",
    "what is dictionary": "A dictionary stores data in key-value pairs.",
    "what is bug": "A bug is an error in a program.",
    "how to become developer": "Practice daily, build projects, and never give up.",
    "i am sad": "Don't worry, tough times don’t last. You are strong 💪",
    "i feel tired": "Take a break and come back stronger!",
    "i want to quit": "Don't quit. You are closer than you think 🚀",
    "motivate me more": "Success comes from consistency, not motivation.",
    "what is time": "I can't see real-time clock yet, but you can add this feature 😉",
    "what is date": "Try adding datetime module to get current date!",
    "help": "You can ask me about coding, motivation, or general questions.",
}


def getResponseBot(userQuestion):
    userQuestion = userQuestion.lower()
    for eachkey in responses:
        if eachkey in userQuestion:
            return responses[eachkey]
    return "I am Not able to tell that yet. I am still in learning mode"


while True:
    userinput = input("please ask your Questions :")
    reply = getResponseBot(userinput)
    print("Bot Response :", reply)

    if "bye" in userinput.lower():
        break
