"""Neemt alle pagina's op met een Nederlandse Piper-stem.
Nodig: pip install piper-tts lameenc
Start: python3 maak_geluid.py pad/naar/stem.onnx   Daarna: python3 maak_website.py"""
import html.parser
import json
import pathlib
import re
import sys

import lameenc
from piper import PiperVoice

HIER = pathlib.Path(__file__).parent
BLOK = {"h1", "h2", "h3", "p", "li", "pre"}
# Woorden die de stem anders verkeerd zegt.
UITSPRAAK = [(r"\bAI\b", "aa ie"), (r"\bAPI key\b", "aa pee ie kie"), (r"\bUSB\b", "uu es bee"),
             (r"\bESP32\b", "ee es pee tweeëndertig"), (r"\bWhisper\b", "wisper"), (r"\bPi\b", "paai"),
             (r"\bLSC\b", "el es cee"), (r"→", " naar ")]


class Lezer(html.parser.HTMLParser):
    def __init__(self):
        super().__init__()
        self.paginas, self.blok = {}, None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "article":
            self.lijst = self.paginas.setdefault(attrs["data-pagina"], [])
        elif tag in BLOK:
            self.blok = tag
            self.lijst.append([tag, ""])
        elif tag == "br" and self.blok:
            self.lijst[-1][1] += "\n"

    def handle_endtag(self, tag):
        if tag == self.blok:
            self.blok = None

    def handle_data(self, data):
        if self.blok:
            self.lijst[-1][1] += data


def spreektekst(tag, tekst):
    if tag == "pre" and re.search(r"sudo |python3 |export |nice |\./", tekst):
        return "Hier staat een opdracht voor de computer. Kopieer die van het scherm."
    tekst = re.sub(r"[^\w\s.,:;!?'\"()+/\-€→]", "", tekst)
    for oud, nieuw in UITSPRAAK:
        tekst = re.sub(oud, nieuw, tekst)
    regels = [r.strip() for r in tekst.splitlines() if re.search(r"\w", r)]
    return " ".join(r if r[-1] in ".!?:," else r + "." for r in regels)


stem = PiperVoice.load(sys.argv[1])
hz = stem.config.sample_rate
lezer = Lezer()
lezer.feed((HIER / "index.html").read_text().split("<main>")[1].split("</main>")[0])
(HIER / "geluid").mkdir(exist_ok=True)
tijden = {}
for naam, blokken in lezer.paginas.items():
    pcm, start = bytearray(), []
    for tag, tekst in blokken:
        start.append(round(len(pcm) / 2 / hz, 2))
        zin = spreektekst(tag, tekst)
        if zin:
            for stuk in stem.synthesize(zin):
                pcm += stuk.audio_int16_bytes
            pcm += b"\0\0" * int(hz * (0.7 if tag[0] == "h" else 0.4))
    mp3 = lameenc.Encoder()
    mp3.silence()
    mp3.set_bit_rate(48)
    mp3.set_in_sample_rate(hz)
    mp3.set_channels(1)
    mp3.set_quality(2)
    (HIER / "geluid" / f"{naam}.mp3").write_bytes(mp3.encode(bytes(pcm)) + mp3.flush())
    tijden[naam] = start
    print(naam, len(blokken), "stukjes,", round(len(pcm) / 2 / hz), "seconden", flush=True)
(HIER / "geluid/tijden.json").write_text(json.dumps(tijden))
