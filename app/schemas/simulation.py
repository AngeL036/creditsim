from pydantic import BaseModel, Field
from typing import List


class SimulationRequets(BaseModel):
    monto:float 
    tasa_anual:float
    plazo_meses:int 

class AmortizationRow(BaseModel):
    periodo:int
    cuota:float
    interes:float
    amortizacion:float
    capital_acumulado:float
    capital_pendiente:float

class SimulationResponse(BaseModel):
    simulation_id: int
    monto: float
    tasa_anual: float
    plazo_meses: int
    tabla: List[AmortizationRow]