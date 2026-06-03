from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI(title="API Pagos Recolectores de Café")

# Definir la estructura de los datos de entrada esperados
class RecolectorEntrada(BaseModel):
    nombre: str
    kilos_diarios: List[float]

@app.post("/liquidar-pago")
def calcular_liquidacion(datos: RecolectorEntrada):
    # 3. Lógica Interna: Ciclo para calcular el total de kilos
    total_kilos = 0
    for kilos in datos.kilos_diarios:
        total_kilos += kilos
        
    # Calcular el pago base ($600 COP por kilo)
    pago_base = total_kilos * 600
    
    # Condicionales para las bonificaciones
    bono = 0
    if total_kilos > 150:
        bono = 50000
    elif total_kilos > 100:
        bono = 20000
        
    pago_neto_total = pago_base + bono
    
    # 4. Salida Esperada
    return {
        "nombre": datos.nombre,
        "total_kilos": total_kilos,
        "pago_base": pago_base,
        "valor_bono_ganado": bono,
        "pago_neto_total": pago_neto_total
    }