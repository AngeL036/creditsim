from pydantic import BaseModel
from typing import List


class SimulationRequets(BaseModel):
    monto:float
    tasa_anual:float
    plazo_meses:int

class AmortizationRow(BaseModel):
    mes:int
    pago:int
    interes:float
    amortizacion:float
    saldo:float

class SimulationResponse(BaseModel):
    id: int
    tabla: List[AmortizationRow]