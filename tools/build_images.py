"""Verkleinert die Pinguinfotos aus data/ nach assets/img/ (WebP, max. 720 px breit).

Aufruf:  py tools/build_images.py
"""
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
QUELLEN = {
    "kaiserpinguin": "emperor-penguin2-725x484.webp",
    "koenigspinguin": "m_0fsp_yz_6z9_4130-konigspinguin-(aptenodytes-patagonicus).webp",
    "brillenpinguin": "Pingüino_de_El_Cabo_(Spheniscus_demersus),_Playa_de_Boulders,_Simon's_Town,_Sudáfrica,_2018-07-23,_DD_11.jpg",
    "zwergpinguin": "be09e91db356e44eae9440e23b7f432b.jpg",
}

for name, datei in QUELLEN.items():
    bild = Image.open(ROOT / "data" / datei).convert("RGB")
    bild.thumbnail((720, 720))
    ziel = ROOT / "assets" / "img" / f"{name}.webp"
    ziel.parent.mkdir(parents=True, exist_ok=True)
    bild.save(ziel, "WEBP", quality=80)
    print(f"{ziel.name}: {bild.size}, {ziel.stat().st_size // 1024} KB")
