"""Bagian 2 nomor 2 — Cetak mata kuliah ber-SKS 3 urut nama.

Jalankan: python coba.py
"""

from sqlalchemy import select

from app.database import Session, engine
from app.models import Matkul

with Session(engine) as db:
    query = select(Matkul).where(Matkul.sks == 3).order_by(Matkul.nama)
    for matkul in db.scalars(query):
        print(f"{matkul.kode} — {matkul.nama} ({matkul.sks} SKS)")

# Hasil (4 baris, urut nama):
#   IF25-21012 — Basis Data (3 SKS)
#   IF25-21020 — Jaringan Komputer (3 SKS)
#   IF25-22017 — Pengembangan Aplikasi Mobile (3 SKS)
#   IF25-22014 — Pengembangan Aplikasi Web (3 SKS)
# Alasan: WHERE menyaring SKS 3, ORDER BY nama mengurutkan abjad;
# SQLAlchemy menerjemahkan select/where/order_by menjadi SQL.
