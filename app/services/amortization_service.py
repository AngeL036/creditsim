#
#
#
def calcular_tabla_amortizacion(
        monto:float,
        tasa_anual:float,
        plazo_meses: int
):
    tabla_amortizacion = []
    tasa_mensual = (tasa_anual / 100) / 12

    cuota_fija = monto * ((tasa_mensual) / (1 - (1 + tasa_mensual)**(-plazo_meses)))
    
    capital_pendiente = monto
    capital_acumulado = 0

    for periodo in  range (1,plazo_meses +1):
        interes = capital_pendiente * tasa_mensual
        amortizacion =  cuota_fija - interes
        capital_acumulado  += amortizacion
        capital_pendiente -= amortizacion
        tabla_amortizacion.append({
            "periodo": periodo,
            "cuota": round(cuota_fija, 2),
            "interes": round(interes, 2),
            "amortizacion": round(amortizacion, 2),
            "capital_acumulado": round(capital_acumulado, 2),
            "capital_pendiente": round(capital_pendiente, 2)

        })

        
    
     
    
    
    return tabla_amortizacion

