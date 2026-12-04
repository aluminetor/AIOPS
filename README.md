# Laboratorio de Conectividad y AIOps

Proyecto personal de estudio de automatización, redes y observabilidad. No es un producto oficial ni contiene datos empresariales. Todos los escenarios son ficticios.

## Ruta de aprendizaje
1. Python, APIs REST y clasificación de tickets.
2. Azure VNet, redes y Datadog.
3. Detección de anomalías con Isolation Forest.
4. SQL, indicadores operativos y Power BI.

## Inicio
Se recomienda crear un entorno virtual con `python -m venv .venv` antes de instalar dependencias.
En Linux, activa el entorno con `source .venv/bin/activate`.
En PowerShell, activa el entorno con `.\.venv\Scripts\Activate.ps1`.
Para salir del entorno virtual, ejecuta `deactivate`.
Requiere Python 3.10 o superior; comprueba tu versión con `python --version`. Ejecuta los módulos desde la raíz del repositorio.
- `python -m labs.tickets` — triage de incidentes.
- `python -m labs.monitoring` — simulación de telemetría.
- `pip install -r requirements.txt` y `python -m labs.anomalies` — análisis ML.
- `python -m labs.kpis` — indicadores SQLite y exportación CSV.
- `python -m unittest discover -s tests` — pruebas básicas.

Consulta [la guía de prácticas](docs/roadmap.md). Los servicios cloud son opcionales; no se despliega infraestructura automáticamente.

Los archivos CSV generados se guardan en `output/`.
