"""init postgresql

Revision ID: 06699862b334
Revises: eaf0aa353fcd
Create Date: 2025-10-22 16:56:01.790401

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '06699862b334'
down_revision: Union[str, Sequence[str], None] = 'eaf0aa353fcd'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
