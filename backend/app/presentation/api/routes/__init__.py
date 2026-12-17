from fastapi import APIRouter

from app.presentation.api.routes import auth, clientes, compras, dashboard, pagamentos

api_router = APIRouter()
for modulo in (auth, clientes, compras, pagamentos, dashboard):
    api_router.include_router(modulo.router)
