from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from starlette.middleware.sessions import SessionMiddleware
import logging
from pathlib import Path

from app.settings import settings
from app.db.session import engine
from app.models.base import Base
from app.api.v1.api import api_router

# ============ CONFIGURAR LOGGING ============

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# ============ CREAR TABLAS ============

Base.metadata.create_all(bind=engine)

# ============ CREAR APLICACIÓN ============

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    debug=settings.DEBUG,
    docs_url="/docs",
    redoc_url="/redoc"
)

# ============ MIDDLEWARE: SESSION ============

app.add_middleware(
    SessionMiddleware,
    secret_key=settings.SECRET_KEY,
    session_cookie="taxiflow_session"
)

# ============ MIDDLEWARE: CORS ============

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ============ MONTAR ARCHIVOS ESTÁTICOS ============

static_dir = Path(__file__).parent.parent / "static"
if static_dir.exists():
    app.mount("/static", StaticFiles(directory=str(static_dir)), name="static")
    logger.info(f"Static files mounted at: {static_dir}")

# ============ INCLUIR ROUTERS DE API ============

app.include_router(api_router)

# ============ RUTAS RAÍZ ============

@app.get("/")
async def root():
    """Ruta raíz"""
    return {
        "message": "TaxiFlow API",
        "version": settings.APP_VERSION,
        "status": "running"
    }

@app.get("/health")
async def health_check():
    """Health check para Docker/Kubernetes"""
    return {
        "status": "ok",
        "app": settings.APP_NAME
    }

# ============ EVENTOS DE CICLO DE VIDA ============

@app.on_event("startup")
async def startup_event():
    """Evento al iniciar la aplicación"""
    logger.info(f"TaxiFlow {settings.APP_VERSION} starting up...")
    logger.info(f"Database: {settings.DATABASE_URL}")
    logger.info(f"Debug mode: {settings.DEBUG}")

@app.on_event("shutdown")
async def shutdown_event():
    """Evento al apagar la aplicación"""
    logger.info("TaxiFlow shutting down...")

# ============ MANEJADOR DE ERRORES GLOBAL ============

@app.exception_handler(Exception)
async def general_exception_handler(request: Request, exc: Exception):
    """Manejador global de excepciones"""
    logger.error(f"Unhandled exception: {str(exc)}", exc_info=True)
    return {
        "success": False,
        "error": "Error interno del servidor"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.DEBUG
    )

