from chatterbot import ChatBot
from chatterbot.trainers import ListTrainer

# Create chatbot
chatbot = ChatBot('MovieGuesser')

# Training data
training_data = [
    "This movie is about a boy who discovers he is a wizard",
    "Harry Potter",
    "It takes place on a sinking ship",
    "Titanic",
    "A superhero who swings between buildings",
    "Spider-Man",
    "A group of hobbits and a ring",
    "The Lord of the Rings",
    "In space with lightsabers and jedis",
    "Star Wars",
]

# Train the bot
trainer = ListTrainer(chatbot)
trainer.train(training_data)

# Chat loop
while True:
    query = input("You: ")
    if query.lower() == "quit":
        print("Bot: Goodbye!")
        break
    response = chatbot.get_response(query)
    print("Bot:", response)

