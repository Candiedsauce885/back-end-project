"""rebuild characters table

Revision ID: 1ed15f266ba1
Revises: 6898188106e8
Create Date: 2026-11-18 23:16:04.029278

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '1ed15f266ba1'
down_revision = '6898188106e8'
branch_labels = None
depends_on = None


def upgrade():
    op.drop_table('characters')
    op.create_table('characters',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('user_id', sa.Integer(), nullable=False),
        sa.Column('race', sa.String(), nullable=False),
        sa.Column('character_class', sa.String(), nullable=True),
        sa.Column('name', sa.String(), nullable=False),
        sa.Column('level', sa.Integer(), nullable=False, server_default='1'),
        sa.Column('gold', sa.Integer(), nullable=False, server_default='0'),
        sa.PrimaryKeyConstraint('id'),
        sa.ForeignKeyConstraint(['user_id'], ['users.id'])
        )


def downgrade():
    pass
