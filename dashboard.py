import streamlit as st
import pandas as pd
from config import Config
from styles import aplicar_estilos
from data_loader import DataLoader
from metrics import MetricsCalculator
from visualizations import Visualizations
from utils import Utils

# ==========================================================
# CONFIGURAÇÃO INICIAL
# ==========================================================
config = Config()
st.set_page_config(
    page_title=config.PAGE_TITLE,
    page_icon=config.PAGE_ICON,
    layout=config.LAYOUT,
    initial_sidebar_state="expanded"
)

aplicar_estilos()

# Header
st.title("📊 Painel de Controle de Atendimento")
st.markdown("**Visão Estratégica Dark Mode** | Acompanhe volume, qualidade e ofensores.")

# Carrega dados
loader = DataLoader(config)
df = loader.carregar_dados()

# ==========================================================
# SIDEBAR - FILTROS
# ==========================================================
with st.sidebar:
    st.header("🔍 Filtros")

    min_d, max_d = df["Data"].min().date(), df["Data"].max().date()
    data_sel = st.date_input(
        "Período:",
        (min_d, max_d),
        min_value=min_d,
        max_value=max_d
    )

    clientes_lista = sorted(df["Cliente"].dropna().astype(str).unique())
    sel_clientes = st.multiselect("Clientes:", options=clientes_lista)

    atendentes_lista = sorted(df["Atendente"].dropna().astype(str).unique())
    sel_atendentes = st.multiselect("Atendentes:", options=atendentes_lista)

    st.markdown("---")

    tipo_avaliacao = st.radio(
        "📊 Tipo de Avaliação:",
        options=["Cliente", "Inteligência Artificial", "Ambas"],
        index=0
    )

    st.markdown("---")
    st.caption(f"Registros: {len(df)}")

# Aplica filtros
df_filtered = Utils.aplicar_filtros(df, data_sel, sel_clientes, sel_atendentes)

if df_filtered.empty:
    st.warning("⚠️ Nenhum dado encontrado.")
    st.stop()

df_metricas = df_filtered[df_filtered["Motivo_Valido"] == True].copy()

# ==========================================================
# KPIs PRINCIPAIS
# ==========================================================
calc = MetricsCalculator()
metricas = calc.calcular_metricas_gerais(df_metricas, tipo_avaliacao)

kpi1, kpi2, kpi3, kpi4, kpi5 = st.columns(5)

kpi1.metric("📦 Volume Total", metricas['total'])
kpi2.metric(
    metricas['label_nota'],
    f"{metricas['nota_media']:.2f}" if isinstance(
        metricas['nota_media'], float
    ) else metricas['nota_media']
)
kpi3.metric("🔥 Principal Motivo", metricas['top_motivo'])
kpi4.metric(
    metricas['label_detracao'],
    f"{metricas['detratores']:.1f}%" if isinstance(
        metricas['detratores'], (int, float)
    ) else metricas['detratores']
)

if 'convergencia' in metricas and metricas['convergencia'] is not None:
    kpi5.metric(
        "📊 Convergência",
        f"{metricas['convergencia']:.2f}",
        help="Diferença entre médias Cliente vs IA"
    )

st.markdown("---")

# ==========================================================
# TABS
# ==========================================================
tab1, tab2, tab3, tab4 = st.tabs([
    "📈 Visão Geral",
    "👥 Análise de Clientes",
    "🎧 Qualidade da Equipe",
    "📊 Comparativo Avaliações"
])

viz = Visualizations()

# ==========================================================
# TAB 1: VISÃO GERAL
# ==========================================================
with tab1:
    st.subheader("📈 Evolução Diária de Atendimentos")
    diario = df_filtered.groupby("Dia").size().reset_index(name="Chamados")
    fig = viz.criar_grafico_linha(diario, "Dia", "Chamados", config.COLOR_SECONDARY)
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    st.subheader("📅 Volume por Dia da Semana")
    semana = df_filtered["Dia_Semana"].value_counts().reset_index()
    semana.columns = ["Dia", "Chamados"]
    semana["Dia"] = pd.Categorical(
        semana["Dia"],
        categories=config.ORDEM_DIAS,
        ordered=True
    )
    semana = semana.sort_values("Dia")
    fig = viz.criar_grafico_barras(semana, "Dia", "Chamados", config.COLOR_ACCENT)
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    st.subheader("🏆 Top Motivos Recorrentes")
    motivos = df_metricas["Motivo"].value_counts().reset_index().head(10)
    motivos.columns = ["Motivo", "Volume"]
    fig = viz.criar_grafico_barras_horizontal(motivos, "Volume", "Motivo", "Volume")
    st.plotly_chart(fig, use_container_width=True)

