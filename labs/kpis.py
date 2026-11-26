"""KPIs con SQLite y datos de ejemplo: sin dependencia de Excel."""
import sqlite3
import csv
from pathlib import Path

def calculate():
    with sqlite3.connect(":memory:") as db:
        db.execute("CREATE TABLE tickets (site TEXT, resolution_min REAL, downtime_min REAL)")
        db.executemany("INSERT INTO tickets VALUES (?, ?, ?)", [
            ("A", 30, 10), ("A", 60, 20), ("B", 15, 0), ("B", None, 0)])
        # Ventana de 24 h por sede; intervalos de caída no solapados en esta simulación.
        return db.execute("""SELECT site, COUNT(*), AVG(resolution_min),
            SUM(CASE WHEN resolution_min IS NULL THEN 1 ELSE 0 END),
            100.0 * (1440 - SUM(downtime_min)) / 1440
            FROM tickets GROUP BY site ORDER BY site""").fetchall()

if __name__ == "__main__":
    path = Path("output/kpis.csv")
    path.parent.mkdir(exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["site", "tickets", "mttr_min", "backlog", "availability_pct"])
        writer.writerows(calculate())
    print(path)
