# Clean & Professional Rule-Based Chatbot 

from datetime import datetime # imported necessary ,libraries 

def chatbot(): # chatbot function 
    print("🤖 Bot: Hello! I’m your friendly chatbot. How can I assist you today?")

    while True:  # loop
        user_input = input("👩 You: ").lower()  

        if any(exit_word in user_input for exit_word in ["bye", "exit", "quit", "see you"]):
            print("🤖 Bot: Goodbye! Have a productive day 😊")
            break

        elif any(greet in user_input for greet in ["hi", "hello", "hey", "good morning", "good evening"]):
            print("🤖 Bot: Hello! What would you like to talk about?")

        elif "your name" in user_input:
            print("🤖 Bot: I’m a simple Python chatbot designed to answer basic questions.")

        elif "your age" in user_input or "how old" in user_input:
            print("🤖 Bot: I'm brand new! But I don’t really age like humans do.")

        elif "time" in user_input:
            now = datetime.now().strftime("%H:%M:%S")
            print(f"🕒 Bot: The current time is {now}")

        elif "weather" in user_input:
            print("☁️ Bot: I can't fetch live weather, but I hope it's nice out!")

        elif "creator" in user_input or "who made you" in user_input:
            print("🤖 Bot: I was created by a student — possibly someone smart like you 😉")

        elif "hobby" in user_input or "do you like" in user_input:
            print("🎮 Bot: My main hobby is responding to your queries efficiently.")

        elif "what can you do" in user_input or "help" in user_input:
            print("🤖 Bot: I can tell you the time, answer basic questions, and chat with you.")

        else:
            print("🤔 Bot: I didn’t understand that. You can type 'help' to know what I can do.")

# Start the chatbot
chatbot()    #initiate the chatbot 
