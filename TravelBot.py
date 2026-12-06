import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
import string
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from textblob import TextBlob

nltk.download('punkt')
nltk.download('stopwords')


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

training_data = [
    ("Comment puis-je obtenir un passeport ?", "passport_info"),
    ("J'ai perdu mon passeport !", "passport_info"),
    ("Quand mon passeport expire-t-il ?", "passport_info"),

    ("Ai-je besoin d’un visa pour le Canada ?", "visa_info"),
    ("Est-ce que les Tunisiens ont besoin d’un visa pour la France ?", "visa_info"),
    ("Faut-il un visa pour aller au Maroc ?", "visa_info"),
    ("Est-ce que je peux aller au Qatar sans visa ?", "visa_info"),
    ("Ai-je besoin d’un visa pour le Japon ?", "visa_info"),

    ("À quelle heure dois-je arriver à l’aéroport ?", "airport_info"),
    ("Comment fonctionne la sécurité à l’aéroport ?", "airport_info"),
    ("Quelle est la procédure d’enregistrement ?", "airport_info"),
    ("Quels documents dois-je présenter à l’aéroport ?", "airport_info"),

    ("Puis-je emporter un rasoir en cabine ?", "luggage_info"),
    ("Le dentifrice est-il autorisé en cabine ?", "luggage_info"),
    ("Les médicaments sont-ils autorisés dans l’avion ?", "luggage_info"),
    ("Puis-je prendre du shampoing en cabine ?", "luggage_info"),

    ("Des conseils pour un premier vol ?", "travel_tips"),
    ("Que dois-je emporter pour un long vol ?", "travel_tips"),

    ("Quel est le président de la France ?", "out_of_scope"),
    ("Peux-tu m'aider pour mes devoirs ?", "out_of_scope"),
]

stop_words = set(stopwords.words('french'))

def correct_spelling(text):
    return str(TextBlob(text).correct())

def clean_text(text):
    text = correct_spelling(text)
    tokens = word_tokenize(text.lower())
    tokens = [word for word in tokens if word not in stop_words and word not in string.punctuation]
    return " ".join(tokens)

texts, labels = zip(*training_data)
cleaned_texts = [clean_text(t) for t in texts]

vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(cleaned_texts)

clf = LogisticRegression()
clf.fit(X, labels)

def extract_country(text):
    for country in known_countries:
        if country in text.lower():
            return country.capitalize()
    return None

def detect_objet_cabine(text):
    objets_autorises = ["médicaments", "rasoir", "parfum", "shampoing", "gel", "dentifrice"]
    for obj in objets_autorises:
        if obj in text.lower():
            return obj
    return None

def detect_vol_type(text):
    if "international" in text.lower():
        return "international"
    elif "domestique" in text.lower() or "national" in text.lower():
        return "domestique"
    return None

def predict_intent(user_input):
    cleaned = clean_text(user_input)
    vector = vectorizer.transform([cleaned])
    return clf.predict(vector)[0]

def respond(user_input):
    intent = predict_intent(user_input)

    if intent == "passport_info":
        return "Pour obtenir un passeport ou déclarer une perte, consultez le site de votre gouvernement ou allez à la mairie."

    elif intent == "visa_info":
        country = extract_country(user_input)
        if country:
            key = country.lower()
            if key in visa_tunisia:
                besoin_visa = visa_tunisia[key]
                if besoin_visa:
                    return f"Oui, les citoyens tunisiens ont besoin d’un visa pour se rendre en {country}."
                else:
                    return f"Non, les citoyens tunisiens peuvent voyager en {country} sans visa pour un court séjour."
            else:
                return f"Je ne suis pas sûr des exigences pour {country}. Vérifie sur le site officiel du consulat."
        else:
            return "Pour répondre correctement, peux-tu préciser le pays de destination ?"

    elif intent == "airport_info":
        if "enregistrement" in user_input.lower():
            return "L’enregistrement peut se faire en ligne ou à l’aéroport. Tu devras présenter ton passeport et ton billet."
        if "document" in user_input.lower():
            return "Tu auras besoin de ton passeport, billet d’avion, visa (si nécessaire), et parfois un justificatif d’hébergement."
        if "tunisie" in user_input.lower():
            return "Pour un vol vers la Tunisie, il est conseillé d’arriver à l’aéroport environ 2 heures avant le départ."
        vol_type = detect_vol_type(user_input)
        if vol_type == "international":
            return "Pour un vol international, il est recommandé d’arriver 2 à 3 heures à l’avance."
        elif vol_type == "domestique":
            return "Pour un vol domestique, arrive environ 1h30 avant le départ."
        else:
            return "Il est recommandé d’arriver à l’aéroport au moins 2 heures avant le départ."

    elif intent == "luggage_info":
        objet = detect_objet_cabine(user_input)
        if objet:
            if objet == "médicaments":
                return f"Les {objet} sont autorisés à bord, idéalement dans leur emballage d’origine et avec une ordonnance si possible."
            elif objet == "rasoir":
                return "Les rasoirs jetables sont généralement autorisés en cabine. Les rasoirs de sûreté sont interdits."
            else:
                return f"{objet.capitalize()} est autorisé en cabine si sa quantité ne dépasse pas 100 ml et qu’il est placé dans un sac plastique transparent."
        else:
            return "Les liquides en cabine doivent être limités à 100 ml par contenant, placés dans un sac plastique transparent."

    elif intent == "travel_tips":
        return "Assure-toi d’avoir tous tes documents, arrive tôt à l’aéroport, et porte des vêtements confortables."

    else:
        return "Je peux uniquement répondre à des questions liées au voyage en avion."

print("TravelBot ✈️ : Bonjour ! Je suis ton assistant pour les voyages en avion. (Tape 'exit' pour quitter)")

while True:
    user_input = input("Toi : ")
    if user_input.lower() == "exit":
        print("TravelBot : Bon voyage ! 🌍")
        break
    print("TravelBot :", respond(user_input))

#exemple a tester:
#Est-ce que j’ai besoin d’un visa pour la Grèce ?
#Faut-il un visa pour les Tunisiens qui vont en Arabie Saoudite ?
#Les médicaments sont-ils autorisés dans mon sac ?
#Je fais un vol domestique, quand dois-je arriver ?
#je fais un vol internationnal
#As-tu des conseils pour mon premier vol ?
#Que dois-je mettre dans mon sac cabine ?