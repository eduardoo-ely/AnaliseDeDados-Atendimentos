from dataclasses import dataclass, field
from typing import List, Dict


@dataclass
class Config:
    PAGE_TITLE: str = "Analytics de Atendimento"
    PAGE_ICON: str = "📊"
    LAYOUT: str = "wide"

    COLOR_PRIMARY: str = "#FF4B4B"
    COLOR_SECONDARY: str = "#00E5FF"
    COLOR_SUCCESS: str = "#00FF88"
    COLOR_WARNING: str = "#FFD700"
    COLOR_DANGER: str = "#FF4444"
    COLOR_ACCENT: str = "#AA00FF"

    DIAS_SEMANA: Dict[str, str] = field(default_factory=lambda: {
        "Monday": "Segunda", "Tuesday": "Terça", "Wednesday": "Quarta",
        "Thursday": "Quinta", "Friday": "Sexta", "Saturday": "Sábado", "Sunday": "Domingo"
    })

    ORDEM_DIAS: List[str] = field(default_factory=lambda: [
        "Segunda", "Terça", "Quarta", "Quinta", "Sexta", "Sábado", "Domingo"
    ])