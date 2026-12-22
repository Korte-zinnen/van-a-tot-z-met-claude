# 🕹️ Bruce met een joystick

🟡 **De firmware staat erop.** Nog niet alles is getest.

## Wat is het?

Een zelfgebouwd apparaatje met een klein scherm en een joystick.

## Wat heb je nodig?

- Een **ESP32-S3**-bordje
- Een **ST7789**-scherm van 1,54 inch
- Een kleine **joystick**

## 👉 Flashen lukte zo

1. Houd de knop **BOOT** ingedrukt.
2. Start het flashen op de computer.
3. Laat **BOOT** na ongeveer 10 seconden los.

## 💡 Wat we leerden

- Controleer eerst je draden. Een scherm leek kapot, maar de draden zaten verkeerd.
- Het bouwen duurde de eerste keer ongeveer **23 minuten**.
- Geef het bouwen **lage voorrang**. Dan loopt je laptop niet vast.

```
nice -n 19 ionice -c3 pio run
```

## ⚠️ Op eigen risico

Gaat er iets kapot, lukt iets niet of loopt iets vast? Dan ben ik **niet verantwoordelijk**. Je doet dit **helemaal op eigen risico**.
