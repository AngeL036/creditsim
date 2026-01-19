from fastapi import APIRouter, Depends, BackgroundTasks, HTTPException
from sqlalchemy.orm import Session

from app.dependencies import get_db
from app.schemas.simulation import SimulationRequets, SimulationResponse
from app.services.amortization_service import calcular_tabla_amortizacion
from app.services.scoring import mock
from app.models.simulation import Simulation

router = APIRouter(prefix="/simulate", tags=["simulation"])

@router.post("",response_model=SimulationResponse)
def create_simulation(
    data:SimulationRequets,
    background_tasks: BackgroundTasks,
    db:Session = Depends(get_db)
    ):

    ##validaciones 
    if data.monto <=0:
        print("El monto debe ser mayor  a 0")
        raise HTTPException(status_code=400, detail="El monto debe ser mayor  a 0")
    if data.tasa_anual <= 0:
        print("La tasa tiene que ser mayor  a 0")
        raise HTTPException(status_code=400, detail="La tasa tiene que ser mayor  a 0")
    if data.plazo_meses <= 0:
        print("El plazo debe ser mayor a 0")
        raise HTTPException(status_code=400, detail="El plazo debe ser mayor a 0")
    
    amortization_table = calcular_tabla_amortizacion(
        monto=data.monto,
        tasa_anual=data.tasa_anual,
        plazo_meses=data.plazo_meses
    )
    
    simulation = Simulation(
        monto=data.monto,
        tasa_anual=data.tasa_anual,
        plazo_meses=data.plazo_meses,
    )

    db.add(simulation)
    db.commit()
    db.refresh(simulation)

    background_tasks.add_task(mock, simulation.id)


    return {
        "simulation_id": simulation.id,
        "monto": data.monto,
        "tasa_anual": data.tasa_anual,
        "plazo_meses": data.plazo_meses,
        "tabla": amortization_table
    }