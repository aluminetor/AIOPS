"""
AUTOMATIZACIÓN DE REPORTE DE INCIDENTES

Este script simula una tarea repetitiva y manual que suele hacerse en
equipos de gestión de procesos: revisar un Excel con incidentes/tareas,
filtrar los que necesitan atención (abiertos, alta prioridad) y generar
un resumen ejecutivo automáticamente, en vez de hacerlo a mano cada vez.

Flujo:
1. Leer el Excel de incidentes.
2. Filtrar los que están "Abiertos" o "En proceso" (los que aún requieren acción).
3. Calcular indicadores: totales por categoría, por prioridad, y promedio
   de días abierto.
4. Marcar como "urgente" los que llevan más de 10 días abiertos.
5. Exportar todo a un nuevo Excel con una hoja de detalle y una hoja de resumen.
"""

import pandas as pd

# 1. Leer el archivo original
archivo_entrada = "incidentes.xlsx"
df = pd.read_excel(archivo_entrada)

# 2. Filtrar solo los incidentes que aún no están cerrados
df_pendientes = df[df["Estado"].isin(["Abierto", "En proceso"])].copy()

# 3. Marcar los urgentes (regla de negocio simple: más de 10 días abierto)
df_pendientes["Urgente"] = df_pendientes["Dias_abierto"] > 10

# 4. Calcular indicadores de gestión (esto es lo que iría en un dashboard)
resumen_categoria = (
    df_pendientes.groupby("Categoria")
    .agg(Total_pendientes=("ID", "count"), Promedio_dias=("Dias_abierto", "mean"))
    .round(1)
    .reset_index()
    .sort_values("Total_pendientes", ascending=False)
)

resumen_prioridad = (
    df_pendientes.groupby("Prioridad")["ID"]
    .count()
    .reset_index()
    .rename(columns={"ID": "Total"})
)

total_urgentes = int(df_pendientes["Urgente"].sum())

# 5. Exportar todo a un Excel con varias hojas
archivo_salida = "reporte_incidentes_resumen.xlsx"
with pd.ExcelWriter(archivo_salida, engine="openpyxl") as writer:
    df_pendientes.sort_values("Dias_abierto", ascending=False).to_excel(
        writer, sheet_name="Detalle_pendientes", index=False
    )
    resumen_categoria.to_excel(writer, sheet_name="Resumen_categoria", index=False)
    resumen_prioridad.to_excel(writer, sheet_name="Resumen_prioridad", index=False)

# 6. Mostrar un mini-reporte en consola (lo que verías al correr el script)
print("=" * 50)
print("REPORTE AUTOMÁTICO DE INCIDENTES")
print("=" * 50)
print(f"Total incidentes pendientes: {len(df_pendientes)}")
print(f"Incidentes urgentes (+10 días): {total_urgentes}")
print("\nPendientes por categoría:")
print(resumen_categoria.to_string(index=False))
print("\nPendientes por prioridad:")
print(resumen_prioridad.to_string(index=False))
print(f"\nReporte completo guardado en: {archivo_salida}")
