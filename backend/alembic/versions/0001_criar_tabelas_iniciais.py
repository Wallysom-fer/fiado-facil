"""Cria as tabelas iniciais do FiadoFácil

Revision ID: 0001
Revises:
Create Date: 2026-12-16
"""
from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op

revision: str = "0001"
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "usuarios",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("nome", sa.String(100), nullable=False),
        sa.Column("email", sa.String(150), nullable=False),
        sa.Column("senha_hash", sa.String(255), nullable=False),
        sa.Column("criado_em", sa.DateTime(), nullable=False),
    )
    op.create_index("ix_usuarios_email", "usuarios", ["email"], unique=True)

    op.create_table(
        "clientes",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column(
            "usuario_id",
            sa.Integer(),
            sa.ForeignKey("usuarios.id", ondelete="CASCADE"),
            nullable=False,
        ),
        sa.Column("nome", sa.String(100), nullable=False),
        sa.Column("telefone", sa.String(20)),
        sa.Column("observacao", sa.Text()),
        sa.Column("criado_em", sa.DateTime(), nullable=False),
        sa.Column("atualizado_em", sa.DateTime()),
    )
    op.create_index("ix_clientes_usuario_id", "clientes", ["usuario_id"])

    op.create_table(
        "compras",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column(
            "cliente_id",
            sa.Integer(),
            sa.ForeignKey("clientes.id", ondelete="RESTRICT"),
            nullable=False,
        ),
        sa.Column("data_compra", sa.DateTime(), nullable=False),
        sa.Column("observacao", sa.Text()),
        sa.Column("criado_em", sa.DateTime(), nullable=False),
    )
    op.create_index("ix_compras_cliente_id", "compras", ["cliente_id"])

    op.create_table(
        "itens_compra",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column(
            "compra_id",
            sa.Integer(),
            sa.ForeignKey("compras.id", ondelete="CASCADE"),
            nullable=False,
        ),
        sa.Column("descricao", sa.String(150), nullable=False),
        sa.Column("quantidade", sa.Integer(), nullable=False),
        sa.Column("valor_unitario", sa.Numeric(10, 2), nullable=False),
        sa.CheckConstraint("quantidade > 0", name="ck_itens_compra_quantidade"),
        sa.CheckConstraint("valor_unitario > 0", name="ck_itens_compra_valor"),
    )
    op.create_index("ix_itens_compra_compra_id", "itens_compra", ["compra_id"])

    op.create_table(
        "pagamentos",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column(
            "compra_id",
            sa.Integer(),
            sa.ForeignKey("compras.id", ondelete="RESTRICT"),
            nullable=False,
        ),
        sa.Column("valor_pago", sa.Numeric(10, 2), nullable=False),
        sa.Column("data_pagamento", sa.DateTime(), nullable=False),
        sa.Column("observacao", sa.Text()),
        sa.Column("criado_em", sa.DateTime(), nullable=False),
        sa.CheckConstraint("valor_pago > 0", name="ck_pagamentos_valor"),
    )
    op.create_index("ix_pagamentos_compra_id", "pagamentos", ["compra_id"])


def downgrade() -> None:
    op.drop_table("pagamentos")
    op.drop_table("itens_compra")
    op.drop_table("compras")
    op.drop_table("clientes")
    op.drop_table("usuarios")
