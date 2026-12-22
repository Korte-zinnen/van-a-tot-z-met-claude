#!/bin/bash
# Vraagt je sleutel in een venster, test hem en bewaart hem alleen voor jou.
umask 077
HOST="${HA_HOST:-homeassistant.local:8123}"
MAP="$HOME/.config/echo-assistent"
mkdir -p "$MAP"
TEKST="Plak hier de sleutel uit Home Assistant.
Klik daarna op OK."
while true; do
  SLEUTEL=$(zenity --entry --hide-text --width=420 --title="Sleutel Home Assistant" --text="$TEKST") || exit 1
  SLEUTEL=$(printf %s "$SLEUTEL" | tr -d '[:space:]')
  CODE=$(printf 'header = "Authorization: Bearer %s"\n' "$SLEUTEL" |
    curl -s -m 10 -K - -o /dev/null -w '%{http_code}' "http://$HOST/api/")
  if [ "$CODE" = 200 ]; then
    printf %s "$SLEUTEL" > "$MAP/ha_token"
    zenity --info --text="Gelukt!"
    exit 0
  fi
  TEKST="Die sleutel werkt niet (code $CODE). Probeer het nog een keer."
done
