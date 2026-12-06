from chatterbot import ChatBot
from chatterbot.trainers import ListTrainer 
from textblob import TextBlob 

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

travel_bot = ChatBot(
    'TravelBot',
    logic_adapters=[
        {
            'import_path': 'chatterbot.logic.BestMatch',
            'default_response': 'Je peux uniquement répondre à des questions liées au voyage en avion.',
            'maximum_similarity_threshold': 0.90
        }
    ]
) 

# Entraînement avec des conversations
trainer = ListTrainer(travel_bot)

training_data = [
    # ======================
    # PASSPORT & TRAVEL DOCUMENTS
    # ======================
    "Comment puis-je obtenir un passeport ?|Pour obtenir un passeport ou déclarer une perte, consultez le site de votre gouvernement ou allez à la mairie.",
    "J'ai perdu mon passeport !|Pour obtenir un passeport ou déclarer une perte, consultez le site de votre gouvernement ou allez à la mairie.",
    "Quand mon passeport expire-t-il ?|Pour obtenir un passeport ou déclarer une perte, consultez le site de votre gouvernement ou allez à la mairie.",
    "Où puis-je renouveler mon passeport ?|Vous pouvez renouveler votre passeport en ligne ou à la mairie de votre domicile.",
    "Mon passeport expire dans 3 mois, puis-je voyager ?|Certains pays exigent un passeport valide 6 mois après votre retour. Vérifiez les règles de votre destination.",
    "Combien coûte un passeport ?|Le prix varie selon l'âge et la durée de validité. Comptez environ 50 à 100 euros.",
    "Mon bébé a-t-il besoin d'un passeport ?|Oui, même les nourrissons doivent avoir leur propre passeport pour voyager à l'international.",

    # ======================
    # VISAS & ENTRY REQUIREMENTS
    # ======================
    "Ai-je besoin d'un visa pour le Canada ?|Oui, les citoyens tunisiens ont besoin d'un visa pour se rendre au Canada.",
    "Est-ce que les Tunisiens ont besoin d'un visa pour la France ?|Oui, les citoyens tunisiens ont besoin d'un visa pour se rendre en France.",
    "Faut-il un visa pour aller au Maroc ?|Non, les citoyens tunisiens peuvent voyager au Maroc sans visa pour un court séjour.",
    "Est-ce que je peux aller au Qatar sans visa ?|Non, les citoyens tunisiens peuvent voyager au Qatar sans visa pour un court séjour.",
    "Ai-je besoin d'un visa pour le Japon ?|Oui, les citoyens tunisiens ont besoin d'un visa pour se rendre au Japon.",
    "Comment faire une demande de visa Schengen ?|Rendez-vous sur le site de l'ambassade du pays concerné, remplissez le formulaire et prenez rendez-vous.",
    "Quels documents pour un visa américain ?|Passeport valide, photo, formulaire DS-160, preuves financières, et parfois un entretien à l'ambassade.",
    "Y a-t-il un visa à l'arrivée pour la Thaïlande ?|Oui, les Tunisiens peuvent obtenir un visa à l'arrivée (30 jours) pour le tourisme.",
    "Le visa électronique (e-Visa) est-il valable pour l'Inde ?|Oui, vous pouvez faire une demande en ligne pour un e-Visa indien.",

    # ======================
    # AIRPORT & FLIGHT PROCEDURES
    # ======================
    "À quelle heure dois-je arriver à l'aéroport ?|Il est recommandé d'arriver à l'aéroport au moins 2 heures avant le départ.",
    "Comment fonctionne la sécurité à l'aéroport ?|La sécurité à l'aéroport vérifie vos bagages et votre identité. Préparez vos documents à l'avance.",
    "Quelle est la procédure d'enregistrement ?|L'enregistrement peut se faire en ligne ou à l'aéroport. Vous devrez présenter votre passeport et votre billet.",
    "Quels documents dois-je présenter à l'aéroport ?|Vous aurez besoin de votre passeport, billet d'avion, visa (si nécessaire), et parfois un justificatif d'hébergement.",
    "Puis-je choisir mon siège à l'avance ?|Oui, la plupart des compagnies permettent de sélectionner un siège lors de l'enregistrement en ligne (parfois payant).",
    "Que faire si ma valise est perdue ?|Signalez-le immédiatement au comptoir 'Bagages perdus' de l'aéroport avec votre carte d'embarquement.",
    "Qu'est-ce qu'un vol charter ?|Un vol charter est organisé par un tour opérateur (non régulier), souvent moins cher mais avec moins de flexibilité.",
    "Puis-je voyager avec un animal ?|Oui, mais les règles varient. Contactez la compagnie aérienne pour connaître les conditions (cage, vaccins, etc.).",

    # ======================
    # CABIN LUGGAGE & SECURITY
    # ======================
    "Puis-je emporter un rasoir en cabine ?|Les rasoirs jetables sont généralement autorisés en cabine. Les rasoirs de sûreté sont interdits.",
    "Le dentifrice est-il autorisé en cabine ?|Le dentifrice est autorisé en cabine si sa quantité ne dépasse pas 100 ml et qu'il est placé dans un sac plastique transparent.",
    "Les médicaments sont-ils autorisés dans l'avion ?|Les médicaments sont autorisés à bord, idéalement dans leur emballage d'origine et avec une ordonnance si possible.",
    "Puis-je prendre du shampoing en cabine ?|Le shampoing est autorisé en cabine si sa quantité ne dépasse pas 100 ml et qu'il est placé dans un sac plastique transparent.",

    # ======================
    # TRAVEL TIPS & ADVICE
    # ======================
    "Des conseils pour un premier vol ?|Assurez-vous d'avoir tous vos documents, arrivez tôt à l'aéroport, et portez des vêtements confortables.",
    "Que dois-je emporter pour un long vol ?|Pour un long vol, emportez des vêtements confortables, des écouteurs, une bouteille d'eau vide à remplir après la sécurité, et des snacks.",
    "Comment éviter les vols longs ?|Préférez les vols de nuit, hydratez-vous, et levez-vous pour marcher toutes les 2 heures.",
    "Quelle assurance voyage choisir ?|Optez pour une assurance couvrant annulations, frais médicaux et rapatriement (vérifiez les exclusions).",
    "Comment trouver un hôtel pas cher ?|Utilisez des comparateurs comme Booking.com ou Trivago, et évitez les saisons touristiques.",

    # ======================
    # SPECIAL REQUESTS & NEEDS
    # ======================
    "Comment demander un repas végétarien dans l'avion ?|Vous pouvez le faire lors de la réservation ou en contactant la compagnie 48h avant le vol.",
    "Puis-je voyager enceinte ?|Oui, mais certaines compagnies imposent des restrictions après 7 mois. Un certificat médical peut être requis.",
    "Comment obtenir une assistance pour une personne handicapée ?|Prévenez la compagnie aérienne au moins 48h avant le vol pour organiser l'assistance.",
    "Puis-je prendre un siège bébé dans l'avion ?|Oui, mais il doit être homologué pour les avions. Certaines compagnies le fournissent sur demande.",
    "Y a-t-il des réductions pour les enfants ?|Oui, les enfants de moins de 12 ans ont souvent des tarifs réduits (varie selon la compagnie).",

    # ======================
    # DESTINATION-SPECIFIC
    # ======================
    "Quelle est la meilleure période pour visiter le Japon ?|Le printemps (mars-mai) pour les cerisiers en fleurs, ou l'automne (sept-nov) pour les couleurs.",
    "Faut-il un adaptateur électrique pour le Royaume-Uni ?|Oui, les prises britanniques ont 3 broches rectangulaires (type G). Achetez un adaptateur avant de partir.",
    "Quels sont les risques sanitaires au Brésil ?|Renseignez-vous sur les vaccins (fièvre jaune) et évitez l'eau du robinet dans certaines régions."
]

