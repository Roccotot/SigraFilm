#!/usr/bin/env python3
"""
Controlla che i collegamenti interni del sito portino a una pagina o a un file che esiste.

    python3 strumenti/verifica_link.py

Guarda href, src e srcset di tutte le pagine .html, comprese le ancore (#...). Gli indirizzi
di altri siti non li prova. Nato il 01/01/2027: la bandierina inglese di 23 guide di GiuLi
portava a una pagina inesistente e nessuno se n'era accorto.
"""
from pathlib import Path
from urllib.parse import unquote
import re
import sys

RADICE = Path(__file__).resolve().parent.parent
SITO = "https://www.sigrafilm.it/"
ALTRO = re.compile(r"(https?:|mailto:|tel:|data:|//|javascript:)")


def leggi(p: Path) -> str:
    return re.sub(r"<!--.*?-->|<script\b.*?</script>", "", p.read_text(encoding="utf-8"), flags=re.S)


def main():
    pagine = {p: leggi(p) for p in RADICE.rglob("*.html")}
    rotti, quanti = [], 0
    for p, testo in pagine.items():
        indirizzi = re.findall(r'\b(?:href|src)="([^"]*)"', testo)
        for v in re.findall(r'\bsrcset="([^"]*)"', testo):
            indirizzi += [x.strip().split(" ")[0] for x in re.split(r",\s+", v) if x.strip()]
        for u in indirizzi:
            v = "/" + u[len(SITO):] if u.startswith(SITO) else u
            if not v or ALTRO.match(v):
                continue
            quanti += 1
            strada, _, ancora = v.partition("#")
            strada = unquote(strada.split("?")[0])
            dove = p if not strada else (RADICE / strada.lstrip("/") if strada.startswith("/") else p.parent / strada).resolve()
            if dove.is_dir():
                dove /= "index.html"
            if not dove.is_file():
                rotti.append((p, u, "non esiste"))
            elif ancora and dove in pagine and not re.search(r'\bid="' + re.escape(ancora) + '"', pagine[dove]):
                rotti.append((p, u, "ancora che non c'è"))
    for p, u, perche in rotti:
        print(f"{p.relative_to(RADICE)}: {u} ({perche})")
    print(f"{quanti} collegamenti in {len(pagine)} pagine, {len(rotti)} rotti.")
    sys.exit(1 if rotti else 0)


if __name__ == "__main__":
    main()
