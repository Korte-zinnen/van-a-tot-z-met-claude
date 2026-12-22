# 🧰 Scripts

Deze hulpjes werken op Linux. Ze praten alleen met je eigen Home Assistant.

## 👉 Eén keer klaarzetten

1. Open een **terminal** in deze map.
2. Typ dit en druk op **Enter**:

```
sudo apt install python3-websocket zenity curl
```

3. Vul het adres van jouw Home Assistant in:

```
export HA_HOST=homeassistant.local:8123
```

4. Maak in Home Assistant een sleutel. Klik op **je naam**, dan op **Beveiliging**. Kies onderaan **Token aanmaken**.
5. Start het venster en plak je sleutel:

```
./vraag_sleutel.sh
```

## Wat doet elk script?

- **lampen.py**: laat je lampen en schakelaars zien. Verandert niets.
- **luister.py**: laat zien wat je speaker verstaat.

Zo start je er een:

```
python3 lampen.py
```

## 🔑 Waar staat mijn sleutel?

In `~/.config/echo-assistent/ha_token`. Dat is **buiten** deze map.
Zo komt hij niet per ongeluk op GitHub.

## ⚠️ Op eigen risico

Gaat er iets kapot, lukt iets niet of loopt iets vast? Dan ben ik **niet verantwoordelijk**. Je doet dit **helemaal op eigen risico**.
