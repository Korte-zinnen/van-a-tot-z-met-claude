"""Maakt index.html van alle tekstbestanden. Start met: python3 maak_website.py"""
import html
import json
import pathlib
import re

HIER = pathlib.Path(__file__).parent
PAGINAS = ["README.md", "uitleg/praten-met-claude.md", "uitleg/veilig-en-gratis.md",
           "projecten/echo-spraakassistent.md", "projecten/ai-gezichtje.md",
           "projecten/scherm-spraakassistent.md", "projecten/bruce-beeldmenu.md",
           "projecten/bruce-joystick.md", "projecten/launcher-c5.md", "projecten/meshtastic.md",
           "projecten/telefoon-root.md", "projecten/camera-zonder-cloud.md",
           "uitleg/woordenlijst.md", "scripts/README.md"]


def code(pad):
    return "p-" + re.sub(r"\W+", "-", pad.removesuffix(".md")).lower()


def regel(tekst, pagina):
    tekst = html.escape(tekst, quote=False)
    tekst = re.sub(r"`([^`]+)`", r"<code>\1</code>", tekst)
    tekst = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", tekst)

    def link(m):
        naam, doel = m[1], m[2]
        if not doel.startswith("http"):
            pad = (HIER / pagina).parent.joinpath(doel).resolve().relative_to(HIER.resolve()).as_posix()
            if pad not in PAGINAS:
                raise SystemExit(f"Kapotte link in {pagina}: {doel}")
            doel = "#" + code(pad)
        return f'<a href="{doel}">{naam}</a>'
    return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", link, tekst)


def omzetten(pagina):
    uit, lijst, in_code, alinea = [], None, False, []

    def sluit():
        nonlocal lijst, alinea
        if alinea:
            uit.append("<p>" + "<br>".join(alinea) + "</p>")
            alinea = []
        if lijst:
            uit.append(f"</{lijst}>")
            lijst = None
    for r in (HIER / pagina).read_text().splitlines():
        if r.startswith("```"):
            sluit()
            in_code = not in_code
            uit.append("<pre>" if in_code else "</pre>")
        elif in_code:
            uit.append(html.escape(r) + "\n")
        elif r.startswith("!["):
            continue
        elif m := re.match(r"(#+) (.*)", r):
            sluit()
            uit.append(f"<h{len(m[1])}>{regel(m[2], pagina)}</h{len(m[1])}>")
        elif m := re.match(r"(-|(\d+)\.) (.*)", r):
            soort = "ol" if m[2] else "ul"
            if lijst != soort:
                sluit()
                uit.append(f'<ol start="{m[2]}">' if m[2] else "<ul>")
                lijst = soort
            uit.append(f"<li>{regel(m[3], pagina)}</li>")
        elif r.strip():
            if lijst:
                sluit()
            alinea.append(regel(r, pagina))
        else:
            if alinea:
                sluit()
    sluit()
    return "\n".join(uit).replace("<pre>\n", "<pre>").replace("\n\n</pre>", "</pre>")


menu, delen = [], []
for p in PAGINAS:
    titel = re.search(r"^# (.*)", (HIER / p).read_text(), re.M)[1]
    menu.append(f'<a href="#{code(p)}">{html.escape("🏠 Begin" if p == "README.md" else titel)}</a>')
    delen.append(f'<article data-pagina="{code(p)}">{omzetten(p)}</article>')
sjabloon = (HIER / "sjabloon.html").read_text()
bestand = HIER / "geluid/tijden.json"
if bestand.exists():
    tijden = json.loads(bestand.read_text())
    for p, deel in zip(PAGINAS, delen):
        if len(tijden.get(code(p), [])) != len(re.findall(r"<(?:h[123]|p|li|pre)>", deel)):
            print("Let op: neem opnieuw op met maak_geluid.py:", p)
    sjabloon = sjabloon.replace("/*TIJDEN*/{}", json.dumps(tijden))
(HIER / "index.html").write_text(sjabloon.replace("<!--MENU-->", "\n".join(menu)).replace("<!--INHOUD-->", "\n".join(delen)))
print("index.html is klaar,", len(PAGINAS), "pagina's")
