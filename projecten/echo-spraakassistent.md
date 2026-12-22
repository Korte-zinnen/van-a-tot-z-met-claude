# 🗣️ Echo Dot als Nederlandse spraakassistent

🟡 **Nog niet klaar.** Lampen, weer en vragen werken. Nieuws nog niet.

## Wat doet het?

Je zegt: "Hey Jarvis, doe lamp 1 uit."
De lamp gaat uit. De speaker praat terug in het Nederlands.

## Wat heb je nodig?

- Een **Echo Dot 5** waar [TECHO5](https://github.com/HuskerMinion/techo5-dot) al op staat
- Een **Raspberry Pi 5** met Home Assistant
- Slimme lampen of stekkers die al in Home Assistant zitten

De Echo zelf ombouwen staat hier **niet** in. Lees daarvoor de pagina van TECHO5.

## Hoe werkt het?

1. 👂 De Echo hoort het wekwoord.
2. ✍️ **Whisper** maakt tekst van je stem. Dat gebeurt thuis.
3. 💡 **Home Assistant** voert gewone opdrachten zelf uit.
4. 🧠 Snapt hij het niet? Dan helpt **Google Gemini**.
5. 🔊 **Piper** spreekt het antwoord uit. Dat gebeurt thuis.

## 👉 Stap voor stap

Knoppen kunnen bij jou iets anders heten.

### Stap 1: maak een back-up

1. Open **Home Assistant**.
2. Klik op **Instellingen**.
3. Klik op **Systeem**, en dan op **Back-ups**.
4. Maak een back-up.

### Stap 2: zet spraak op Nederlands

1. Installeer de apps **Whisper** en **Piper**.
2. Zet bij Whisper de taal op **nl**.
3. Laat het model op **auto** staan.
4. Klik op **Instellingen** en dan op **Spraakassistenten**.
5. Kies Nederlands, Whisper en een Nederlandse Piper-stem.

### Stap 3: geef lampen een makkelijke naam

- Nummers werken goed: **lamp 1**, **lamp 2**, **lamp 3**.
- Voeg ook andere namen toe, zoals **bureaulamp**.
- Hangt er een lamp aan een slimme stekker? Maak er een lamp van met de helper **Schakelaar als ander apparaat**. In het Engels: **Switch as X**.
- Zet spraak **uit** voor stekkers die nooit uit mogen, zoals de koelkast.

### Stap 4: voeg Google Gemini toe

1. Ga naar [Google AI Studio](https://aistudio.google.com/apikey).
2. Maak een **API key**. Vul **geen** betaalkaart in.
3. Voeg in Home Assistant de integratie **Google Gemini** toe.
4. Plak daar je sleutel.
5. Kies Gemini bij je spraakassistent.
6. Zet aan dat Home Assistant opdrachten **eerst zelf** probeert.

### Stap 5: laat hem dingen opzoeken

1. Klik op **Instellingen** en dan op **Marketplace**.
2. Zoek **llm_intents**. Hij heet daar **Tools for Assist**.
3. Klik op **Installeren**. Deze extra is van een andere maker.
4. Vink aan: **Wikipedia**, **Weather Forecast** en **Basic Utilities**.
5. Laat **Web Search Provider** leeg.
6. Zet deze hulpmiddelen ook aan in de opties van Gemini.

## 📝 Goede instructie voor de AI

```
Antwoord altijd in het Nederlands, in 1 tot 3 korte zinnen.
Gebruik geen opsommingen of links.
De spraakherkenning maakt fouten. Bedenk wat ik waarschijnlijk bedoel.
Controleer na elke bediening de echte stand.
Zeg alleen dat iets gelukt is als de stand klopt.
Zoek weer, nieuws en feiten op met een hulpmiddel.
Kun je iets niet opzoeken? Zeg dat dan. Verzin nooit iets.
```

## 🔧 Problemen die we vonden

- **Hij verstond me slecht.** De Echo stopte misschien te vroeg met luisteren. We zetten **End of speech pause** op 1 seconde en kozen **All microphones**. Daarna ging het beter.
- **Hij maakte er Engels van.** "Doe de" werd "Do the". Gemini begrijpt dat toch.
- **De AI verzon nieuws.** Met de instructie hierboven zei hij bij onze test eerlijk dat hij het niet kon opzoeken.
- **Een lamp zonder stroom leek aan te gaan.** Home Assistant zegt dan soms toch "Aangezet". Dit is nog niet opgelost.
- **Mistral was niet meer gratis.** Daarom kozen we Gemini.
- **HACS werkt niet meer** vanaf Home Assistant 2026.11. Gebruik de **Marketplace**.

## 🕵️ Wat gaat naar internet?

- Je **stem**: blijft thuis.
- **Gewone opdrachten**: Home Assistant zelf heeft er geen internet voor nodig. Sommige lampen, zoals die van Tuya en LSC, werken wel via internet.
- **Andere vragen**: de tekst gaat naar Google, met namen en standen van je lampen. Google bewaart dit 55 dagen.
- **Weer en Wikipedia**: je zoekvraag gaat naar die dienst.

## ⏳ Dit moet nog

- Nieuws opzoeken met een eigen zoekmachine
- Timer en muziek testen
- Testen of alles terugkomt na een herstart
- Een eigen wekwoord

## 🧰 Scripts

In de map `scripts` staan drie kleine hulpjes. Lees [de uitleg](../scripts/README.md).

## ⚠️ Op eigen risico

Gaat er iets kapot, lukt iets niet of loopt iets vast? Dan ben ik **niet verantwoordelijk**. Je doet dit **helemaal op eigen risico**.