# ==========================================================
# TAB 2: ANÁLISE DE CLIENTES
# ==========================================================
with tab2:
    st.subheader("📢 Clientes que MAIS abrem chamados")
    top_clientes = df_filtered["Cliente"].value_counts().reset_index().head(10)
    top_clientes.columns = ["Cliente", "Total Chamados"]
    st.dataframe(top_clientes, use_container_width=True, hide_index=True)

    st.markdown("---")

    st.subheader("🔁 Clientes Recorrentes (Mesmo Motivo)")
    recorr = df_metricas.groupby(
        ["Cliente", "Motivo"]
    ).size().reset_index(name="Repetições")
    recorr_critico = recorr[recorr["Repetições"] >= 3].sort_values(
        "Repetições", ascending=False
    )

    if not recorr_critico.empty:
        st.dataframe(
            recorr_critico,
            use_container_width=True,
            hide_index=True,
            column_config={
                "Repetições": st.column_config.ProgressColumn(
                    "Nível Crítico",
                    format="%d",
                    min_value=0,
                    max_value=int(recorr_critico["Repetições"].max())
                )
            }
        )
    else:
        st.success("Nenhum caso crítico de recorrência no período.")

    st.markdown("---")

    col_aval = "AvaliacaoCliente" if tipo_avaliacao == "Cliente" else "AvaliacaoIA" if tipo_avaliacao == "Inteligência Artificial" else "AvaliacaoCliente"

    col_bom, col_ruim = st.columns(2)

    with col_bom:
        st.subheader(f"😍 Clientes Promotores ({tipo_avaliacao})")
        total_por_cliente = df_metricas["Cliente"].value_counts()
        bons_por_cliente = df_metricas[df_metricas[col_aval] >= 4]["Cliente"].value_counts()

        bons = pd.DataFrame({
            "Total Atendimentos": total_por_cliente,
            "Notas Boas": bons_por_cliente
        }).fillna(0)

        bons["% Promotores"] = (bons["Notas Boas"] / bons["Total Atendimentos"] * 100).round(1)
        bons = bons[bons["Notas Boas"] > 0].sort_values("% Promotores", ascending=False).head(50)
        bons = bons.reset_index().rename(columns={'index': 'Cliente'})

        st.dataframe(
            bons,
            use_container_width=True,
            hide_index=True,
            column_config={
                "% Promotores": st.column_config.ProgressColumn(
                    "% Promotores",
                    format="%.1f%%",
                    min_value=0,
                    max_value=100
                )
            }
        )

    with col_ruim:
        st.subheader(f"😤 Clientes Detratores ({tipo_avaliacao})")
        total_por_cliente = df_metricas["Cliente"].value_counts()
        ruins_por_cliente = df_metricas[df_metricas[col_aval] <= 2]["Cliente"].value_counts()

        ruins = pd.DataFrame({
            "Total Atendimentos": total_por_cliente,
            "Notas Ruins": ruins_por_cliente
        }).fillna(0)

        ruins["% Detratores"] = (ruins["Notas Ruins"] / ruins["Total Atendimentos"] * 100).round(1)
        ruins = ruins[ruins["Notas Ruins"] > 0].sort_values("% Detratores", ascending=False).head(50)
        ruins = ruins.reset_index().rename(columns={'index': 'Cliente'})

        st.dataframe(
            ruins,
            use_container_width=True,
            hide_index=True,
            column_config={
                "% Detratores": st.column_config.ProgressColumn(
                    "% Detratores",
                    format="%.1f%%",
                    min_value=0,
                    max_value=100
                )
            }
        )

# ==========================================================
# TAB 3: QUALIDADE DA EQUIPE
# ==========================================================
with tab3:
    st.subheader(f"⛔ Análise de Negativos por Atendente ({tipo_avaliacao})")

    col_aval = "AvaliacaoCliente" if tipo_avaliacao == "Cliente" else "AvaliacaoIA"

    df_equipe = df_metricas.copy()

    if df_equipe.empty:
        st.warning("⚠️ Nenhum atendente da equipe encontrado.")
    else:
        negativos = df_equipe[df_equipe[col_aval] <= 2]

        resumo = pd.DataFrame({
            "Total Atendimentos": df_equipe["Atendente"].value_counts(),
            "Total Negativos": negativos["Atendente"].value_counts()
        }).fillna(0)

        resumo = resumo[resumo["Total Atendimentos"] > 0]
        resumo["% Negativo"] = (
                resumo["Total Negativos"] / resumo["Total Atendimentos"] * 100
        ).round(1)
        resumo = resumo.sort_values("% Negativo", ascending=False)
        resumo = resumo.reset_index().rename(columns={'index': 'Atendente'})

        st.dataframe(
            resumo,
            use_container_width=True,
            hide_index=True,
            column_config={
                "% Negativo": st.column_config.ProgressColumn(
                    "Taxa de Reclamação",
                    format="%.1f%%",
                    min_value=0,
                    max_value=100
                ),
                "Total Atendimentos": st.column_config.NumberColumn("Volume Total"),
                "Total Negativos": st.column_config.NumberColumn("Qtd. Ruim")
            }
        )

        if len(resumo) > 1:
            st.markdown("#### 🎯 Ranking de Performance (Bons ⬆️ | Ruins ⬇️)")
            fig = viz.criar_ranking_performance(resumo, "Atendente", "% Negativo")
            st.plotly_chart(fig, use_container_width=True)

            col_leg1, col_leg2, col_leg3 = st.columns(3)
            with col_leg1:
                st.markdown("🟢 **Excelente:** ≤ 5% negativos")
            with col_leg2:
                st.markdown("🟡 **Atenção:** 5-15% negativos")
            with col_leg3:
                st.markdown("🔴 **Crítico:** > 15% negativos")

