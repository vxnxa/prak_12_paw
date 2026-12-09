"""Bagian 2 nomor 4 — Tambah mata kuliah TANPA db.commit().

Jalankan: python coba_tanpa_commit.py

Skrip ini sengaja tidak memanggil db.commit(), lalu membuka session
baru untuk memeriksa apakah barisnya tersimpan.
"""

from app.database import Session, engine
from app.models import Matkul

BARU = {"kode": "IF25-21030", "nama": "Kecerdasan Buatan", "sks": 3}

with Session(engine) as db:
    db.add(Matkul(**BARU))
    # db.commit()  <- dihapus: tidak ada commit di sini
    print("Di dalam session yang sama, baris terlihat:",
          db.query(Matkul).filter_by(kode=BARU["kode"]).count())

with Session(engine) as db:
    print("Di session baru, baris tersimpan:",
          db.query(Matkul).filter_by(kode=BARU["kode"]).count())

# Hasil:
#   Di dalam session yang sama, baris terlihat: 1
#   Di session baru, baris tersimpan: 0
# Alasan: tanpa commit, INSERT hanya ada di transaksi session itu dan
# dibatalkan (rollback) saat session ditutup. Di session yang sama
# barisnya masih terlihat karena transaksinya belum selesai; begitu
# session ditutup, tidak ada yang tersimpan ke PostgreSQL.
