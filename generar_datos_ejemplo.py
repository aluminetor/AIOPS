"""
Genera un Excel de ejemplo con incidentes/tareas, simulando datos reales
que podrías encontrar en un contexto como el de Summa (gestión de incidentes,
seguimiento de tareas). Esto es SOLO para tener con qué probar el script
de automatización — en un caso real, este archivo ya existiría.
"""
import pandas as pd
import random
from datetime import datetime, timedelta

random.seed(42)

categorias = ["Nómina", "Compras", "SharePoint", "Reportes Power BI", "Accesos TI"]
prioridades = ["Alta", "Media", "Baja"]
estados = ["Abierto", "En proceso", "Cerrado"]

filas = []
for i in range(1, 51):
    fecha = datetime(2026, 8, 1) + timedelta(days=random.randint(0, 45))
    filas.append({
        "ID": f"INC-{1000 + i}",
        "Categoria": random.choice(categorias),
        "Prioridad": random.choice(prioridades),
        "Estado": random.choice(estados),
        "Fecha_reporte": fecha.strftime("%Y-%m-%d"),
        "Dias_abierto": random.randint(0, 20),
    })

df = pd.DataFrame(filas)
df.to_excel("incidentes.xlsx", index=False)
print("Archivo de ejemplo creado: incidentes.xlsx")
print(df.head())