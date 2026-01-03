import pandas as pd
from typing import Dict, Any


class MetricsCalculator:
    """Calcula métricas do dashboard"""

    @staticmethod
    def calcular_metricas_gerais(df: pd.DataFrame,
                                 tipo_avaliacao: str) -> Dict[str, Any]:
        """Calcula métricas principais baseadas no tipo de avaliação"""
        total = len(df)

        metricas = {
            'total': total,
            'nota_media': None,
            'detratores': 0,
            'label_nota': '',
            'label_detracao': '',
            'top_motivo': 'N/A'
        }

        if not df["Motivo"].mode().empty:
            metricas['top_motivo'] = df["Motivo"].mode()[0]

        if tipo_avaliacao == "Cliente":
            metricas.update(
                MetricsCalculator._calcular_single(
                    df, "AvaliacaoCliente", "Cliente"
                )
            )
        elif tipo_avaliacao == "Inteligência Artificial":
            metricas.update(
                MetricsCalculator._calcular_single(
                    df, "AvaliacaoIA", "IA"
                )
            )
        else:  # Ambas
            metricas.update(
                MetricsCalculator._calcular_ambas(df)
            )

        return metricas

    @staticmethod
    def _calcular_single(df: pd.DataFrame,
                         col_avaliacao: str,
                         label: str) -> Dict[str, Any]:
        """Calcula métricas para um tipo de avaliação"""
        avaliacoes = df[col_avaliacao].dropna()

        nota_media = avaliacoes.mean() if len(avaliacoes) > 0 else None
        detratores = df[df[col_avaliacao] <= 1].shape[0]

        total = len(df)
        pct_detratores = (detratores / total * 100) if total > 0 else 0

        return {
            'nota_media': nota_media,
            'detratores': pct_detratores,
            'label_nota': f"⭐ Nota Média ({label})",
            'label_detracao': f"😡 Insatisfação ({label})"
        }

    @staticmethod
    def _calcular_ambas(df: pd.DataFrame) -> Dict[str, Any]:
        """Calcula métricas para ambos os tipos"""
        aval_cliente = df["AvaliacaoCliente"].dropna()
        aval_ia = df["AvaliacaoIA"].dropna()

        media_cliente = aval_cliente.mean() if len(aval_cliente) > 0 else None
        media_ia = aval_ia.mean() if len(aval_ia) > 0 else None

        if pd.notnull(media_cliente) and pd.notnull(media_ia):
            nota_media = f"C: {media_cliente:.1f} | IA: {media_ia:.1f}"
        else:
            nota_media = "-"

        det_cliente = df[df["AvaliacaoCliente"] <= 1].shape[0]
        det_ia = df[df["AvaliacaoIA"] <= 1].shape[0]
        detratores = f"C: {det_cliente} | IA: {det_ia}"

        return {
            'nota_media': nota_media,
            'detratores': detratores,
            'label_nota': "⭐ Notas Médias",
            'label_detracao': "😡 Insatisfações",
            'convergencia': abs(media_cliente - media_ia) if (
                    pd.notnull(media_cliente) and pd.notnull(media_ia)
            ) else None
        }