from sqlalchemy import Column, Integer, String
from db_config import Base

class Mahasiswa(Base):
    __tablename__ = "mahasiswa"

    id = Column(Integer, primary_key=True, index=True)
    nim = Column(String(20), unique=True, index=True)
    nama = Column(String(100), nullable=False)
    jurusan = Column(String(100), nullable=False)
    email = Column(String(100), unique=True)