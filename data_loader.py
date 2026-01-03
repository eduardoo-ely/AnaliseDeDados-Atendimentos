import pandas as pd
import streamlit as st
import glob
from typing import Optional
from config import Config


class DataLoader:
    """Responsável por carregar e processar dados"""

    def __init__(self, config: Config):
        self.config = config

    @staticmethod
    @st.cache_data
    def carregar_dados(pasta: str = "dados") -> pd.DataFrame:
        """Carrega e processa todos os CSVs da pasta"""
        arquivos = glob.glob(f"{pasta}/*.csv")

        if not arquivos:
            st.error(f"⚠️ Nenhum arquivo CSV encontrado na pasta '{pasta}/'.")
            st.stop()

        dataframes = []

        for arquivo in arquivos:
            try:
                df = pd.read_csv(arquivo)
                df_processado = DataLoader._processar_arquivo(df)
                if df_processado is not None:
                    dataframes.append(df_processado)
            except Exception as e:
                st.warning(f"Erro ao ler {arquivo}: {e}")

        if not dataframes:
            st.error("❌ Não foi possível carregar dados válidos.")
            st.stop()

        df_total = pd.concat(dataframes, ignore_index=True)
        return DataLoader._enriquecer_dados(df_total)

    @staticmethod
    def _processar_arquivo(df: pd.DataFrame) -> Optional[pd.DataFrame]:
        """Processa um arquivo individual"""
        colunas_usar = [
            'customerName', 'lastAttendant', 'protocol',
            'customerServiceReason', 'lastDepartment', 'status',
            'openedAt', 'finishedAt',
            'evaluations[0].likert.rating', 'evaluations[1].likert.rating',
            'evaluations[0].ai.rating', 'evaluations[1].ai.rating'
        ]

        colunas_disponiveis = [c for c in colunas_usar if c in df.columns]
        if not colunas_disponiveis:
            return None

        df_subset = df[colunas_disponiveis].copy()

        rename_map = {
            'customerName': 'Cliente',
            'lastAttendant': 'Atendente',
            'protocol': 'Protocolo',
            'customerServiceReason': 'Motivo',
            'lastDepartment': 'Departamento',
            'status': 'Status',
            'openedAt': 'Data',
            'finishedAt': 'DataFim',
            'evaluations[0].likert.rating': 'AvaliacaoLikert1',
            'evaluations[1].likert.rating': 'AvaliacaoLikert2',
            'evaluations[0].ai.rating': 'AvaliacaoAI1',
            'evaluations[1].ai.rating': 'AvaliacaoAI2'
        }

        return df_subset.rename(columns=rename_map)

    @staticmethod
    def _enriquecer_dados(df: pd.DataFrame) -> pd.DataFrame:
        """Adiciona colunas calculadas e processamento final"""
        colunas_essenciais = [
            "Cliente", "Atendente", "Protocolo",
            "Motivo", "Departamento", "Status", "Data"
        ]
        for col in colunas_essenciais:
            if col not in df.columns:
                df[col] = None

        df["Data"] = pd.to_datetime(df["Data"], errors="coerce")
        df = df.dropna(subset=["Data"])

        df = DataLoader._consolidar_avaliacoes(df)

        df["Motivo_Valido"] = ~(
                df["Motivo"].isna() |
                df["Motivo"].str.lower().str.contains("transf", na=False)
        )

        df["Dia"] = df["Data"].dt.date
        df["Dia_Semana"] = df["Data"].dt.day_name()

        config_temp = Config()
        df["Dia_Semana"] = df["Dia_Semana"].map(config_temp.DIAS_SEMANA)

        return df

    @staticmethod
    def _consolidar_avaliacoes(df: pd.DataFrame) -> pd.DataFrame:
        """Consolida avaliações de cliente e IA"""
        df["AvaliacaoCliente"] = df.get("AvaliacaoLikert1", pd.Series(dtype=float))
        if "AvaliacaoLikert2" in df.columns:
            df["AvaliacaoCliente"] = df["AvaliacaoCliente"].fillna(df["AvaliacaoLikert2"])
        df["AvaliacaoCliente"] = pd.to_numeric(df["AvaliacaoCliente"], errors="coerce")

        df["AvaliacaoIA"] = df.get("AvaliacaoAI1", pd.Series(dtype=float))
        if "AvaliacaoAI2" in df.columns:
            df["AvaliacaoIA"] = df["AvaliacaoIA"].fillna(df["AvaliacaoAI2"])
        df["AvaliacaoIA"] = pd.to_numeric(df["AvaliacaoIA"], errors="coerce")

        return df