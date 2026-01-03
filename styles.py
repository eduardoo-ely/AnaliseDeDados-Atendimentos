import streamlit as st

def aplicar_estilos():
    """Aplica CSS customizado para tema escuro"""
    st.markdown("""
    <style>
        .stApp {
            background-color: #0E1117;
            color: #FAFAFA;
        }
        [data-testid="stMetric"] {
            background-color: #262730;
            border: 1px solid #41444C;
            padding: 15px;
            border-radius: 10px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.3);
        }
        [data-testid="stMetricLabel"] {
            color: #97A3B6;
            font-size: 14px;
        }
        [data-testid="stMetricValue"] {
            color: #FFFFFF;
            font-weight: 700;
        }
        .stTabs [data-baseweb="tab-list"] {
            gap: 10px;
            background-color: transparent;
        }
        .stTabs [data-baseweb="tab"] {
            height: 45px;
            white-space: pre-wrap;
            background-color: #1E1E1E;
            border-radius: 5px;
            color: #B0B0B0;
            border: 1px solid #333;
            padding: 0 20px;
        }
        .stTabs [aria-selected="true"] {
            background-color: #FF4B4B;
            color: white;
            border: 1px solid #FF4B4B;
        }
        [data-testid="stDataFrame"] {
            background-color: #262730;
        }
    </style>
    """, unsafe_allow_html=True)