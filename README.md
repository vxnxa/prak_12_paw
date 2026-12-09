# Prak 12 PAW — Basis Data PostgreSQL

Praktikum Minggu 12, IF25-22014 Pengembangan Aplikasi Web, Kelas RA.
Sheiryzka Revania Maharani — NIM 124140013. A = 3 (digit terakhir NIM),
B = 1 (digit kedua dari belakang).

Tugas: https://kuliah.mhabibalgifari.web.id/sesi/58
(dibaca 9 Desember 2026; batas waktu 10 Desember 2026 pukul 00.00)

## Isi repo

- `schema.sql`, `seed.sql` — skema dan data contoh dari starter P12.
- `query.sql` — semua query Bagian 1, per soal, lengkap dengan hasilnya.
- `app/` — API KRS dari P11 yang sudah diganti list Python-nya dengan
  PostgreSQL (SQLAlchemy): `database.py`, `models.py`, `schemas.py`,
  `main.py`, plus migrasi Alembic di `alembic/`.
- `coba.py`, `tambah.py`, `coba_tanpa_commit.py` — latihan SQLAlchemy
  Bagian 2.
- `uts/` — studi kasus Bagian 4: skema `kategori` + `item` (tema Inventaris Laboratorium
  Masakan Nusantara, mengikuti repo UTS referensi
  https://github.com/ansaafrda/uts-paw), API FastAPI di `uts/app/`,
  dan website UTS di `uts/web/` yang sekarang memakai `fetch` ke API,
  bukan lagi localStorage.
- `124140013_TUGAS3_PEMWEB.pdf` — dokumen Bagian 4 nomor 4: tautan
  repo, diagram tabel, tangkapan `/docs`, dan bukti data setelah restart.

## Menjalankan

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # isi DATABASE_URL, jangan commit .env
createdb krs_124140013
psql -d krs_124140013 -f schema.sql
psql -d krs_124140013 -f seed.sql
psql -d krs_124140013 -f query.sql
uvicorn app.main:app --port 8000
```

API UTS (Bagian 4) memakai basis data `inventaris_124140013` dan port 8001:

```bash
createdb inventaris_124140013
cd uts/app && alembic upgrade head && cd ../..
uvicorn uts.app.main:app --port 8001
```

## Bukti uji

Semua query di `query.sql` dijalankan dengan `psql` dan hasilnya dicatat
di dalam berkas itu. API KRS diuji lewat `/docs` dan `tests/test_api.py`;
API inventaris diuji lewat `/docs` di port 8001. Detailnya ada di jawaban
tugas di sesi 58.

## Bukti restart (Bagian 3 nomor 4)

Mata kuliah IF25-21030 Kecerdasan Buatan ditambah lewat /docs (201),
server dimatikan, lalu dinyalakan lagi: `GET /matkul/IF25-21030`
tetap mengembalikan baris itu dan `GET /matkul` berisi 7 mata kuliah.
Di P11 data ini hilang saat server mati; sekarang tersimpan di
PostgreSQL. Bukti yang sama untuk API inventaris ada di
124140013_TUGAS3_PEMWEB.pdf.

## Bukti restart (Bagian 3 nomor 4)

Mata kuliah IF25-21030 Kecerdasan Buatan ditambah lewat /docs (201),
server dimatikan, lalu dinyalakan lagi: `GET /matkul/IF25-21030`
tetap mengembalikan baris itu dan `GET /matkul` berisi 7 mata kuliah.
Di P11 data ini hilang saat server mati; sekarang tersimpan di
PostgreSQL. Bukti yang sama untuk API inventaris ada di
124140013_TUGAS3_PEMWEB.pdf.
