import os

import pandas as pd
import plotly.express as px
import streamlit as st

from dotenv import load_dotenv
from openrouter import OpenRouter

from src.llm import run_agent

from src.metrics import (
    ticket_medio,
    receita_por_mes,
    total_pedidos,
    receita_total,
    receita_media_por_cliente,
)


# ==========================================
# CONFIGURACOES
# ==========================================

load_dotenv()


@st.cache_data
def load_data():
    return pd.read_csv(
        "data_processed/sales_clean.csv",
        sep=";",
        decimal=","
    )


def formatar_moeda(valor):
    return (
        f"R$ {valor:,.2f}"
        .replace(",", "X")
        .replace(".", ",")
        .replace("X", ".")
    )


# ==========================================
# PAINEL DE VENDAS
# ==========================================

def painel_vendas():

    df = load_data()

    st.title("📊 Data Pilot")
    st.caption("Painel inteligente de análise de vendas")

    st.divider()

    # FILTRO DE CATEGORIAS

    categorias = sorted(df["categoria"].dropna().unique())

    categorias_selecionadas = st.multiselect(
        "Filtrar por categoria",
        options=categorias,
        default=categorias
    )

    filtered_df = df[
        df["categoria"].isin(categorias_selecionadas)
    ]

    # METRICAS

    receita = receita_total(filtered_df)

    pedidos = total_pedidos(filtered_df)

    ticket = ticket_medio(filtered_df)

    receita_cliente = receita_media_por_cliente(filtered_df)

    # CARDS

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "💰 Receita total",
            formatar_moeda(receita)
        )

    with col2:
        st.metric(
            "🛒 Pedidos concluídos",
            pedidos
        )

    with col3:
        st.metric(
            "💳 Ticket médio",
            formatar_moeda(ticket)
        )

    with col4:
        st.metric(
            "👥 Receita média por cliente",
            formatar_moeda(receita_cliente)
        )

    st.divider()

    # GRAFICO MENSAL

    st.subheader("📈 Receita por mês")

    dados_mensais = receita_por_mes(filtered_df)

    if dados_mensais.empty:
        st.info("Não há vendas concluídas para os filtros selecionados.")
    else:
        fig = px.line(
            dados_mensais,
            x="mes",
            y="receita",
            markers=True,
            title="Evolução mensal da receita"
        )

        fig.update_traces(
            line_color="#8B5CF6",
            line_width=3
        )

        fig.update_layout(
            xaxis_title="Mês",
            yaxis_title="Receita (R$)",
            hovermode="x unified"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    st.divider()

    # TABELA DE DADOS

    st.subheader("📋 Dados das vendas")

    st.dataframe(
        filtered_df,
        use_container_width=True
    )


# ==========================================
# CHAT COM INTELIGENCIA ARTIFICIAL
# ==========================================

def data_chat():

    st.title("🤖 Converse com seus dados")

    st.caption(
        "Pergunte sobre receita, pedidos, clientes, "
        "cancelamentos e outros indicadores."
    )

    st.info(
        "Os cálculos são realizados pelo Python. "
        "A inteligência artificial utiliza ferramentas "
        "para explicar os resultados."
    )

    # HISTORICO DA CONVERSA

    if "data_chat_messages" not in st.session_state:
        st.session_state.data_chat_messages = []

    messages = st.session_state.data_chat_messages

    for message in messages:

        with st.chat_message(message["role"]):
            st.write(message["content"])

    # CAMPO DE PERGUNTA

    question = st.chat_input(
        "Pergunte algo sobre as vendas..."
    )

    if question:

        messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.write(question)

        with st.chat_message("assistant"):

            with st.spinner("Analisando os dados..."):

                api_key = os.getenv("OPENROUTER_API_KEY")

                if not api_key:

                    answer = (
                        "A chave do OpenRouter ainda não foi configurada. "
                        "Configure OPENROUTER_API_KEY no arquivo .env."
                    )

                else:

                    try:

                        with OpenRouter(api_key=api_key) as client:

                            answer = run_agent(
                                client,
                                question,
                                load_data()
                            )

                    except Exception:

                        answer = (
                            "Não foi possível consultar o OpenRouter. "
                            "Verifique a conexão, a chave de API "
                            "e o modelo configurado."
                        )

            st.write(answer)

        messages.append({
            "role": "assistant",
            "content": answer
        })


# ==========================================
# MENU PRINCIPAL
# ==========================================

def main():

    st.set_page_config(
        page_title="Data Pilot",
        page_icon="📊",
        layout="wide"
    )

    with st.sidebar:

        st.title("🚀 Data Pilot")

        st.caption("Análise inteligente de vendas")

        st.divider()

        menu = st.radio(
            "Navegação",
            [
                "📊 Painel de vendas",
                "🤖 Converse com os dados"
            ]
        )

        st.divider()

        st.caption("Projeto desenvolvido com Python e IA")

    if menu == "📊 Painel de vendas":

        painel_vendas()

    elif menu == "🤖 Converse com os dados":

        data_chat()


# ==========================================
# EXECUCAO
# ==========================================

if __name__ == "__main__":
    main()
