from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import get_settings
from app.presentation.api.exception_handlers import registrar_handlers
from app.presentation.api.routes import api_router


def create_app() -> FastAPI:
    settings = get_settings()
    app = FastAPI(
        title="FiadoFácil API",
        description="API para gerenciamento de vendas fiadas em pequenos comércios.",
        version="1.0.0",
        debug=settings.debug,
    )
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins_list,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    registrar_handlers(app)
    app.include_router(api_router)

    @app.get("/health", tags=["Sistema"])
    def health():
        return {"status": "ok"}

    return app


app = create_app()
