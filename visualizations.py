import plotly.express as px
import plotly.graph_objects as go
import pandas as pd


class Visualizations:
    """Cria visualizações do dashboard"""

    @staticmethod
    def criar_grafico_linha(df: pd.DataFrame, x: str, y: str,
                            cor: str = "#00E5FF") -> go.Figure:
        """Cria gráfico de linha"""
        fig = px.line(df, x=x, y=y, markers=True,
                      color_discrete_sequence=[cor])
        fig.update_layout(
            height=350,
            template="plotly_dark",
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)'
        )
        return fig

    @staticmethod
    def criar_grafico_barras(df: pd.DataFrame, x: str, y: str,
                             cor: str = "#AA00FF",
                             orientacao: str = 'v') -> go.Figure:
        """Cria gráfico de barras"""
        fig = px.bar(df, x=x, y=y, color_discrete_sequence=[cor],
                     orientation=orientacao)
        fig.update_layout(
            height=350,
            template="plotly_dark",
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)'
        )
        return fig

    @staticmethod
    def criar_grafico_barras_horizontal(df: pd.DataFrame, x: str, y: str,
                                        color_col: str = None) -> go.Figure:
        """Cria gráfico de barras horizontal com cores"""
        fig = px.bar(
            df, y=y, x=x, orientation='h', text=x,
            color=color_col if color_col else x,
            color_continuous_scale="Viridis"
        )
        fig.update_layout(
            yaxis={'categoryorder': 'total ascending'},
            height=400,
            template="plotly_dark",
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)'
        )
        return fig

    @staticmethod
    def criar_scatter(df: pd.DataFrame, x: str, y: str,
                      hover_data: list = None) -> go.Figure:
        """Cria gráfico de dispersão"""
        color_vals = (df[x] - df[y]).abs()

        fig = px.scatter(
            df, x=x, y=y,
            color=color_vals,
            color_continuous_scale="Viridis",
            hover_data=hover_data or []
        )

        # Linha de concordância perfeita
        fig.add_shape(
            type="line",
            x0=0, y0=0, x1=5, y1=5,
            line=dict(color="cyan", width=2, dash="dash")
        )

        fig.update_layout(
            height=500,
            template="plotly_dark",
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(20,20,30,0.5)'
        )
        return fig

    @staticmethod
    def criar_pizza(df: pd.DataFrame, values: str, names: str,
                    cores: list = None) -> go.Figure:
        """Cria gráfico de pizza"""
        fig = px.pie(
            df, values=values, names=names,
            color_discrete_sequence=cores or ["#00FF88", "#FFD700", "#FF4444"]
        )
        fig.update_layout(
            height=400,
            template="plotly_dark",
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            legend=dict(
                orientation="h",
                yanchor="bottom",
                y=1.02,
                xanchor="right",
                x=1
            )
        )
        return fig

    @staticmethod
    def criar_ranking_performance(df: pd.DataFrame,
                                  atendente_col: str,
                                  pct_negativo_col: str) -> go.Figure:
        """Cria gráfico de ranking de performance da equipe"""
        df_plot = df.copy()
        df_plot["Score Qualidade"] = 100 - df_plot[pct_negativo_col]
        df_plot = df_plot.sort_values("Score Qualidade", ascending=True)

        def get_color(pct):
            if pct <= 5:
                return "#00FF88"
            elif pct <= 15:
                return "#FFD700"
            return "#FF4444"

        df_plot["Cor"] = df_plot[pct_negativo_col].apply(get_color)

        fig = px.bar(
            df_plot,
            y=atendente_col,
            x="Score Qualidade",
            orientation='h',
            color="Cor",
            color_discrete_map="identity",
            text="Score Qualidade"
        )

        fig.update_traces(
            texttemplate='%{text:.1f}%',
            textposition='outside',
            textfont=dict(size=11, color='white'),
            marker=dict(line=dict(width=1, color='rgba(255,255,255,0.2)'))
        )

        fig.update_layout(
            height=max(400, len(df_plot) * 35),
            template="plotly_dark",
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(20,20,30,0.5)',
            xaxis_title="Score de Qualidade (%)",
            yaxis_title="",
            showlegend=False,
            xaxis=dict(range=[0, 105], gridcolor='rgba(255,255,255,0.1)'),
            yaxis=dict(tickfont=dict(size=12)),
            font=dict(size=12),
            margin=dict(l=150)
        )

        fig.add_vline(
            x=95,
            line_dash="dash",
            line_color="cyan",
            line_width=2,
            annotation_text="Meta 95%",
            annotation_position="top"
        )

        return fig