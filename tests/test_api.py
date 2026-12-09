"""Tes API KRS (Bagian 3) dan API inventaris (Bagian 4) di atas PostgreSQL.

Jalankan dari folder repo: .venv/bin/python -m pytest tests/ -q
Memakai basis data yang sama dengan .env; data uji dibersihkan lagi
di akhir setiap tes supaya tidak mengotori tabel.
"""

from fastapi.testclient import TestClient

from app.main import app as app_krs
from uts.app.main import app as app_alat

KRS = TestClient(app_krs)
ALAT = TestClient(app_alat)

BARU_KRS = {"kode": "IF25-21099", "nama": "Kerja Praktik", "sks": 2}
# IF25-21099 sudah ada di seed; untuk POST baru dipakai kode lain:
BARU_KRS2 = {"kode": "IF25-21040", "nama": "Sistem Operasi", "sks": 3}


def test_krs_akar():
    assert KRS.get("/").json() == {"pesan": "API KRS berjalan"}


def test_krs_daftar_memuat_seed():
    r = KRS.get("/matkul")
    assert r.status_code == 200
    kode = {m["kode"] for m in r.json()}
    assert "IF25-22014" in kode and "IF25-21099" in kode


def test_krs_crud():
    r = KRS.post("/matkul", json=BARU_KRS2)
    assert r.status_code == 201, r.text
    assert r.json()["kode"] == "IF25-21040"
    assert KRS.post("/matkul", json=BARU_KRS2).status_code == 409
    assert KRS.get("/matkul/IF25-21040").status_code == 200
    assert KRS.get("/matkul/IF25-99999").status_code == 404
    r = KRS.put("/matkul/IF25-21040",
                json={"kode": "IF25-21040", "nama": "Sistem Operasi Lanjut", "sks": 4})
    assert r.status_code == 200 and r.json()["sks"] == 4
    assert KRS.put("/matkul/IF25-99999",
                   json={"kode": "IF25-99999", "nama": "Tidak Ada", "sks": 3}).status_code == 404
    assert KRS.delete("/matkul/IF25-21040").status_code == 204
    assert KRS.delete("/matkul/IF25-21040").status_code == 404


def test_alat_daftar_memuat_seed():
    r = ALAT.get("/alat")
    assert r.status_code == 200
    assert len(r.json()) == 10
    assert r.json()[0]["kategori"] in {"Alat Ukur", "Jaringan", "Elektronika", "Komputer"}


def test_alat_crud():
    baru = {"judul": "Tang Potong", "kategori": "Elektronika",
            "kode_alat": "EL-003", "jumlah": 4, "kondisi": "baik"}
    r = ALAT.post("/alat", json=baru)
    assert r.status_code == 201, r.text
    rid = r.json()["id"]
    assert r.json()["kategori"] == "Elektronika"
    assert ALAT.get(f"/alat/{rid}").status_code == 200
    assert ALAT.get("/alat/99999").status_code == 404
    r = ALAT.put(f"/alat/{rid}", json={**baru, "jumlah": 6})
    assert r.status_code == 200 and r.json()["jumlah"] == 6
    assert ALAT.put("/alat/99999", json=baru).status_code == 404
    assert ALAT.post("/alat", json={**baru, "judul": "AB",
                                    "jumlah": -1,
                                    "kondisi": "hilang"}).status_code == 422
    assert ALAT.delete(f"/alat/{rid}").status_code == 204
    assert ALAT.delete(f"/alat/{rid}").status_code == 404
