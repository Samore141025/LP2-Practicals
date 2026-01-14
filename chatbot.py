def chatbot():
    print("˘⬛*_' Welcome to Customer Support Chatbot")
    print("Type 'exit' to end the chat.\n")

    while True:
        user = input("You: ").lower()

        # Exit condition
        if user == "exit" or user == "bye":
            print("Bot: Goodbye! Have a great day 😊")
            break

        # Greetings
        elif "hi" in user or "hello" in user:
            print("Bot: Hey! How can I help you?")

        # How are you
        elif "how are you" in user:
            print("Bot: I'm fine, thank you! How about you?")

        # Not feeling good
        elif "not good" in user or "sad" in user or "bad" in user:
            print("Bot: Sorry to hear that. I hope things get better soon.")

        # Working hours
        elif "hours" in user or "time" in user:
            print("Bot: We are open from 9 AM to 9 PM, Monday to Saturday.")

        # Order enquiry
        elif "order" in user:
            print("Bot: Please provide your order ID to check the status.")

        # Return policy
        elif "return" in user:
            print("Bot: You can return products within 7 days of delivery.")

        # Contact
        elif "contact" in user or "support" in user:
            print("Bot: You can contact us at support@company.com")

        # Thanks
        elif "thank" in user:
            print("Bot: You're welcome! Happy to help 😊")

        # Default response
        else:
            print("Bot: Sorry, I didn't understand that. Please try again.")


chatbot()
