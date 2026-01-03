# 📊 Analytics de Atendimento

Dashboard interativo para análise de dados de atendimento ao cliente com visualizações em tempo real, comparativo de avaliações (Cliente vs IA) e métricas de performance da equipe.

![Python](https://img.shields.io/badge/python-3.10+-blue.svg)
![Streamlit](https://img.shields.io/badge/streamlit-1.28+-red.svg)

## ✨ Features

- 📈 **Visão Geral**: Evolução temporal de atendimentos
- 👥 **Análise de Clientes**: Identificação de promotores e detratores
- 🎧 **Qualidade da Equipe**: Ranking de performance dos atendentes
- 📊 **Comparativo**: Análise Cliente vs Inteligência Artificial
- 🔍 **Filtros Avançados**: Por período, cliente e atendente
- 🌙 **Dark Mode**: Interface moderna e agradável

## 🚀 Instalação

### Pré-requisitos

- Python 3.10+
- pip

### Passos

1. Clone o repositório:
```bash
git clone https://github.com/seu-usuario/analytics-atendimento.git
cd analytics-atendimento
```

2. Crie um ambiente virtual:
```bash
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
# ou
.venv\Scripts\activate  # Windows
```

3. Instale as dependências:
```bash
pip install -r requirements.txt
```

4. Prepare seus dados:
```bash
# Coloque seus arquivos CSV na pasta dados/
# Formato esperado: veja exemplo.csv
```

5. Execute o dashboard:
```bash
streamlit run dashboard.py
```

## 📁 Estrutura do Projeto

```
analytics-atendimento/
├── dashboard.py          # Arquivo principal
├── config.py            # Configurações
├── styles.py            # Estilos CSS
├── data_loader.py       # Carregamento de dados
├── metrics.py           # Cálculo de métricas
├── visualizations.py    # Gráficos Plotly
├── utils.py             # Funções auxiliares
├── dados/              # Pasta com CSVs (não versionado)
│   └── exemplo.csv     # Arquivo de exemplo
├── .gitignore
└── README.md
```

## 📊 Formato dos Dados

Os arquivos CSV devem conter as seguintes colunas:

| Coluna | Descrição | Obrigatório |
|--------|-----------|-------------|
| `customerName` | Nome do cliente | ✅ |
| `lastAttendant` | Atendente responsável | ✅ |
| `protocol` | Número do protocolo | ✅ |
| `customerServiceReason` | Motivo do atendimento | ✅ |
| `lastDepartment` | Departamento | ❌ |
| `status` | Status do chamado | ❌ |
| `openedAt` | Data/hora de abertura | ✅ |
| `finishedAt` | Data/hora de fechamento | ❌ |
| `evaluations[0].likert.rating` | Avaliação do cliente (1-5) | ❌ |
| `evaluations[0].ai.rating` | Avaliação da IA (1-5) | ❌ |

## ⚙️ Configuração


### Personalizar Cores

```python
COLOR_PRIMARY: str = "#FF4B4B"
COLOR_SECONDARY: str = "#00E5FF"
COLOR_SUCCESS: str = "#00FF88"
```

## 📧 Contato

Criado e efetuado por **Eduardo de Paula**

**EMAIL: Eduardooelly@gmail.com**
