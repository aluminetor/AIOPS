"""Genera telemetría ficticia reproducible; no consulta redes reales."""
import csv
import random
from pathlib import Path
from datetime import datetime, timedelta

FEATURES = ["latency_ms", "loss_pct", "jitter_ms", "bandwidth_mbps"]

def generate():
    rng = random.Random(42)
    for i in range(672):
        abnormal = 500 <= i < 510 or 600 <= i < 607
        yield {"timestamp": (datetime(2026, 1, 1) + timedelta(minutes=15*i)).isoformat(),
               "latency_ms": round(max(0, rng.gauss(30, 4) + (25 if abnormal else 0)), 2),
               "loss_pct": round(max(0, rng.gauss(.1, .05) + (5 if abnormal else 0)), 2),
               "jitter_ms": round(max(0, rng.gauss(3, .6) + (18 if abnormal else 0)), 2),
               "bandwidth_mbps": round(max(0, rng.gauss(120, 15)), 2),
               "injected_anomaly": int(abnormal)}

def export():
    path = Path("output/telemetry.csv")
    path.parent.mkdir(exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["timestamp", *FEATURES, "injected_anomaly"])
        writer.writeheader()
        writer.writerows(generate())
    return path

if __name__ == "__main__":
    print(export())
