from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from prisma import Prisma
from dotenv import load_dotenv
from pathlib import Path
import logging
import os

# Import des routes
from routes import destination_routes, flight_routes, cost_routes

# Configuration du logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Chargement des variables d'environnement
ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# Instance Prisma globale
db = Prisma()

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Gestion du cycle de vie de l'application"""
    # Démarrage
    logger.info("🚀 Démarrage de l'application...")
    try:
        await db.connect()
        logger.info("✅ Connexion à la base de données établie")
    except Exception as e:
        logger.error(f"❌ Erreur de connexion à la base de données: {e}")
    
    yield
    
    # Arrêt
    logger.info("🛑 Arrêt de l'application...")
    await db.disconnect()
    logger.info("✅ Déconnexion de la base de données")

# Création de l'application FastAPI
app = FastAPI(
    title="Travel Analytics API",
    description="API pour le dashboard d'analyse de voyages",
    version="1.0.0",
    lifespan=lifespan
)

# Configuration CORS
origins = os.getenv("CORS_ORIGINS", "http://localhost:3000").split(",")
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Middleware pour injecter la connexion Prisma dans les requêtes
@app.middleware("http")
async def add_prisma_to_request(request: Request, call_next):
    request.state.db = db
    response = await call_next(request)
    return response

# Fonction de dépendance pour récupérer la connexion DB
async def get_db(request: Request):
    return request.state.db

# Routes principales
@app.get("/")
async def root():
    return {
        "message": "Travel Analytics API",
        "version": "1.0.0",
        "status": "running"
    }

@app.get("/api/health")
async def health_check():
    """Vérification de l'état de santé de l'API"""
    try:
        # Test de connexion à la DB
        await db.raw("SELECT 1")
        db_status = "connected"
    except Exception as e:
        logger.error(f"Database health check failed: {e}")
        db_status = "disconnected"
    
    return {
        "status": "healthy",
        "database": db_status,
        "api_version": "1.0.0"
    }

# Enregistrement des routes avec le prefix /api
app.include_router(destination_routes.router, prefix="/api")
app.include_router(flight_routes.router, prefix="/api")
app.include_router(cost_routes.router, prefix="/api")

if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 8001))
    host = os.getenv("HOST", "0.0.0.0")
    uvicorn.run(app, host=host, port=port)
