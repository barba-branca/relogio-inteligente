from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, field_validator
from datetime import datetime
from typing import Union
import sys

# Initialize FastAPI app
app = FastAPI(
    title="Kamila Epilepsy Monitoring API",
    description="API for monitoring and analyzing vital signs for epilepsy detection.",
    version="1.0.0"
)

# Pydantic Model for Input Data
class SinalMonitoramento(BaseModel):
    bpm: int = Field(..., gt=0, description="Beats per minute")
    movimento_nivel: int = Field(..., ge=0, le=10, description="Movement level (0-10)")
    timestamp: datetime = Field(..., description="Timestamp of the reading")
    usuario_id: Union[int, str] = Field(..., description="User ID")

    class Config:
        json_schema_extra = {
            "example": {
                "bpm": 125,
                "movimento_nivel": 1,
                "timestamp": "2023-10-27T10:00:00",
                "usuario_id": 123
            }
        }

# Response Model
class AnaliseResponse(BaseModel):
    status: str
    message: str

def print_alert(message: str):
    """Prints a visually highlighted alert to the console."""
    RED_bg = "\033[41m"
    WHITE_fg = "\033[97m"
    BOLD = "\033[1m"
    RESET = "\033[0m"

    formatted_msg = f"\n{RED_bg}{WHITE_fg}{BOLD} ⚠️  ALERTA: {message} ⚠️  {RESET}\n"
    sys.stdout.write(formatted_msg)
    sys.stdout.flush()

@app.post("/analisar_sinais", response_model=AnaliseResponse)
async def analisar_sinais(sinal: SinalMonitoramento):
    """
    Analyzes the received monitoring signals.

    Logic:
    - CRITICAL: bpm > 120 AND movimento_nivel < 2 -> "PERIGO"
    - EXERCISE: bpm > 120 AND movimento_nivel >= 2 -> "OK"
    - NORMAL: Everything else -> "NORMAL"
    """

    bpm = sinal.bpm
    movimento = sinal.movimento_nivel

    # CASE 1 (CRÍTICO)
    if bpm > 120 and movimento < 2:
        alert_msg = f"PERIGO DETECTADO! Usuário {sinal.usuario_id} com BPM {bpm} e Movimento {movimento}."
        print_alert(alert_msg)
        return AnaliseResponse(status="PERIGO", message="Atenção: Possível crise detectada.")

    # CASE 2 (EXERCÍCIO)
    elif bpm > 120 and movimento >= 2:
        return AnaliseResponse(status="OK", message="Atividade física detectada.")

    # CASE 3 (NORMAL)
    else:
        return AnaliseResponse(status="NORMAL", message="Sinais vitais normais.")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
