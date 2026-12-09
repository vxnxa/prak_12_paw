"""tambah kolom deskripsi

Revision ID: 9038fa3438a1
Revises: e7a790e24de3
Create Date: 2026-12-09 14:43:56.608014

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '9038fa3438a1'
down_revision: Union[str, Sequence[str], None] = 'e7a790e24de3'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    # Dibuat dengan `alembic revision --autogenerate`, lalu disesuaikan:
    # autogenerate juga menulis op.drop_table('mahasiswa') dan
    # op.drop_table('krs') karena kedua tabel itu tidak ada di model
    # SQLAlchemy (hanya matkul yang dimodelkan). Kedua baris itu dihapus
    # — tabel mahasiswa dan krs tetap dipakai dan tidak boleh hilang.
    op.add_column('matkul', sa.Column('deskripsi', sa.String(), nullable=True))


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('matkul', 'deskripsi')
