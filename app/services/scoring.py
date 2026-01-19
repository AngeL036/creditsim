import random
import time
import logging

logger = logging.getLogger(__name__)

def mock(simulation_id:int):
    try:

        delay = random.randint(1,3)
        time.sleep(delay)
        if random.random() < 0.1:
            logger.error(f"Auditoria fallida para simulacion {simulation_id}")
            raise Exception("Fallo en auditoria de riesgo")
    except Exception as e:
        logger.error(f"Auditoria completada para simulacion {simulation_id}")