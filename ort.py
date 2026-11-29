"""Ortseinstellungen: Welcher Ort gerade bearbeitet wird, bestimmt die Umgebungsvariable ORT
(Standard: windberg). Alles Ortsspezifische steht in orte.json, der Code ist für alle Orte gleich.
Jeder Ort hat eigenen Kanal, eigenen Speicher und eigene Nachträge – Meldungen werden nie
zwischen Orten geteilt."""
import json
import os

ORT_ID = os.environ.get("ORT", "windberg").strip() or "windberg"
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "orte.json"), encoding="utf-8") as f:
    ALLE_ORTE = json.load(f)
ORT = ALLE_ORTE[ORT_ID]
ORT_NAME = ORT["name"]


def kanal():
    """ntfy-Kanal des Orts aus dem GitHub-Secret. Fehlt er bei einem neuen Ort, wird der Ort
    übersprungen, ohne die anderen Orte zu stören."""
    topic = os.environ.get(ORT["topic_secret"], "").strip()
    if not topic:
        if ORT_ID == "windberg":
            raise SystemExit(f"Fehler: Das Secret {ORT['topic_secret']} ist nicht gesetzt.")
        print(f"{ORT_NAME}: Secret {ORT['topic_secret']} noch nicht gesetzt – Ort übersprungen.")
        raise SystemExit(0)
    return topic
