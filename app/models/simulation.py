from sqlalchemy import Column, Integer, Float, DateTime, JSON
from app.database import Base
from datetime import datetime, timezone

class Simulation(Base):
    __tablename__ = "simulations"

    id = Column(Integer, primary_key= True, index= True)
    monto = Column(Float, nullable=False)
    tasa_anual = Column(Float,nullable=False)
    plazo_meses = Column(Integer, nullable=False)
    create_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
)