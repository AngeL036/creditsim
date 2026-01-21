from pydantic import BaseModel, Field
from typing import List


class SimulationRequets(BaseModel):
    monto:float = Field(..., gt=0, description="Monto mayor a 0")
    tasa_anual:float = Field(..., gt=0, description="Tasa anual mayor a 0")
    plazo_meses:int = Field(..., gt=0, description="meses mayor a 0")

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