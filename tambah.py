"""Bagian 2 nomor 3 — Tambah satu mata kuliah, jalankan dua kali.

Jalankan: python tambah.py
Jalankan lagi: python tambah.py   (tanpa mengubah apa pun)
"""

from sqlalchemy.exc import IntegrityError

from app.database import Session, engine
from app.models import Matkul

BARU = {"kode": "IF25-22020", "nama": "Jaringan Komputer", "sks": 3}

with Session(engine) as db:
    try:
        db.add(Matkul(**BARU))
        db.commit()
        print(f"Tersimpan: {BARU['kode']} — {BARU['nama']}")
    except IntegrityError:
        db.rollback()
        print(f"Sudah ada: {BARU['kode']} tidak ditambah dua kali.")
    print("Jumlah baris kode IF25-22020 di tabel:",
          db.query(Matkul).filter_by(kode=BARU["kode"]).count())

# Jalankan pertama:  "Tersimpan: IF25-22020 — Jaringan Komputer", jumlah 1.
# Jalankan kedua:    "Sudah ada: IF25-22020 tidak ditambah dua kali.", jumlah 1.
# Alasan data tetap ada: db.commit() menulis baris itu ke PostgreSQL,
# bukan ke list di memori. Server atau skrip boleh mati dan dijalankan
# ulang — barisnya tetap tersimpan di basis data. UNIQUE pada kolom kode
# yang mencegah duplikat saat dijalankan kedua kali.
