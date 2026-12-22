"""Laat zien wat je speaker verstaat. Stoppen: druk op Ctrl en C."""
import time
from ha import HA

ha = HA()
assistent = ha("assist_pipeline/pipeline/list")["preferred_pipeline"]


def lijst():
    alles = ha("assist_pipeline/pipeline_debug/list", pipeline_id=assistent)["pipeline_runs"]
    return [r["pipeline_run_id"] for r in alles]


gezien = set(lijst())
print("Zeg nu iets tegen je speaker.")
try:
    while True:
        time.sleep(1)
        for run in lijst():
            if run in gezien:
                continue
            stappen = ha("assist_pipeline/pipeline_debug/get", pipeline_id=assistent, pipeline_run_id=run)["events"]
            soorten = {s["type"]: s.get("data") or {} for s in stappen}
            if not {"run-end", "error"} & set(soorten):
                continue
            gezien.add(run)
            tekst = (soorten.get("stt-end", {}).get("stt_output") or {}).get("text")
            uit = soorten.get("intent-end", {}).get("intent_output") or {}
            zin = uit.get("response", {}).get("speech", {}).get("plain", {}).get("speech")
            print("Gehoord: ", tekst or "niets")
            print("Antwoord:", zin or "geen")
except KeyboardInterrupt:
    print("Gestopt.")
