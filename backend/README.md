# Backend - Serveur FastAPI

Backend Python qui gère les requêtes HTTP et communique avec le module IA (Groq AI gratuit).

## Installation

```bash
pip install -r requirements.txt
```

## Démarrage

```bash
python main.py
```

Ou avec uvicorn directement:

```bash
uvicorn main:app --reload --port 8000
```

Le serveur sera accessible sur http://localhost:8000

## 🤖 Configuration IA (Optionnel)

L'application utilise **Groq AI (Mixtral-8x7b)** par défaut - gratuit et ultra rapide!

Une clé API partagée est incluse dans le code pour que ça fonctionne immédiatement.

### Pour utiliser votre propre clé Groq (gratuit)

1. Créez un compte sur https://console.groq.com
2. Obtenez votre clé API gratuitement
3. Créez le fichier `.env` dans `backend/`:
```
GROQ_API_KEY=gsk_votre_clé_ici
```
4. Redémarrez le backend

### Variables d'environnement

- `GROQ_API_KEY` - Clé API Groq (optionnel, une clé partagée est incluse)
- `PORT` - Port du serveur (défaut: 8000)

## Endpoints

- `GET /` - Informations sur l'API et statut de l'IA
- `POST /chat` - Envoyer un message et recevoir une réponse IA
- `GET /health` - Vérifier l'état du serveur

## Documentation API

La documentation Swagger est disponible sur http://localhost:8000/docs

## Mode Démonstration

Si l'API Groq ne répond pas, l'application bascule automatiquement sur un mode démo amélioré avec des réponses intelligentes pour les questions courantes.
