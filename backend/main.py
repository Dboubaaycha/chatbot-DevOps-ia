"""
Backend FastAPI pour l'application de chat IA
Ce serveur gère les requêtes de chat et communique avec le module IA.
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os
import sys
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

# Ajouter le dossier parent au path pour importer le module IA
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ia.ai_engine import generate_ai_response, get_ai_info

app = FastAPI(title="AI Chat Backend", version="1.0.0")

# Configuration CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # En production, spécifiez les origines
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatMessage(BaseModel):
    message: str

class ChatResponse(BaseModel):
    response: str
    timestamp: str

@app.get("/")
async def root():
    """Endpoint racine pour vérifier que l'API fonctionne"""
    ai_info = get_ai_info()
    
    return {
        "status": "online",
        "service": "AI Chat Backend",
        "version": "1.0.0",
        "ai_status": ai_info,
        "endpoints": ["/chat", "/health"]
    }

@app.post("/chat", response_model=ChatResponse)
async def chat(message: ChatMessage):
    """
    Endpoint principal pour le chat
    Reçoit un message et retourne une réponse générée par l'IA
    """
    try:
        if not message.message or message.message.strip() == "":
            raise HTTPException(status_code=400, detail="Message cannot be empty")
        
        # Génération de la réponse via le module IA
        ai_response = await generate_ai_response(message.message)
        
        return ChatResponse(
            response=ai_response,
            timestamp=datetime.now().isoformat()
        )
    except Exception as e:
        print(f"[Backend] Error processing message: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to generate response")

@app.get("/health")
async def health_check():
    """Endpoint de santé pour vérifier l'état du backend"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat()
    }

if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 8000))
    print(f"🚀 Backend démarré sur http://localhost:{port}")
    uvicorn.run(app, host="0.0.0.0", port=port)
