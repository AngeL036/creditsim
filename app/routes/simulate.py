from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.schemas.simulation import SimulationRequets,SimulationResponse
from app.services.amortization_service import calcular_tabla_amortizacion
from app.models.simulation import Simulation
from app.dependencies import get_db