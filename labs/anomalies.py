"""Entrena con una ventana normal y evalúa una ventana posterior."""
import csv
from pathlib import Path
from sklearn.ensemble import IsolationForest
from labs.monitoring import generate, FEATURES

def analyze():
    rows = list(generate())
    features = [[row[key] for key in FEATURES] for row in rows]
    model = IsolationForest(random_state=42, contamination=0.03)
    model.fit(features[:400])
    predictions = model.predict(features[400:])
    scores = model.decision_function(features[400:])
    return [dict(row, detected=int(pred == -1), score=float(score))
            for row, pred, score in zip(rows[400:], predictions, scores)]

if __name__ == "__main__":
    rows = analyze()
    path = Path("output/anomalies.csv")
    path.parent.mkdir(exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    tp = sum(r["detected"] and r["injected_anomaly"] for r in rows)
    fp = sum(r["detected"] and not r["injected_anomaly"] for r in rows)
    fn = sum(not r["detected"] and r["injected_anomaly"] for r in rows)
    print(f"TP={tp}, FP={fp}, FN={fn}; resultados en {path}")
