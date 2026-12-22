# 🙂 Pratend AI-gezichtje

🟢 **Werkt.**

## Wat doet het?

Een klein scherm toont een gezichtje.
Je zegt "Hey Jarvis" en stelt een vraag.
Het gezichtje praat terug in het Nederlands.

## Wat heb je nodig?

- Een **Waveshare ESP32-C5 Touch LCD 2.8**
- Een **Raspberry Pi**
- Een gratis sleutel van [Groq](https://console.groq.com)

## Hoe werkt het?

1. 👂 Het scherm stuurt geluid naar de Pi.
2. 🔑 De Pi luistert naar het wekwoord.
3. ✍️ Groq maakt tekst van je stem.
4. 🧠 Een AI-model bij Groq bedenkt het antwoord.
5. 🔊 Piper op de Pi spreekt het uit.

Een antwoord duurde ongeveer **3,5 seconde**.

## 💡 Wat we leerden

- We begonnen met Mistral. Dat was niet meer gratis.
- De Pi viel soms weg van de wifi. **Wifi-slaapstand uitzetten** hielp.
- Het weer komt van [Open-Meteo](https://open-meteo.com). Daar is geen sleutel voor nodig.

## 🕵️ Let op

Hier gaat je **stem** wel naar internet, naar Groq.

## ⚠️ Op eigen risico

Gaat er iets kapot, lukt iets niet of loopt iets vast? Dan ben ik **niet verantwoordelijk**. Je doet dit **helemaal op eigen risico**.
