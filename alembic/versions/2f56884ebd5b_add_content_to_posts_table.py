"""add content to posts table

Revision ID: 2f56884ebd5b
Revises: bbd4e9627d17
Create Date: 2025-10-19 11:27:20.747131

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '2f56884ebd5b'
down_revision: Union[str, Sequence[str], None] = 'bbd4e9627d17'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:

    op.add_column('posts', sa.Column('content', sa.String(), nullable=False))
    """Upgrade schema."""
    pass


def downgrade() -> None:
    op.drop_column('posts', 'content')
    """Downgrade schema."""
    pass
