import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session

load_dotenv()
engine = create_engine(os.environ["DATABASE_URL"])


class Base(DeclarativeBase):
    pass


def get_db():
    """Buka satu Session per request, tutup lagi setelah selesai.

    Dipakai FastAPI sebagai dependency: Depends(get_db). Tanpa commit,
    perubahan di dalam session dibatalkan saat session ditutup (lihat
    coba_tanpa_commit.py).
    """
    with Session(engine) as db:
        yield db
