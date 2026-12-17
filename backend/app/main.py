from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from .database import get_db, settings
from .models import Usuario
from .routes import auth, clientes, compras, pagamentos
from .security import usuario_logado

app = FastAPI(title="FiadoFácil API")
app.add_middleware(CORSMiddleware, allow_origins=[settings.frontend_url],
                   allow_methods=["*"], allow_headers=["*"])
for modulo in (auth, clientes, compras, pagamentos):
    app.include_router(modulo.router)


@app.get("/dashboard", tags=["Dashboard"])
def dashboard(db: Session = Depends(get_db), usuario: Usuario = Depends(usuario_logado)):
    lista = clientes.listar(db=db, usuario=usuario)
    registros = compras.listar(db=db, usuario=usuario)
    return {
        "total_a_receber": str(sum(c.saldo_devedor for c in lista)),
        "total_clientes": len(lista),
        "total_compras": len(registros),
        "recentes": [{"id": c.id, "cliente_nome": c.cliente_nome, "data_compra": c.data_compra,
                      "descricao": ", ".join(i.descricao for i in c.itens), "total": str(c.total)}
                     for c in registros[:3]],
    }
