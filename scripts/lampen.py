"""Laat al je lampen en schakelaars zien. Verandert niets."""
from ha import HA

ha = HA()
instelling = {e["entity_id"] for e in ha("config/entity_registry/list") if e["entity_category"]}
for ding in sorted(ha("get_states"), key=lambda d: d["entity_id"]):
    code = ding["entity_id"]
    if code.startswith(("light.", "switch.")) and code not in instelling:
        print(f'{ding["attributes"].get("friendly_name", code)}: {ding["state"]}')
