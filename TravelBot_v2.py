from chatterbot import ChatBot
from chatterbot.trainers import ListTrainer

visa_tunisia = {
    "france": True,
    "canada": True,
    "maroc": False,
    "turquie": False,
    "algérie": False,
    "espagne": True,
    "italie": True,
    "allemagne": True,
    "égypte": False,
    "qatar": False,
    "japon": True,
    "grèce": True,
    "arabie saoudite": True,
    "libye": False,
    "liban": False,
    "sénégal": False
}

known_countries = list(visa_tunisia.keys())

# Create the chatbot WITHOUT spaCy dependencies
travel_bot = ChatBot(
    'TravelBot',
    logic_adapters=[
        {
            'import_path': 'chatterbot.logic.BestMatch',
            'default_response': 'Je peux uniquement répondre à des questions liées au voyage en avion.',
            'maximum_similarity_threshold': 0.90
        }
    ],
    preprocessors=[],  # Disable spaCy preprocessing
    storage_adapter='chatterbot.storage.SQLStorageAdapter'  # Use simple SQLite storage
)

# Train with conversations
trainer = ListTrainer(travel_bot)
training_data = [
    "Comment puis-je obtenir un passeport ?|Pour obtenir un passeport ou déclarer une perte, consultez le site de votre gouvernement ou allez à la mairie.",
    "J'ai perdu mon passeport !|Pour obtenir un passeport ou déclarer une perte, consultez le site de votre gouvernement ou allez à la mairie.",
    "Quand mon passeport expire-t-il ?|Pour obtenir un passeport ou déclarer une perte, consultez le site de votre gouvernement ou allez à la mairie.",
    "Ai-je besoin d'un visa pour le Canada ?|Oui, les citoyens tunisiens ont besoin d'un visa pour se rendre au Canada.",
    "Est-ce que les Tunisiens ont besoin d'un visa pour la France ?|Oui, les citoyens tunisiens ont besoin d'un visa pour se rendre en France.",
    "Faut-il un visa pour aller au Maroc ?|Non, les citoyens tunisiens peuvent voyager au Maroc sans visa pour un court séjour.",
    "Est-ce que je peux aller au Qatar sans visa ?|Non, les citoyens tunisiens peuvent voyager au Qatar sans visa pour un court séjour.",
    "Ai-je besoin d'un visa pour le Japon ?|Oui, les citoyens tunisiens ont besoin d'un visa pour se rendre au Japon.",
    "À quelle heure dois-je arriver à l'aéroport ?|Il est recommandé d'arriver à l'aéroport au moins 2 heures avant le départ.",
    "Comment fonctionne la sécurité à l'aéroport ?|La sécurité à l'aéroport vérifie vos bagages et votre identité. Préparez vos documents à l'avance.",
    "Quelle est la procédure d'enregistrement ?|L'enregistrement peut se faire en ligne ou à l'aéroport. Vous devrez présenter votre passeport et votre billet.",
    "Quels documents dois-je présenter à l'aéroport ?|Vous aurez besoin de votre passeport, billet d'avion, visa (si nécessaire), et parfois un justificatif d'hébergement.",
    "Puis-je emporter un rasoir en cabine ?|Les rasoirs jetables sont généralement autorisés en cabine. Les rasoirs de sûreté sont interdits.",
    "Le dentifrice est-il autorisé en cabine ?|Le dentifrice est autorisé en cabine si sa quantité ne dépasse pas 100 ml et qu'il est placé dans un sac plastique transparent.",
    "Les médicaments sont-ils autorisés dans l'avion ?|Les médicaments sont autorisés à bord, idéalement dans leur emballage d'origine et avec une ordonnance si possible.",
    "Puis-je prendre du shampoing en cabine ?|Le shampoing est autorisé en cabine si sa quantité ne dépasse pas 100 ml et qu'il est placé dans un sac plastique transparent.",
    "Des conseils pour un premier vol ?|Assurez-vous d'avoir tous vos documents, arrivez tôt à l'aéroport, et portez des vêtements confortables.",
    "Que dois-je emporter pour un long vol ?|Pour un long vol, emportez des vêtements confortables, des écouteurs, une bouteille d'eau vide à remplir après la sécurité, et des snacks."
]

for pair in training_data:
    trainer.train([pair.split("|")[0], pair.split("|")[1]])

# Simplified response function (no spaCy text processing)
def respond(user_input):
    # Check for country questions
    user_input_lower = user_input.lower()
    for country in known_countries:
        if country in user_input_lower:
            if visa_tunisia[country]:
                return f"Oui, les citoyens tunisiens ont besoin d'un visa pour se rendre en {country.capitalize()}."
            else:
                return f"Non, les citoyens tunisiens peuvent voyager en {country.capitalize()} sans visa pour un court séjour."
    
    # Default ChatterBot response
    response = travel_bot.get_response(user_input)
    return str(response)

# Start the chatbot
print("TravelBot : Bonjour ! Je suis ton assistant pour les voyages en avion. (Tape 'exit' pour quitter)")
while True:
    user_input = input("Toi : ")
    if user_input.lower() == "exit":
        print("TravelBot : Bon voyage ! 😊")
        break
    print("TravelBot :", respond(user_input))