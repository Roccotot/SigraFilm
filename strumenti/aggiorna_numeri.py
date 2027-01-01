#!/usr/bin/env python3
"""
Aggiorna i numeri della prima pagina leggendoli dalla mappa dei cinema.

    python3 strumenti/aggiorna_numeri.py

Legge mappa/cinema.js, che il repository Support-Tool rigenera quando cambia
l'inventario, e riscrive dentro index.html i quattro numeri della sezione
"Chi siamo", le sale contate nell'occhiello della testata e la descrizione
per i motori di ricerca. Così la prima pagina e www.sigrafilm.it/mappa dicono
la stessa cosa (Rocco, 01/01/2027): le sale sono quelle al chiuso più gli
schermi delle arene estive.

Fino al 31/12/2026 leggeva l'index.html del Support-Tool e saltava un elenco:
i conti non tornavano con quelli della mappa.
"""

from datetime import date
from pathlib import Path
import json
import re
import sys

RADICE = Path(__file__).resolve().parent.parent
PAGINA = RADICE / "index.html"

MAPPA = RADICE / "mappa" / "cinema.js"


def elenchi() -> dict:
    """{elenco: righe}: "estivi" sono le arene, tutti gli altri i cinema al chiuso."""
    testo = MAPPA.read_text(encoding="utf-8")
    fuori, _ = json.JSONDecoder().raw_decode(testo[testo.index("{"):])
    if "estivi" not in fuori or len(fuori) < 2:
        sys.exit("In mappa/cinema.js non trovo gli elenchi dei cinema.")
    return fuori


def coordinate(blocco: str) -> dict:
    """{(nome, città): (lat, lng)} — le chiavi servono solo a deduplicare."""
    fuori = {}
    for riga in blocco.splitlines():
        campi = riga.split("\t")
        etichetta = [x.strip() for x in campi[0].split(" - ")]
        if len(etichetta) == 3 and etichetta[2] == "Coord" and len(campi) >= 2:
            try:
                lat, lng = (float(x) for x in campi[1].split(","))
            except ValueError:
                continue
            fuori[(etichetta[0], etichetta[1])] = (lat, lng)
    return fuori


def sale(blocco: str) -> set:
    return {tuple(x.strip() for x in r.split("\t")[0].split(" - ")[:3])
            for r in blocco.splitlines()
            if len(r.split("\t")[0].split(" - ")) == 4}


def sostituisci(testo, vecchio_re, nuovo, cosa):
    nuovo_testo, n = re.subn(vecchio_re, nuovo, testo, count=1)
    if n != 1:
        sys.exit(f"Non riesco ad aggiornare {cosa} in index.html.")
    return nuovo_testo


def main():
    b = elenchi()
    chiusi, n_sale = {}, set()
    for nome, blocco in b.items():
        n_sale |= sale(blocco)
        if nome != "estivi":
            chiusi.update(coordinate(blocco))
    estivi, n_sale = coordinate(b["estivi"]), len(n_sale)

    n_chiusi, n_estivi = len(chiusi), len(estivi)
    print(f"  cinema al chiuso : {n_chiusi}")
    print(f"  arene estive     : {n_estivi}")
    print(f"  sale             : {n_sale}")

    pagina = PAGINA.read_text(encoding="utf-8")

    anni = date.today().year - 1954
    # Si riscrive sia il numero a cui arriva il contatore sia quello scritto
    # nel riquadro: il secondo è quello che vedono i motori di ricerca e chi
    # non ha JavaScript, e restava fermo al valore di partenza.
    for valore, etichetta in ((anni, "anni"), (n_chiusi, "chiusi"),
                              (n_estivi, "estivi"), (n_sale, "sale")):
        pagina = sostituisci(
            pagina,
            r'(<div class="stat-number" data-dato="' + etichetta +
            r'" data-target=")\d+("[^>]*>)\d+',
            lambda m, v=valore: m.group(1) + str(v) + m.group(2) + str(v),
            f'il numero "{etichetta}"')

    # La descrizione che compare sotto il titolo nei risultati di Google
    pagina = sostituisci(
        pagina, r'(<meta name="description" content="[^"]*?)\d+( cinema e )\d+( arene)',
        lambda m: m.group(1) + str(n_chiusi) + m.group(2) + str(n_estivi) + m.group(3),
        "i numeri nella descrizione per i motori di ricerca")

    pagina = sostituisci(
        pagina, r'(<b data-dato="hero-sale">)\d+(</b>)',
        lambda m: m.group(1) + str(n_sale) + m.group(2), "le sale nella testata")
    PAGINA.write_text(pagina, encoding="utf-8")
    print("\nindex.html aggiornato: i quattro numeri, le sale in testata e la descrizione.")


if __name__ == "__main__":
    main()
