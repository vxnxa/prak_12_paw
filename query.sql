-- query.sql — Prak 12 PAW, Bagian 1
-- Basis data: krs_124140013 (Sheiryzka Revania Maharani, NIM 124140013)
-- Dijalankan dengan: psql -d krs_124140013 -f query.sql
-- (CREATE DATABASE dijalankan dari psql yang tersambung ke basis data postgres)

-- ============================================================
-- Soal 1.1 (Bagian 1 nomor 1) — Buat basis data, jalankan schema.sql dan seed.sql
-- ============================================================
-- Di terminal, dari folder repo ini:
--   createdb krs_124140013
--   psql -d krs_124140013 -f schema.sql
--   psql -d krs_124140013 -f seed.sql
-- Hasil \dt: tiga tabel — mahasiswa, matkul, krs.
-- SELECT * FROM matkul; menampilkan 5 mata kuliah:
--   IF25-22014 Pengembangan Aplikasi Web (3 SKS)
--   IF25-22017 Pengembangan Aplikasi Mobile (3 SKS)
--   IF25-21012 Basis Data (3 SKS)
--   IF25-21020 Jaringan Komputer (3 SKS)
--   IF25-21099 Kerja Praktik (2 SKS)
-- Alasan: skema dan data contoh dipisah supaya basis data bisa dibuat
-- ulang dari nol kapan saja dengan dua perintah yang sama.

-- ============================================================
-- Soal 1.2 (Bagian 1 nomor 2) — Tambahkan diri sendiri, ambil tiga mata kuliah
-- ============================================================
-- A = 3, jadi 3 + (A mod 3) = 3 + 0 = 3 mata kuliah.
-- Sheiryzka mengambil tiga mata kuliah yang sama dengan Rani di seed.
INSERT INTO mahasiswa (nim, nama)
VALUES ('124140013', 'Sheiryzka Revania Maharani');

INSERT INTO krs (mahasiswa_id, matkul_id, semester)
VALUES
  ((SELECT id FROM mahasiswa WHERE nim = '124140013'), 1, 3),
  ((SELECT id FROM mahasiswa WHERE nim = '124140013'), 2, 3),
  ((SELECT id FROM mahasiswa WHERE nim = '124140013'), 3, 3);

-- Bukti: SELECT * FROM mahasiswa WHERE nim = '124140013';
--   id |    nim    |            nama
--   4  | 124140013 | Sheiryzka Revania Maharani
-- SELECT COUNT(*) FROM krs WHERE mahasiswa_id = 4 AND semester = 3; -> 3
-- Alasan: NIM dipakai sebagai penanda unik, jadi INSERT mahasiswa cukup
-- sekali; KRS ditulis lewat subquery id supaya tidak menebak-nebak id.

-- ============================================================
-- Soal 1.3 (Bagian 1 nomor 3) — KRS lengkap semester 3, JOIN tiga tabel
-- ============================================================
SELECT m.nama AS mahasiswa, k.nama AS mata_kuliah, k.sks
FROM krs
JOIN mahasiswa m ON m.id = krs.mahasiswa_id
JOIN matkul k ON k.id = krs.matkul_id
WHERE krs.semester = 3
ORDER BY m.nama, k.nama;

-- Hasil (9 baris): Rani — Basis Data 3, Pengembangan Aplikasi Mobile 3,
--   Pengembangan Aplikasi Web 3; Bima — Jaringan Komputer 3, Pengembangan
--   Aplikasi Web 3; Sari — Basis Data 3; Sheiryzka Revania Maharani —
--   Basis Data 3, Pengembangan Aplikasi Mobile 3, Pengembangan Aplikasi
--   Web 3.
-- Alasan: krs hanya menyimpan id, jadi nama mahasiswa dan nama mata
-- kuliah harus diambil lewat JOIN ke kedua tabel induknya.

-- ============================================================
-- Soal 1.4 (Bagian 1 nomor 4) — Total SKS per mahasiswa di atas 6
-- ============================================================
SELECT m.nama AS mahasiswa, SUM(k.sks) AS total_sks
FROM krs
JOIN mahasiswa m ON m.id = krs.mahasiswa_id
JOIN matkul k ON k.id = krs.matkul_id
GROUP BY m.nama
HAVING SUM(k.sks) > 6
ORDER BY total_sks DESC;

-- Hasil: Rani 9 SKS, Sheiryzka Revania Maharani 9 SKS.
-- (Bima 6 dan Sari 3 tidak tampil karena tidak di atas 6.)
-- Alasan: total dihitung dulu per mahasiswa dengan GROUP BY + SUM,
-- baru disaring dengan HAVING — WHERE tidak bisa dipakai untuk syarat
-- pada hasil agregat. Di hands-on syaratnya 6 + B = 7; hasilnya sama,
-- tetap Rani dan Sheiryzka yang tampil.
