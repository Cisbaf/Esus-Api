import os
from dotenv import load_dotenv
from controller import EsusController
from api_service import ApiService
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

load_dotenv(override=True)

EsusController(ApiService(
    url=os.getenv("API_URL"),
    username=os.getenv("API_USERNAME"),
    password=os.getenv("API_PASSWORD")
))

from fastapi import FastAPI
from routes import router

app = FastAPI()
app.include_router(router)
app.mount("/assets", StaticFiles(directory=r"dist/assets"), name="assets")

@app.get("/")
def serve_frontend():
    return FileResponse(r"dist/index.html")