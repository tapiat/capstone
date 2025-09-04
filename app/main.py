from fastapi import FastAPI
from app.routers import catalogo_router

app = FastAPI(title="Totem Retail API")

# Incluir router de catálogo
app.include_router(catalogo_router.router)

@app.get("/")
def root():
    return {"status": "ok", "msg": "Totem Retail API funcionando 🚀"}
