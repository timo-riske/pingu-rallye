"""Verkleinert die Pinguinfotos aus data/ nach assets/img/ (WebP, max. 720 px breit).

Die Seite zeigt die Bilder quadratisch. Hochkant-Bilder werden deshalb hier gezielt
zugeschnitten (ZUSCHNITT, Anteile von Breite/Höhe), damit der Kopf sichtbar bleibt.

Aufruf:  py tools/build_images.py
"""
from pathlib import Path

from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent.parent
QUELLEN = {
    "kaiserpinguin": "emperor-penguin2-725x484.webp",
    "koenigspinguin": "m_0fsp_yz_6z9_4130-konigspinguin-(aptenodytes-patagonicus).webp",
    "brillenpinguin": "Pingüino_de_El_Cabo_(Spheniscus_demersus),_Playa_de_Boulders,_Simon's_Town,_Sudáfrica,_2018-07-23,_DD_11.jpg",
    "zwergpinguin": "be09e91db356e44eae9440e23b7f432b.jpg",
    "puzzle": "puzzle_foto.jpg",
}

# maximale Kantenlänge (Standard 720)
GROESSE = {"puzzle": 960}

# links, oben, rechts, unten – als Anteil (0..1) des Originalbilds
ZUSCHNITT = {
    # Kopf mit orangem Schnabel muss drin sein (wichtigstes Merkmal gegenüber dem Kaiserpinguin)
    "koenigspinguin": (0.0, 0.02, 1.0, 0.69),
    # Puzzle: enger um die zwei Pinguine, genau 4:3 (passt zum 3x3-Raster)
    "puzzle": (0.16, 0.08, 0.96, 0.88),
}

for name, datei in QUELLEN.items():
    bild = ImageOps.exif_transpose(Image.open(ROOT / "data" / datei)).convert("RGB")
    if name in ZUSCHNITT:
        l, o, r, u = ZUSCHNITT[name]
        w, h = bild.size
        bild = bild.crop((round(l * w), round(o * h), round(r * w), round(u * h)))
    g = GROESSE.get(name, 720)
    bild.thumbnail((g, g))
    ziel = ROOT / "assets" / "img" / f"{name}.webp"
    ziel.parent.mkdir(parents=True, exist_ok=True)
    bild.save(ziel, "WEBP", quality=80)
    print(f"{ziel.name}: {bild.size}, {ziel.stat().st_size // 1024} KB")
