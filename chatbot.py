# PROJECT 1: Rule-Based AI Chatbot
# DecodeLabs - AI Engineering Internship

# Knowledge Base - The chatbot's brain!
responses = {
    'hello': 'Hi there! How can I help you today?',
    'hi': 'Hello! Welcome to DecodeLabs.',
    'how are you': "I'm just a bot, but I'm functioning perfectly!",
    'what is your name': "I'm DecodeBot, your AI assistant.",
    'help': 'You can say: hello, hi, how are you, what is your name, or bye',
    'bye': 'Goodbye! Thanks for chatting.',
    
    # NEW RESPONSES - Add these!
    'good morning': 'Good morning! Hope you have a great day!',
    'good night': 'Good night! Sleep well!',
    'thank you': "You're welcome! Happy to help!",
    'who created you': 'I was created by DecodeLabs AI team!',
    'what can you do': 'I can chat with you, answer questions, and learn new things!'
}

print("🤖 DecodeBot: Hello! Type 'help' for commands or 'bye' to exit.\n")

# INFINITE LOOP - keeps the bot alive!
while True:
    # Get user input
    user_input = input("You: ")
    
    # Clean the input (remove extra spaces, make lowercase)
    clean_input = user_input.lower().strip()
    
    # Check if user wants to exit
    if clean_input == 'bye':
        print("🤖 DecodeBot: Goodbye! Thanks for chatting.")
        break  # Exit the loop
    
    # Get bot response using .get() method
    reply = responses.get(clean_input, "🤖 DecodeBot: I don't understand that. Try 'hello' or 'help'.")
    
    # Print the bot's reply
    print(reply)
    print()  # Empty line for readability