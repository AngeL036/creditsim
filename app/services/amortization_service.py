#
#
#
def calcular_tabla_amortizacion(
        monto:float,
        tasa_anual:float,
        plazo_meses: int
):
    tasa_mensual = tasa_anual / 12 /100
    pago = monto * (
        tasa_anual * (1 + tasa_mensual) ** plazo_meses
    ) / (( 1 + tasa_mensual) ** plazo_meses -1)

    saldo = monto
    tabla = []

    for mes in range(1, plazo_meses  + 1):
        interes = saldo * tasa_mensual
        amortizacion = pago - interes
        saldo -= amortizacion

        tabla.append({
            "mes": mes,
            "pago": round(pago, 2),
            "interes": round(interes, 2),
            "amortizacion": round(amortizacion, 2),
            "saldo": round(max(saldo, 0), 2)
        })
    
    return tabla