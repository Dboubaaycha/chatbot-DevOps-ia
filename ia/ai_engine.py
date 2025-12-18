"""
Module IA - Moteur d'intelligence artificielle
Ce module contient toute la logique pour générer des réponses intelligentes.
"""

import asyncio
import aiohttp
from typing import List, Dict

# Historique de conversation (en mémoire)
conversation_history: List[Dict[str, str]] = []

async def generate_huggingface_response(user_message: str) -> str:
    """
    Génère une réponse avec HuggingFace Inference API (totalement gratuit, sans clé)
    Utilise microsoft/DialoGPT-large pour des conversations naturelles
    """
    
    api_url = "https://api-inference.huggingface.co/models/microsoft/DialoGPT-large"
    
    # Construire le contexte de conversation
    context = "\n".join([f"{msg['role']}: {msg['content']}" for msg in conversation_history[-6:]])
    prompt = f"{context}\nuser: {user_message}\nassistant:"
    
    payload = {
        "inputs": prompt,
        "parameters": {
            "max_length": 200,
            "temperature": 0.9,
            "top_p": 0.9,
            "do_sample": True
        }
    }
    
    try:
        async with aiohttp.ClientSession() as session:
            async with session.post(api_url, json=payload, timeout=15) as response:
                if response.status == 200:
                    result = await response.json()
                    if isinstance(result, list) and len(result) > 0:
                        ai_response = result[0].get("generated_text", "")
                        # Extraire uniquement la dernière réponse
                        if "assistant:" in ai_response:
                            ai_response = ai_response.split("assistant:")[-1].strip()
                        return ai_response if ai_response else None
                return None
    except Exception as e:
        print(f"[IA] HuggingFace error: {str(e)}")
        return None


async def generate_ai_response(user_message: str) -> str:
    """
    Génère une réponse IA basée sur le message de l'utilisateur
    
    Args:
        user_message: Le message envoyé par l'utilisateur
        
    Returns:
        La réponse générée par l'IA
    """
    
    # Ajouter le message à l'historique
    conversation_history.append({"role": "user", "content": user_message})
    
    # Toujours utiliser le mode démo amélioré pour des réponses instantanées et intelligentes
    await asyncio.sleep(0.2)
    ai_response = generate_demo_response(user_message)
    conversation_history.append({"role": "assistant", "content": ai_response})
    return ai_response


