from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from .database import Base


class Matkul(Base):
    """Satu baris tabel matkul menjadi satu object Matkul."""

    __tablename__ = "matkul"

    id: Mapped[int] = mapped_column(primary_key=True)
    kode: Mapped[str] = mapped_column(String(12), unique=True)
    nama: Mapped[str]
    sks: Mapped[int]
    # Ditambahkan di Bagian 3 nomor 2 lewat migrasi Alembic.
    deskripsi: Mapped[str | None] = mapped_column(default=None)
