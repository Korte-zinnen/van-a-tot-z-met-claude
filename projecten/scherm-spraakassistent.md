# 🎙️ Klein scherm als spraakassistent

🟡 **Hij staat erop en zit in Home Assistant.** Praten is nog niet goed getest.

## Wat doet het?

Een klein aanraakscherm wordt een microfoon voor Home Assistant.

## Wat heb je nodig?

- Een **Freenove FNK0104** met ESP32-S3
- Home Assistant
- Het project [cyd-voice](https://github.com/ragio579/cyd-voice)

## Wat we deden

1. Het project gedownload.
2. Wifi en sleutels ingevuld in een apart bestand.
3. De firmware gemaakt met **ESPHome**.
4. Het scherm geflasht.
5. Het scherm toegevoegd in Home Assistant.

## 🔧 Probleem en oplossing

De code werkte niet met de nieuwe ESPHome.
Bij een keuzelijst moest `.state` worden vervangen door `.current_option().str()`.

## ⏳ Dit moet nog

- Praten testen
- Italiaanse teksten vertalen naar het Nederlands

## ⚠️ Op eigen risico

Gaat er iets kapot, lukt iets niet of loopt iets vast? Dan ben ik **niet verantwoordelijk**. Je doet dit **helemaal op eigen risico**.