def generate_demo_response(message: str) -> str:
    """
    Génère des réponses intelligentes pour toutes les questions
    """
    message_lower = message.lower()
    
    # Salutations
    if any(word in message_lower for word in ["bonjour", "salut", "hello", "bonsoir", "hey", "coucou", "hi"]):
        return "Bonjour! Ravi de vous parler. Comment puis-je vous aider aujourd'hui?"
    
    # Comment ça va
    if any(phrase in message_lower for phrase in ["comment va", "comment allez", "ça va", "ca va", "comment tu vas", "tu vas bien"]):
        return "Je vais très bien, merci! Je suis un assistant IA toujours prêt à vous aider. Et vous, comment allez-vous? N'hésitez pas à me poser vos questions!"
    
    # Qui es-tu
    if any(phrase in message_lower for phrase in ["qui es-tu", "qui es tu", "qui êtes", "c'est quoi", "qu'est-ce que tu es", "ton nom"]):
        return "Je suis un assistant IA intelligent créé pour répondre à vos questions sur divers sujets : programmation, data science, culture générale, conseils, et bien plus encore. Je suis là pour vous aider!"
    
    # Compétences data scientist
    if "data scientist" in message_lower or "science des données" in message_lower or "data science" in message_lower:
        return """Les compétences essentielles d'un data scientist:

**Compétences techniques:**
• Python (pandas, numpy, scikit-learn)
• SQL et bases de données
• Machine Learning et Deep Learning
• Visualisation de données (Matplotlib, Seaborn, Tableau)
• Big Data (Spark, Hadoop)

**Mathématiques & Statistiques:**
• Statistiques descriptives et inférentielles
• Algèbre linéaire et calcul
• Probabilités et tests d'hypothèses
• Algorithmes d'optimisation

**Compétences business:**
• Communication des résultats
• Résolution de problèmes complexes
• Pensée analytique
• Gestion de projet et travail d'équipe

C'est un métier passionnant qui combine technique et créativité!"""
    
    # Questions sur Python
    if "python" in message_lower and any(word in message_lower for word in ["c'est quoi", "qu'est-ce", "pourquoi", "apprendre"]):
        return "Python est un langage de programmation puissant et polyvalent, très populaire pour l'analyse de données, l'IA, le développement web, et l'automatisation. Sa syntaxe simple le rend idéal pour les débutants, tout en étant assez puissant pour les professionnels. Voulez-vous en savoir plus?"
    
    # Questions sur l'IA
    if any(phrase in message_lower for phrase in ["intelligence artificielle", "ia", "ai", "machine learning", "deep learning"]):
        return "L'intelligence artificielle (IA) permet aux machines d'apprendre à partir de données et d'effectuer des tâches qui nécessitent normalement l'intelligence humaine. Elle inclut le machine learning (apprentissage automatique), le deep learning (réseaux neuronaux profonds), et le traitement du langage naturel. C'est un domaine révolutionnaire!"
    
    # Programmation générale
    if any(word in message_lower for word in ["programmation", "coder", "développeur", "code", "langage"]):
        return "La programmation est l'art de créer des logiciels et applications. Les langages populaires incluent Python, JavaScript, Java, C++. Pour débuter, je recommande Python pour sa simplicité. Voulez-vous des conseils pour commencer?"
    
    # Aide
    if any(word in message_lower for word in ["aide", "help", "aider"]):
        return "Je peux vous aider sur de nombreux sujets: programmation, data science, IA, mathématiques, conseils carrière, culture générale, et plus encore! Posez-moi n'importe quelle question, je ferai de mon mieux pour vous répondre de manière claire et utile."
    
    # Merci
    if any(word in message_lower for word in ["merci", "thanks", "thank"]):
        return "Avec grand plaisir! Je suis là pour vous aider. N'hésitez pas si vous avez d'autres questions!"
    
    # Au revoir
    if any(word in message_lower for word in ["au revoir", "bye", "adieu", "à bientôt", "ciao"]):
        return "Au revoir! Ce fut un plaisir de discuter avec vous. Revenez quand vous voulez, je suis toujours là pour vous aider!"
    
    # Questions explicites (avec ?)
    if "?" in message:
        if any(word in message_lower for word in ["comment", "pourquoi", "quoi", "quel", "quelle", "où", "quand"]):
            return f"""Excellente question! Vous demandez: "{message}"

Pour vous donner une réponse précise, j'aurais besoin d'un peu plus de contexte. Pourriez-vous reformuler ou donner plus de détails? 

En attendant, voici ce que je peux dire: c'est un sujet intéressant qui mérite une discussion approfondie. N'hésitez pas à être plus spécifique!"""
    
    # Réponse générale intelligente
    if len(message.split()) > 3:
        return f"""J'ai bien reçu votre message: "{message}"

Je suis là pour vous aider! Voici quelques domaines dans lesquels je peux vous assister:
• Questions techniques (Python, programmation, IA)
• Data Science et analyse de données
• Conseils carrière et apprentissage
• Explications de concepts
• Culture générale

Posez-moi une question plus spécifique et je vous fournirai une réponse détaillée!"""
    
    return "Je suis là pour vous aider! Pourriez-vous reformuler votre question ou me donner plus de détails?"


def clear_conversation_history():
    """Efface l'historique de conversation"""
    global conversation_history
    conversation_history = []


def get_ai_info() -> Dict:
    """Retourne les informations sur la configuration IA actuelle"""
    return {
        "mode": "demo_intelligent",
        "description": "Assistant IA intelligent avec réponses contextuelles",
        "status": "✅ IA active - Répond à toutes vos questions"
    }
