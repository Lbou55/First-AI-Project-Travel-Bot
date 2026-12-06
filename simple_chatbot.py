import nltk
import random
from nltk.chat.util import Chat, reflections

paires = [
    [r"bonjour|salut|coucou", ["Bonjour !", "Salut ! Es-tu prêt à voyager ?"]],
    
    [r"comment ça va\??", ["Je vais bien, merci ! Prêt à planifier un vol ?"]],
    
    [r"ton nom\??", ["Je suis TravelBot, ton assistant voyage spécialisé pour les vols et les visas."]],
    
    [r"au revoir|bye", ["Au revoir ! Bon voyage !"]],
    
    [r"ai-je besoin d’un visa pour la (.*)\??", 
     ["Voyons voir… Oui, les Tunisiens ont besoin d’un visa pour la %1." if "%1" in ["france", "canada", "allemagne", "espagne", "italie"] 
      else "Non, les Tunisiens peuvent entrer en %1 sans visa pour un court séjour."]],
    
    [r"ai-je besoin d’un visa pour le (.*)\??", 
     ["Oui, les Tunisiens ont besoin d’un visa pour le %1." if "%1" in ["canada", "qatar", "japon"] 
      else "Non, les Tunisiens peuvent visiter le %1 sans visa."]],
    
    [r"(puis-je|est-ce que je peux) prendre (.*) en cabine\??", 
     ["Les liquides comme %2 sont autorisés en cabine s’ils font moins de 100 ml."]],
    
    [r"(à quelle heure|quand) dois-je arriver à l’aéroport\??", 
     ["Il est conseillé d’arriver 2 à 3 heures avant un vol international."]],
    
    [r"que dois-je emporter pour un vol\??", 
     ["Ton passeport, billet d’avion, une copie de ton visa (si nécessaire), et des vêtements confortables."]],
    
    [r"(.*)", ["Désolé, je ne comprends pas. Pose-moi une question sur le voyage ou les visas."]]
]

chatbot = Chat(paires, reflections)

def lancer_chat():
    print("✈️ TravelBot : Bonjour ! Je suis ton assistant pour les voyages en avion. Tape 'bye' pour quitter.")
    while True:
        user_input = input("👤 Toi : ")
        if user_input.lower() in ["bye", "au revoir"]:
            print("✈️ TravelBot : À bientôt et bon voyage !")
            break
        response = chatbot.respond(user_input)
        print(f"🤖 TravelBot : {response}")

lancer_chat()