# ==========================================================
# TAB 4: COMPARATIVO DE AVALIAÇÕES
# ==========================================================
with tab4:
    st.subheader("📊 Análise Comparativa: Cliente vs IA")

    df_comp = df_metricas[
        df_metricas["AvaliacaoCliente"].notna() &
        df_metricas["AvaliacaoIA"].notna()
        ].copy()

    if df_comp.empty:
        st.warning("⚠️ Não há registros com ambas as avaliações.")
    else:
        c1, c2, c3 = st.columns(3)

        media_c = df_comp["AvaliacaoCliente"].mean()
        media_ia = df_comp["AvaliacaoIA"].mean()
        diff = abs(media_c - media_ia)

        c1.metric("⭐ Média Cliente", f"{media_c:.2f}")
        c2.metric("🤖 Média IA", f"{media_ia:.2f}")
        c3.metric("📊 Diferença", f"{diff:.2f}")

        st.markdown("---")

        st.subheader("🔍 Dispersão: Cliente vs IA")
        fig = viz.criar_scatter(
            df_comp,
            "AvaliacaoCliente",
            "AvaliacaoIA",
            ["Cliente", "Atendente", "Motivo"]
        )
        st.plotly_chart(fig, use_container_width=True)

        st.markdown("---")

        st.subheader("🎯 Análise de Concordância")
        df_comp["Diferenca"] = (df_comp["AvaliacaoCliente"] - df_comp["AvaliacaoIA"]).abs()
        df_comp["Categoria"] = pd.cut(
            df_comp["Diferenca"],
            bins=[-0.1, 0.5, 1.5, 5],
            labels=["Concordância Alta", "Concordância Moderada", "Divergência Alta"]
        )

        concordancia = df_comp["Categoria"].value_counts().reset_index()
        concordancia.columns = ["Categoria", "Quantidade"]

        fig = viz.criar_pizza(concordancia, "Quantidade", "Categoria")
        st.plotly_chart(fig, use_container_width=True)

        st.markdown("---")

        st.subheader("⚠️ Top Divergências Críticas")
        st.markdown("Casos onde a nota do Cliente e da IA diferem em **2 pontos ou mais**.")

        divergencias = df_comp[df_comp["Diferenca"] >= 2].copy()

        if not divergencias.empty:
            divergencias = divergencias.sort_values("Diferenca", ascending=False).head(50)

            cols_exibir = [
                "Data", "Protocolo", "Cliente", "Atendente",
                "Motivo", "AvaliacaoCliente", "AvaliacaoIA", "Diferenca"
            ]

            st.dataframe(
                divergencias[cols_exibir],
                use_container_width=True,
                hide_index=True,
                column_config={
                    "Data": st.column_config.DatetimeColumn("Data", format="DD/MM/YYYY HH:mm"),
                    "AvaliacaoCliente": st.column_config.NumberColumn("Nota Cliente", format="%.1f"),
                    "AvaliacaoIA": st.column_config.NumberColumn("Nota IA", format="%.1f"),
                    "Diferenca": st.column_config.ProgressColumn(
                        "Disparidade",
                        format="%.1f",
                        min_value=0,
                        max_value=4
                    )
                }
            )
        else:
            st.success("✅ Nenhuma divergência crítica encontrada (Diferença < 2.0).")

# ==========================================================
# RODAPÉ
# ==========================================================
st.markdown("---")
c1, c2 = st.columns([1, 3])
with c1:
    st.caption("🚀 **Analytics de Atendimento v2.0**")
with c2:
    st.caption(f"Última atualização: {df['Data'].max().strftime('%d/%m/%Y %H:%M')}")