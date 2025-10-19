"""create post table

Revision ID: bbd4e9627d17
Revises: 
Create Date: 2025-10-18 14:32:25.911079

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'bbd4e9627d17'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    op.create_table('posts', sa.Column('id', sa.Integer(), nullable=False, primary_key=True), sa.Column('title', sa.String(), nullable=False))

    

    """Upgrade schema."""
    pass


def downgrade() -> None:
    op.drop_table("posts")
    """Downgrade schema."""
    pass
