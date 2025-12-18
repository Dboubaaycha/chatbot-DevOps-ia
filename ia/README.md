# IA - Module d'Intelligence Artificielle

Module Python contenant toute la logique d'intelligence artificielle pour générer des réponses à n'importe quelle question.

## Fonctionnalités

- Répond intelligemment à TOUTES les questions
- HuggingFace Mistral-7B gratuit activé par défaut
- Support pour OpenAI GPT en option
- Gestion de l'historique de conversation
- Fallback automatique entre les différentes IA

## Configuration IA

### Option 1: HuggingFace (GRATUIT - Activé par défaut)

**Avantages**: 
- Totalement gratuit
- Répond à toutes les questions
- Aucune configuration nécessaire

**Inconvénient**: 
- Peut être lent la première fois (20-30 secondes pour charger le modèle)

**Pour améliorer les performances** (optionnel mais recommandé):

1. Créez un compte gratuit sur https://huggingface.co
2. Obtenez votre clé API: https://huggingface.co/settings/tokens
3. Dans `backend/.env`, ajoutez:
```
HUGGINGFACE_API_KEY=your_api_key_here
```
4. Redémarrez le backend

### Option 2: OpenAI GPT (Payant mais plus puissant)

**Avantages**: 
- Réponses plus intelligentes et rapides
- Meilleure compréhension du contexte

**Inconvénient**: 
- Payant (environ $0.0001 par message avec gpt-4o-mini)

**Configuration**:

1. Créez un compte sur https://platform.openai.com
2. Obtenez votre clé API: https://platform.openai.com/api-keys
3. Dans `backend/.env`, ajoutez:
```
OPENAI_API_KEY=sk-votre-clé-ici
```
4. Redémarrez le backend

## Priorité des IA

Le système utilise automatiquement la meilleure IA disponible:
1. OpenAI GPT (si clé configurée)
2. HuggingFace Mistral-7B (gratuit, par défaut)
3. Mode démonstration (si tout échoue)

## Structure

- `ai_engine.py` - Moteur principal de l'IA
  - `generate_ai_response()` - Génère une réponse IA (choisit automatiquement la meilleure)
  - `generate_huggingface_response()` - Utilise HuggingFace (gratuit)
  - `generate_demo_response()` - Mode démonstration basique
  - `clear_conversation_history()` - Efface l'historique
  - `get_ai_info()` - Informations sur la config IA active

## Modèles disponibles

**HuggingFace** (gratuit):
- `mistralai/Mistral-7B-Instruct-v0.2` - Modèle par défaut, performant et gratuit

**OpenAI** (payant):
- `gpt-4o-mini` - Rapide et économique (par défaut si configuré)
- `gpt-4o` - Plus puissant
- `gpt-3.5-turbo` - Le plus économique

Pour changer le modèle, éditez `ia/ai_engine.py` ligne 33 (OpenAI) ou ligne 25 (HuggingFace).

## Notes importantes

- **Première requête HuggingFace**: Peut prendre 20-30 secondes (le modèle se charge)
- **Requêtes suivantes**: Beaucoup plus rapides
- **Heures de pointe**: HuggingFace gratuit peut être plus lent
- **Clé HuggingFace**: Gratuite mais améliore grandement les performances
