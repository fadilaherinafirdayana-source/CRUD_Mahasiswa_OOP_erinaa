from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel

from db_config import SessionLocal
from models.mahasiswa.models import Mahasiswa

router = APIRouter(
    prefix="/mahasiswa",
    tags=["Mahasiswa"]
)


# Koneksi database
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Format data mahasiswa
class MahasiswaCreate(BaseModel):
    nim: str
    nama: str
    jurusan: str
    email: str


# CREATE - Tambah mahasiswa
@router.post("/")
def tambah_mahasiswa(
    data: MahasiswaCreate,
    db: Session = Depends(get_db)
):
    mahasiswa = Mahasiswa(
        nim=data.nim,
        nama=data.nama,
        jurusan=data.jurusan,
        email=data.email
    )

    db.add(mahasiswa)
    db.commit()
    db.refresh(mahasiswa)

    return {
        "message": "Mahasiswa berhasil ditambahkan",
        "data": {
            "id": mahasiswa.id,
            "nim": mahasiswa.nim,
            "nama": mahasiswa.nama,
            "jurusan": mahasiswa.jurusan,
            "email": mahasiswa.email
        }
    }


# READ - Tampilkan semua mahasiswa
@router.get("/")
def tampil_mahasiswa(db: Session = Depends(get_db)):
    return db.query(Mahasiswa).all()


# READ - Tampilkan berdasarkan ID
@router.get("/{id}")
def detail_mahasiswa(id: int, db: Session = Depends(get_db)):
    mahasiswa = db.query(Mahasiswa).filter(
        Mahasiswa.id == id
    ).first()

    if not mahasiswa:
        raise HTTPException(
            status_code=404,
            detail="Mahasiswa tidak ditemukan"
        )

    return mahasiswa


# UPDATE - Ubah data mahasiswa
@router.put("/{id}")
def ubah_mahasiswa(
    id: int,
    data: MahasiswaCreate,
    db: Session = Depends(get_db)
):
    mahasiswa = db.query(Mahasiswa).filter(
        Mahasiswa.id == id
    ).first()

    if not mahasiswa:
        raise HTTPException(
            status_code=404,
            detail="Mahasiswa tidak ditemukan"
        )

    mahasiswa.nim = data.nim
    mahasiswa.nama = data.nama
    mahasiswa.jurusan = data.jurusan
    mahasiswa.email = data.email

    db.commit()
    db.refresh(mahasiswa)

    return {
        "message": "Data mahasiswa berhasil diubah",
        "data": mahasiswa
    }


# DELETE - Hapus mahasiswa
@router.delete("/{id}")
def hapus_mahasiswa(id: int, db: Session = Depends(get_db)):
    mahasiswa = db.query(Mahasiswa).filter(
        Mahasiswa.id == id
    ).first()

    if not mahasiswa:
        raise HTTPException(
            status_code=404,
            detail="Mahasiswa tidak ditemukan"
        )

    db.delete(mahasiswa)
    db.commit()

    return {
        "message": "Mahasiswa berhasil dihapus"
    }