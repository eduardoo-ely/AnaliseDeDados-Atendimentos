import pandas as pd
from typing import List


class Utils:
    """Funções utilitárias"""

    @staticmethod
    def e_da_equipe(nome_atendente: str, sobrenomes: List[str]) -> bool:
        """Verifica se o atendente pertence à equipe"""
        if pd.isna(nome_atendente):
            return False
        nome_str = str(nome_atendente).lower()
        return any(sobrenome.lower() in nome_str for sobrenome in sobrenomes)

    @staticmethod
    def get_cor_performance(pct_negativo: float) -> str:
        """Retorna cor baseada na performance"""
        if pct_negativo <= 5:
            return "#00FF88"
        elif pct_negativo <= 15:
            return "#FFD700"
        return "#FF4444"

    @staticmethod
    def aplicar_filtros(df: pd.DataFrame,
                        data_range: tuple,
                        clientes: List[str],
                        atendentes: List[str]) -> pd.DataFrame:
        """Aplica filtros ao dataframe"""
        df_filtrado = df.copy()

        if isinstance(data_range, tuple) and len(data_range) == 2:
            start, end = data_range
            mask = (
                    (df_filtrado["Data"].dt.date >= start) &
                    (df_filtrado["Data"].dt.date <= end)
            )
            df_filtrado = df_filtrado[mask]

        if clientes:
            df_filtrado = df_filtrado[df_filtrado["Cliente"].isin(clientes)]

        if atendentes:
            df_filtrado = df_filtrado[df_filtrado["Atendente"].isin(atendentes)]

        return df_filtrado