for pair in training_data:
    trainer.train([pair.split("|")[0], pair.split("|")[1]]) 

def correct_spelling(text):
    return str(TextBlob(text).correct()) 

def extract_country(text):
    text = correct_spelling(text.lower())
    for country in known_countries:
        if country in text:
            return country.capitalize() 
    return None

def detect_objet_cabine(text):
    text = correct_spelling(text.lower())
    objets_autorises = ["médicaments", "rasoir", "parfum", "shampoing", "gel", "dentifrice"]
    for obj in objets_autorises:
        if obj in text:
            return obj
    return None

def detect_vol_type(text):
    text = correct_spelling(text.lower())
    if "international" in text:
        return "international"
    elif "domestique" in text or "national" in text:
        return "domestique"
    return None


def respond(user_input):
    corrected_input = correct_spelling(user_input)
    
    country = extract_country(corrected_input)
    if country:
        key = country.lower()
        if key in visa_tunisia:
            besoin_visa = visa_tunisia[key]
            if besoin_visa:
                return f"Oui, les citoyens tunisiens ont besoin d'un visa pour se rendre en {country}."
            else:
                return f"Non, les citoyens tunisiens peuvent voyager en {country} sans visa pour un court séjour."
    
    objet = detect_objet_cabine(corrected_input)
    if objet:
        if objet == "médicaments":
            return f"Les {objet} sont autorisés à bord, idéalement dans leur emballage d'origine et avec une ordonnance si possible."
        elif objet == "rasoir":
            return "Les rasoirs jetables sont généralement autorisés en cabine. Les rasoirs de sûreté sont interdits."
        else:
            return f"{objet.capitalize()} est autorisé en cabine si sa quantité ne dépasse pas 100 ml et qu'il est placé dans un sac plastique transparent."
    
    vol_type = detect_vol_type(corrected_input)
    if vol_type == "international":
        return "Pour un vol international, il est recommandé d'arriver 2 à 3 heures à l'avance."
    elif vol_type == "domestique":
        return "Pour un vol domestique, arrivez environ 1h30 avant le départ."
    
    response = travel_bot.get_response(corrected_input)
    return str(response)

print("TravelBot ✈️ : Bonjour ! Je suis ton assistant pour les voyages en avion. (Tape 'exit' pour quitter)")

while True:
    user_input = input("Toi : ")
    if user_input.lower() == "exit":
        print("TravelBot : Bon voyage ! 🌍")
        break
    print("TravelBot :", respond(user_input))
