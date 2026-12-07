import streamlit as st
import pandas as pd

from database.connection import SessionLocal
from database.models import Cliente

st.set_page_config(
    page_title="Clientes",
    layout="wide"
)

db = SessionLocal()

st.title("Cadastro de Clientes")

with st.form("novo_cliente"):
    nome = st.text_input("Nome")
    telefone = st.text_input("Telefone")

    salvar = st.form_submit_button("Salvar")

    if salvar:

        if not nome.strip():
            st.error("Informe o nome do cliente")

        else:
            cliente = Cliente(
                nome=nome,
                telefone=telefone,
                ativo=True
            )

            db.add(cliente)
            db.commit()

            st.success("Cliente cadastrado com sucesso")
            st.rerun()

clientes = db.query(Cliente).all()

dados = []

for c in clientes:
    dados.append(
        {
            "ID": c.id,
            "Nome": c.nome,
            "Telefone": c.telefone
        }
    )

if dados:
    st.dataframe(
        pd.DataFrame(dados),
        use_container_width=True
    )

db.close()
