"""API KRS — Bagian 3 nomor 3.

Sama seperti API P11, tetapi list Python diganti PostgreSQL lewat
SQLAlchemy. Halaman Next.js P11 tidak diubah sama sekali.

Jalankan: uvicorn app.main:app --port 8000
"""

from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from .database import get_db
from .models import Matkul
from .schemas import MatkulIn, MatkulOut

app = FastAPI(title="API KRS dengan PostgreSQL")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)

DB = Annotated[Session, Depends(get_db)]


@app.get("/")
def akar():
    return {"pesan": "API KRS berjalan"}


@app.get("/matkul", response_model=list[MatkulOut])
def daftar(db: DB):
    return db.scalars(select(Matkul).order_by(Matkul.nama)).all()


@app.get("/matkul/{kode}", response_model=MatkulOut)
def satu(kode: str, db: DB):
    matkul = db.scalars(select(Matkul).where(Matkul.kode == kode)).first()
    if matkul is None:
        raise HTTPException(status_code=404, detail="Mata kuliah tidak ditemukan")
    return matkul


@app.post("/matkul", response_model=MatkulOut, status_code=201)
def tambah(m: MatkulIn, db: DB):
    baru = Matkul(**m.model_dump())
    db.add(baru)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Kode mata kuliah sudah ada")
    db.refresh(baru)
    return baru


@app.put("/matkul/{kode}", response_model=MatkulOut)
def ubah(kode: str, m: MatkulIn, db: DB):
    matkul = db.scalars(select(Matkul).where(Matkul.kode == kode)).first()
    if matkul is None:
        raise HTTPException(status_code=404, detail="Mata kuliah tidak ditemukan")
    for kunci, nilai in m.model_dump().items():
        setattr(matkul, kunci, nilai)
    matkul.kode = kode
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Kode mata kuliah sudah ada")
    db.refresh(matkul)
    return matkul


@app.delete("/matkul/{kode}", status_code=204)
def hapus(kode: str, db: DB):
    matkul = db.scalars(select(Matkul).where(Matkul.kode == kode)).first()
    if matkul is None:
        raise HTTPException(status_code=404, detail="Mata kuliah tidak ditemukan")
    db.delete(matkul)
    db.commit()
    return None
