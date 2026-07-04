from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from api.endpoints import router

app = FastAPI()

# 1. Montamos la carpeta estática
app.mount("/static", StaticFiles(directory="static"), name="static")

# 2. Servimos el HTML al entrar a la raíz
@app.get("/")
def home():
    return FileResponse("static/index.html")

app.include_router(router)