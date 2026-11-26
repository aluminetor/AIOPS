"""Triage local: reglas transparentes como línea base para un futuro LLM."""
import json

def classify(description):
    text = description.casefold()
    if "sin internet" in text or "caída total" in text:
        return {"category": "WAN", "priority": "P1"}
    if "latencia" in text or "pérdida" in text:
        return {"category": "Degradación", "priority": "P2"}
    if "wifi" in text:
        return {"category": "WiFi", "priority": "P3"}
    return {"category": "Revisión manual", "priority": "P3"}

if __name__ == "__main__":
    for description in ["Sede ficticia sin internet", "Alta latencia", "Problema wifi", "Aplicación lenta"]:
        print(json.dumps({"description": description, **classify(description)}, ensure_ascii=False))
