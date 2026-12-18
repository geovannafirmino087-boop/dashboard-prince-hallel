
import streamlit as st
import pandas as pd
import plotly.express as px

# =====================================
# CONFIGURAÇÃO
# =====================================

st.set_page_config(
    page_title="Prince Med | Hallel",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================
# IDENTIDADE VISUAL
# =====================================

st.markdown("""
<style>
.stApp {
    background-color: #0b1919;
    color: #e7eeee;
}

[data-testid="stSidebar"] {
    background-color: #102625;
    border-right: 1px solid #244442;
}

[data-testid="stSidebar"] * {
    color: #e7eeee !important;
}

h1, h2, h3 {
    color: #e5f3ef !important;
}

p, label {
    color: #b8ceca;
}

.kpi {
    background: linear-gradient(145deg, #173b37, #102a28);
    border: 1px solid #28534d;
    border-radius: 12px;
    padding: 18px;
    min-height: 112px;
}

.kpi-label {
    color: #a9c7c0;
    font-size: 13px;
}

.kpi-value {
    color: #67d6bd;
    font-size: 27px;
    font-weight: 700;
    margin-top: 9px;
}

.kpi-note {
    color: #a9c7c0;
    font-size: 11px;
    margin-top: 5px;
}

section[data-testid="stMain"] {
    background-color: #0b1919;
}

div[data-testid="stDataFrame"] {
    border: 1px solid #28534d;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

# =====================================
# DADOS DEMONSTRATIVOS
# =====================================

contratos = pd.DataFrame({
    "Empresa": ["Prince Med", "Hallel", "Prince Med", "Hallel"],
    "Órgão": [
        "Prefeitura de Guarulhos",
        "Secretaria de Saúde",
        "Hospital Regional",
        "Prefeitura de Osasco"
    ],
    "Contrato": ["001/2026", "015/2026", "023/2026", "031/2026"],
    "Valor": [180000, 250000, 95000, 120000],
    "Saldo": [120000, 180000, 35000, 70000],
    "Vencimento": [
        "30/06/2027", "15/08/2027",
        "20/03/2027", "10/12/2027"
    ],
    "Situação": ["Vigente", "Vigente", "Vigente", "Vigente"]
})

pedidos = pd.DataFrame({
    "Pedido": ["PED-001", "PED-002", "PED-003", "PED-004"],
    "Empresa": ["Prince Med", "Hallel", "Prince Med", "Hallel"],
    "Órgão": [
        "Guarulhos", "Osasco", "Hospital Regional", "Secretaria de Saúde"
    ],
    "Valor": [25000, 38000, 18000, 42000],
    "Situação": ["Faturado", "Pendente", "Em separação", "Faturado"]
})

financeiro = pd.DataFrame({
    "Mês": ["Jul", "Ago", "Set", "Out", "Nov", "Dez"],
    "Prince Med": [85000, 92000, 110000, 105000, 125000, 135000],
    "Hallel": [65000, 70000, 78000, 85000, 90000, 98000]
})

clientes = pd.DataFrame({
    "Órgão": [
        "Prefeitura de Guarulhos",
        "Prefeitura de Osasco",
        "Hospital Regional",
        "Secretaria de Saúde"
    ],
    "Estado": ["SP", "SP", "SP", "SP"],
    "Empresa": ["Prince Med", "Hallel", "Prince Med", "Hallel"]
})

produtos = pd.DataFrame({
    "Produto": [
        "Fórmula enteral",
        "Suplemento nutricional",
        "Fórmula infantil",
        "Dieta especializada"
    ],
    "Categoria": ["Nutrição", "Suplementação", "Infantil", "Nutrição"],
    "Estoque demonstrativo": [120, 85, 200, 60]
})

licitacoes = pd.DataFrame({
    "Processo": ["PE 001/2027", "PE 002/2027", "PE 003/2027"],
    "Órgão": ["Guarulhos", "Osasco", "Santos"],
    "Empresa": ["Prince Med", "Hallel", "Prince Med"],
    "Situação": ["Em análise", "Proposta enviada", "Disputado"]
})

# =====================================
# MENU LATERAL
# =====================================

st.sidebar.markdown("## PRINCE MED")
st.sidebar.markdown("### & HALLEL NUTRIÇÃO")
st.sidebar.caption("PAINEL DE GESTÃO EMPRESARIAL")
st.sidebar.divider()

empresa = st.sidebar.selectbox(
    "Empresa",
    ["Consolidado", "Prince Med", "Hallel"]
)

pagina = st.sidebar.radio(
    "NAVEGAÇÃO",
    [
        "Visão geral",
        "Contratos e atas",
        "Pedidos e empenhos",
        "Financeiro",
        "Clientes e órgãos",
        "Produtos e estoque",
        "Licitações"
    ]
)

st.sidebar.divider()
st.sidebar.caption("Versão inicial • Dados demonstrativos")

# =====================================
# FILTRO DE EMPRESA
# =====================================

def filtrar_empresa(df):
    if empresa == "Consolidado" or "Empresa" not in df.columns:
        return df
    return df[df["Empresa"] == empresa]

contratos_filtrados = filtrar_empresa(contratos)
pedidos_filtrados = filtrar_empresa(pedidos)
clientes_filtrados = filtrar_empresa(clientes)
licitacoes_filtradas = filtrar_empresa(licitacoes)

# =====================================
# CABEÇALHO
# =====================================

st.caption("GESTÃO • CONTROLADORIA • LICITAÇÕES")
st.title(pagina)

st.markdown(
    f"**Empresa selecionada:** {empresa}  |  "
    "**Ambiente:** Demonstração"
)

st.divider()

# =====================================
# COMPONENTE DE INDICADORES
# =====================================

def indicador(titulo, valor, observacao):
    st.markdown(f"""
    <div class="kpi">
        <div class="kpi-label">{titulo}</div>
        <div class="kpi-value">{valor}</div>
        <div class="kpi-note">{observacao}</div>
    </div>
    """, unsafe_allow_html=True)

# =====================================
# VISÃO GERAL
# =====================================

if pagina == "Visão geral":

    c1, c2, c3, c4 = st.columns(4)

    faturamento = (
        financeiro["Prince Med"].sum()
        + financeiro["Hallel"].sum()
    )

    valor_contratado = contratos_filtrados["Valor"].sum()
    saldo = contratos_filtrados["Saldo"].sum()

    with c1:
        indicador("Faturamento demonstrativo", f"R$ {faturamento:,.2f}", "Período ilustrativo")

    with c2:
        indicador("Contratos ativos", str(len(contratos_filtrados)), "Registros de demonstração")

    with c3:
        indicador("Valor contratado", f"R$ {valor_contratado:,.2f}", "Carteira ilustrativa")

    with c4:
        indicador("Saldo contratual", f"R$ {saldo:,.2f}", "Saldo ilustrativo")

    st.markdown("### Evolução financeira")

    financeiro_plot = financeiro.melt(
        id_vars="Mês",
        var_name="Empresa",
        value_name="Faturamento"
    )

    if empresa != "Consolidado":
        financeiro_plot = financeiro_plot[
            financeiro_plot["Empresa"] == empresa
        ]

    grafico = px.line(
        financeiro_plot,
        x="Mês",
        y="Faturamento",
        color="Empresa",
        markers=True,
        template="plotly_dark"
    )

    grafico.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        legend_title_text=""
    )

    st.plotly_chart(grafico, use_container_width=True)

    esquerda, direita = st.columns(2)

    with esquerda:
        st.markdown("### Contratos por empresa")
        resumo = contratos_filtrados.groupby("Empresa")["Valor"].sum().reset_index()
        fig = px.pie(
            resumo,
            names="Empresa",
            values="Valor",
            hole=0.55,
            template="plotly_dark"
        )
        fig.update_layout(paper_bgcolor="rgba(0,0,0,0)")
        st.plotly_chart(fig, use_container_width=True)

    with direita:
        st.markdown("### Pedidos por situação")
        resumo_pedidos = pedidos_filtrados["Situação"].value_counts().reset_index()
        resumo_pedidos.columns = ["Situação", "Quantidade"]
        fig = px.bar(
            resumo_pedidos,
            x="Situação",
            y="Quantidade",
            template="plotly_dark"
        )
        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)"
        )
        st.plotly_chart(fig, use_container_width=True)

    st.markdown("### Últimos contratos cadastrados")
    st.dataframe(contratos_filtrados, use_container_width=True, hide_index=True)

# =====================================
# CONTRATOS
# =====================================

elif pagina == "Contratos e atas":

    st.markdown("### Controle de contratos")

    st.caption("Dados fictícios para demonstração. Integração Omie será adicionada futuramente.")

    st.metric("Total de contratos", len(contratos_filtrados))
    st.dataframe(contratos_filtrados, use_container_width=True, hide_index=True)

# =====================================
# PEDIDOS
# =====================================

elif pagina == "Pedidos e empenhos":

    st.markdown("### Acompanhamento de pedidos e empenhos")
    st.metric("Pedidos cadastrados", len(pedidos_filtrados))
    st.dataframe(pedidos_filtrados, use_container_width=True, hide_index=True)

# =====================================
# FINANCEIRO
# =====================================

elif pagina == "Financeiro":

    st.markdown("### Painel financeiro")

    dados = financeiro.melt(
        id_vars="Mês",
        var_name="Empresa",
        value_name="Faturamento"
    )

    if empresa != "Consolidado":
        dados = dados[dados["Empresa"] == empresa]

    fig = px.bar(
        dados,
        x="Mês",
        y="Faturamento",
        color="Empresa",
        barmode="group",
        template="plotly_dark"
    )

    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)"
    )

    st.plotly_chart(fig, use_container_width=True)

# =====================================
# CLIENTES
# =====================================

elif pagina == "Clientes e órgãos":

    st.markdown("### Cadastro e acompanhamento de órgãos")
    st.dataframe(clientes_filtrados, use_container_width=True, hide_index=True)

# =====================================
# ESTOQUE
# =====================================

elif pagina == "Produtos e estoque":

    st.markdown("### Produtos e estoque")
    st.dataframe(produtos, use_container_width=True, hide_index=True)

# =====================================
# LICITAÇÕES
# =====================================

elif pagina == "Licitações":

    st.markdown("### Acompanhamento de licitações")
    st.dataframe(licitacoes_filtradas, use_container_width=True, hide_index=True)

# =====================================
# RODAPÉ
# =====================================

st.divider()
st.caption(
    "PRINCE MED & HALLEL | Dashboard em desenvolvimento | "
    "Dados demonstrativos, sem conexão com a Omie."
)