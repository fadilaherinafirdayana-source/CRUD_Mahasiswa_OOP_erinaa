from fastapi import FastAPI

from db_config import engine, Base
from models.mahasiswa.models import Mahasiswa
from routers.mahasiswa import router as mahasiswa_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="API CRUD Mahasiswa",
    description="REST API untuk mengelola data mahasiswa",
    version="1.0.0"
)

app.include_router(mahasiswa_router)

@app.get("/")
def home():
    return {"message": "API CRUD Mahasiswa berhasil dijalankan"}