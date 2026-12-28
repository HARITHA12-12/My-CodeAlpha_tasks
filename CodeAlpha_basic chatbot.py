# basic_chatbot.py

def chatbot():
    print("Welcome to the Basic Chatbot! Type 'bye' to exit.")
    
    while True:
        a= input("You: ").strip().lower() 

        """a=user_input
          strip()funtion removes leading and trailing whitespace from a given input by the user
          lower()function converts the given string input to lowercase"""

        if a== "bye":
            print("Bot: Goodbye! Have a great day.")
            break
        elif a == "hello":
            print("Bot: Hi! How can I help you today?")
        elif a == "how are you":
            print("Bot: I'm fine, thanks! How about you?")
        elif a =="hi":
            print("Bot:hello! how can i help you today?")
        elif a =="tell me a joke":
            print("Why do programmers confuse Halloween with Christmas?Because 25 Dec == 31 Oct")
        elif a=="tell me a fact":
            print("The first computer programmer was Ada Lovelace, who in 1843 wrote the first algorithm intended for a machine, working on Charles Babbage’s Analytical Engine ")
        else:
            print("Bot: I'm sorry, I don't understand that.")

if __name__ == "__main__":
    chatbot()
