from app.services.amortization_service import calcular_tabla_amortizacion


periodos = calcular_tabla_amortizacion(
    monto=5000,
    tasa_anual=12,
    plazo_meses=24,
)

for periodo in periodos:
    print(periodo)