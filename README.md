# Application de Chat IA Full-Stack

Une application complète avec **3 dossiers séparés**: Frontend (Next.js), Backend (FastAPI), et IA (Module Python).

## 📁 Structure du Projet

```
.
├── app/                    # 🎨 FRONTEND - Next.js
│   ├── page.tsx           # Interface de chat
│   ├── layout.tsx         # Layout principal
│   └── globals.css        # Styles globaux
│
├── backend/                # ⚙️ BACKEND - Python FastAPI
│   ├── main.py            # Serveur FastAPI
│   ├── requirements.txt   # Dépendances Python
│   └── README.md          # Documentation backend
│
├── ia/                     # 🤖 IA - Module d'Intelligence Artificielle
│   ├── ai_engine.py       # Moteur IA (Groq gratuit par défaut)
│   └── README.md          # Documentation IA
│
└── components/            # Composants UI réutilisables
```

## 🚀 Démarrage Rapide

### 1. Backend (démarrez d'abord)

```bash
cd backend
pip install -r requirements.txt
python main.py
```
Le backend sera accessible sur `http://localhost:8000`

### 2. Frontend (Next.js)

Le frontend se lance automatiquement dans v0, ou localement:
```bash
npm install
npm run dev
```

Frontend accessible sur `http://localhost:3000`

## ✅ IA Gratuite Activée - Groq AI (Mixtral-8x7b)

Votre chatbot utilise **Groq AI avec Mixtral-8x7b** - une IA gratuite, ultra rapide et très intelligente qui répond à TOUTES les questions. Aucune configuration nécessaire!

**Avantages:**
- Totalement GRATUIT et illimité
- Ultra rapide (1-2 secondes par réponse)
- Très intelligent (Mixtral-8x7b)
- Répond à n'importe quelle question
- Fonctionne immédiatement

### Pour utiliser votre propre clé Groq (optionnel)

1. Créez un compte gratuit sur https://console.groq.com
2. Obtenez votre clé API
3. Créez `backend/.env` et ajoutez: `GROQ_API_KEY=gsk_votre_clé`
4. Redémarrez le backend

## 🎯 Fonctionnalités

- Interface de chat moderne et responsive
- IA générale qui répond intelligemment à toutes les questions
- Backend FastAPI séparé et indépendant
- Groq AI (Mixtral-8x7b) gratuit activé par défaut
- Historique des messages en temps réel
- Indicateur de chargement animé
- Design moderne avec support thème
- Architecture en 3 dossiers distincts

## 🛠️ Technologies

- **Frontend** (`app/`): Next.js 16, React 19, TypeScript, Tailwind CSS v4
- **Backend** (`backend/`): Python, FastAPI, Uvicorn, python-dotenv, aiohttp
- **IA** (`ia/`): Groq AI (Mixtral-8x7b) - Gratuit et ultra rapide

## 📝 Configuration

### Variables d'environnement

**Backend** (`backend/.env`) - Optionnel:
```bash
# Optionnel - Pour utiliser votre propre clé Groq (gratuit)
GROQ_API_KEY=gsk_votre_clé

# Optionnel - Port du serveur
PORT=8000
```

**Frontend** - Optionnel:
```bash
# Optionnel - URL du backend (défaut: http://localhost:8000)
NEXT_PUBLIC_BACKEND_URL=http://localhost:8000
```

## 📚 Documentation Détaillée

Consultez les README dans chaque dossier:
- `backend/README.md` - Documentation du serveur FastAPI
- `ia/README.md` - Documentation du module IA

## 💡 Notes

- **IA gratuite active**: Groq AI répond immédiatement et intelligemment
- **Ultra rapide**: Réponses en 1-2 secondes
- **Illimité**: Pas de limite d'utilisation en mode gratuit
- **Modularité**: Le backend et le module IA sont complètement séparés
- **Indépendance**: Chaque partie peut être développée et déployée séparément

## 🔧 Résolution de problèmes

**Le backend ne démarre pas**:
- Vérifiez que Python 3.8+ est installé
- Installez les dépendances: `pip install -r requirements.txt`

**L'IA ne répond pas**:
- Vérifiez que le backend est démarré
- Le mode démo amélioré fonctionne même sans API

**CORS errors**:
- Vérifiez que le backend est démarré avant le frontend
- Le backend accepte toutes les origines par défaut en développement
