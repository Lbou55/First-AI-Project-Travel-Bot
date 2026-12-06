import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
import string
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from textblob import TextBlob


nltk.download('punkt')
nltk.download('stopwords')


training_data = [
    ("Combien coûte une Tesla ?", "ask_price"),
    ("Quel est le prix d'une BMW ?", "ask_price"),
    ("Parle-moi de Mercedes.", "ask_brand"),
    ("Quelle est la meilleure voiture électrique ?", "ask_recommendation"),
    ("Quelle est la voiture la plus rapide ?", "ask_speed"),
    ("Tu me recommandes une voiture ?", "ask_recommendation"),
    ("Puis-je avoir une suggestion de voiture électrique ?", "ask_recommendation"),
    
    ("Qui est le président de la France ?", "out_of_scope"),
    ("Quelle heure est-il ?", "out_of_scope"),
    ("Raconte-moi une blague", "out_of_scope"),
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



def predict_intent(user_input):
    cleaned = clean_text(user_input)
    vector = vectorizer.transform([cleaned])
    return clf.predict(vector)[0]

def respond(user_input):
    intent = predict_intent(user_input)

    if intent == "ask_price":
        return "Les prix varient selon le modèle. Une Tesla commence autour de 40 000 euros."
    elif intent == "ask_brand":
        return "Les marques populaires incluent BMW, Tesla et Mercedes."
    elif intent == "ask_recommendation":
        return "Je recommande la Hyundai Ioniq 6 ou la Tesla Model 3 !"
    elif intent == "ask_speed":
        return "La Bugatti Chiron est l'une des voitures les plus rapides au monde."
    else:
        return "Je parle uniquement de voitures. Pose-moi une question à ce sujet !"


print("Chatbot : Pose-moi des questions sur les voitures ! (Tape 'exit' pour quitter)")

while True:
    user_input = input("Toi : ")
    if user_input.lower() == "exit":
        print("Chatbot : À bientôt !")
        break
    print("Chatbot :", respond(user_input))
