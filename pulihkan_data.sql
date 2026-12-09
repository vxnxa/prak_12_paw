-- pulihkan_data.sql — dipakai sekali setelah `alembic upgrade head`
-- pada Bagian 3 nomor 1: tabel matkul sudah dibuat oleh migrasi, jadi
-- berkas ini hanya membuat ulang mahasiswa + krs lalu mengisi kembali
-- semua data (seed.sql + data diri dari query.sql + mata kuliah dari
-- tambah.py). Bukan pengganti schema.sql/seed.sql.

CREATE TABLE mahasiswa (
  id SERIAL PRIMARY KEY,
  nim CHAR(9) UNIQUE NOT NULL,
  nama TEXT NOT NULL
);
CREATE TABLE krs (
  mahasiswa_id INT REFERENCES mahasiswa(id) ON DELETE CASCADE,
  matkul_id INT REFERENCES matkul(id),
  semester INT NOT NULL,
  PRIMARY KEY (mahasiswa_id, matkul_id, semester)
);

INSERT INTO mahasiswa (nim, nama) VALUES
  ('124140101', 'Rani'), ('124140102', 'Bima'), ('124150103', 'Sari'),
  ('124140013', 'Sheiryzka Revania Maharani');
INSERT INTO matkul (kode, nama, sks) VALUES
  ('IF25-22014', 'Pengembangan Aplikasi Web', 3),
  ('IF25-22017', 'Pengembangan Aplikasi Mobile', 3),
  ('IF25-21012', 'Basis Data', 3),
  ('IF25-21020', 'Jaringan Komputer', 3),
  ('IF25-21099', 'Kerja Praktik', 2),
  ('IF25-22020', 'Jaringan Komputer', 3);
INSERT INTO krs (mahasiswa_id, matkul_id, semester) VALUES
  (1, 1, 3), (1, 2, 3), (1, 3, 3), (2, 1, 3), (2, 4, 3), (3, 3, 3),
  (4, 1, 3), (4, 2, 3), (4, 3, 3);
