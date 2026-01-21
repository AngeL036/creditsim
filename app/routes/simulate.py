from fastapi import APIRouter, Depends, BackgroundTasks, HTTPException
from sqlalchemy.orm import Session

from app.dependencies import get_db
from app.schemas.simulation import SimulationRequets, SimulationResponse
from app.services.amortization_service import calcular_tabla_amortizacion
from app.services.scoring import mock
from app.models.simulation import Simulation

from fastapi.responses import StreamingResponse
import pandas as pd
from io import BytesIO

router = APIRouter(prefix="/simulate", tags=["simulation"])

@router.post("",response_model=SimulationResponse)
def create_simulation(
    data:SimulationRequets,
    background_tasks: BackgroundTasks,
    db:Session = Depends(get_db)
    ):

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
@router.get("/{id}/excel")
def dowload_excel(id:int,db: Session = Depends(get_db)):
    simulation = db.get(Simulation,id)

    if not simulation:
        raise HTTPException(status_code=404, detail="No encontrada")
    
    amortization_table = calcular_tabla_amortizacion(
        monto=simulation.monto,
        tasa_anual=simulation.tasa_anual,
        plazo_meses=simulation.plazo_meses
    )
    df = pd.DataFrame(amortization_table)

    output = BytesIO()
    df.to_excel(output, index= False,engine="openpyxl")
    output.seek(0)

    return StreamingResponse(
        output,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={
            "Content-Disposition": f"attachment; filename=simulacion_{id}.xlsx"
        }
    )
