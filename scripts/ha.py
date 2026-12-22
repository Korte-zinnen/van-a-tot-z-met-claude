"""Kleine hulp om met Home Assistant te praten.
De sleutel staat in een los bestand en komt nooit in beeld."""
import json
import os
import pathlib
import websocket  # sudo apt install python3-websocket

HOST = os.environ.get("HA_HOST", "homeassistant.local:8123")
SLEUTEL = pathlib.Path.home() / ".config/echo-assistent/ha_token"


class HA:
    def __init__(self):
        self.nummer = 0
        self.ws = websocket.create_connection(f"ws://{HOST}/api/websocket", timeout=60)
        self.ws.recv()
        self.ws.send(json.dumps({"type": "auth", "access_token": SLEUTEL.read_text().strip()}))
        if json.loads(self.ws.recv())["type"] != "auth_ok":
            raise SystemExit("Inloggen mislukt. Klopt de sleutel?")

    def __call__(self, soort, **gegevens):
        self.nummer += 1
        self.ws.send(json.dumps({"id": self.nummer, "type": soort, **gegevens}))
        while True:
            antwoord = json.loads(self.ws.recv())
            if antwoord.get("id") == self.nummer and antwoord["type"] == "result":
                if antwoord["success"]:
                    return antwoord["result"]
                raise RuntimeError(antwoord["error"])
