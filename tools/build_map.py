"""Erzeugt assets/img/weltkarte.svg aus Natural-Earth-Daten (gemeinfrei).

Aufruf:  py tools/build_map.py <ne_110m_admin_0_countries.geojson>
Quelle:  https://github.com/nvkelso/natural-earth-vector (geojson/ne_110m_admin_0_countries.geojson)
Projektion: "Natural Earth" (Šavrič et al.), damit die Antarktis nicht riesig wird.
"""
import json
import math
import sys
from pathlib import Path

from beschriftung import schild_svg
from kompass import kompass_svg
from laender import MARKIERT, ZUSATZ

BREITE = 1000.0

# Kompassrose im Südpazifik (Mittelpunkt x, y und Radius im SVG-Koordinatensystem)
KOMPASS = (110, 370, 50)


def projiziere(lon, lat):
    l = math.radians(lon)
    p = math.radians(lat)
    p2 = p * p
    p4 = p2 * p2
    x = l * (0.8707 - 0.131979 * p2 + p4 * (-0.013791 + p4 * (0.003971 * p2 - 0.001529 * p4)))
    y = p * (1.007226 + p2 * (0.015085 + p4 * (-0.044475 + 0.028874 * p2 - 0.005916 * p4)))
    return x, y


XMAX, _ = projiziere(180, 0)
_, YMAX = projiziere(0, 90)
SKALA = BREITE / (2 * XMAX)
HOEHE = 2 * YMAX * SKALA


def punkt(lon, lat):
    """Längen-/Breitengrad -> SVG-Koordinaten."""
    x, y = projiziere(lon, lat)
    return (x + XMAX) * SKALA, (YMAX - y) * SKALA


def land_klasse(code):
    if code in MARKIERT:
        return "land markiert"
    if code in ZUSATZ:
        return "land zusatz"
    return "land"


def land_pfad(feature):
    """Liefert (Zeichenreihenfolge, <path>) für ein Land."""
    code = feature["properties"]["ISO_A2_EH"]
    geo = feature["geometry"]
    polys = geo["coordinates"] if geo["type"] == "MultiPolygon" else [geo["coordinates"]]
    d = []
    for poly in polys:
        for ring in poly:
            pts = [punkt(lon, lat) for lon, lat in ring]
            d.append("M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + "Z")
    attrs = f' data-land="{code}"' if code in MARKIERT or code in ZUSATZ else ""
    # markierte Länder zuletzt zeichnen, damit sie oben liegen
    return code in MARKIERT, f'<path class="{land_klasse(code)}"{attrs} d="{"".join(d)}"/>'


def schilder():
    gruppen = [("markiert", MARKIERT), ("zusatz", ZUSATZ)]
    return [
        schild_svg(code, name, punkt(*spitze), versatz, gruppe)
        for gruppe, laender in gruppen
        for code, (name, spitze, versatz) in laender.items()
    ]


def main(quelle):
    daten = json.loads(Path(quelle).read_text(encoding="utf-8"))
    pfade = sorted((land_pfad(f) for f in daten["features"]), key=lambda t: t[0])
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {BREITE:.0f} {HOEHE:.0f}" '
        f'class="weltkarte" role="img" aria-label="Weltkarte">\n'
        + "\n".join(p for _, p in pfade)
        + "\n" + kompass_svg(*KOMPASS)
        + '\n<g class="schilder" aria-hidden="true">\n' + "\n".join(schilder()) + "\n</g>"
        + "\n</svg>\n"
    )
    ziel = Path(__file__).resolve().parent.parent / "assets" / "img" / "weltkarte.svg"
    ziel.parent.mkdir(parents=True, exist_ok=True)
    ziel.write_text(svg, encoding="utf-8")
    print(f"{ziel}  ({len(svg) // 1024} KB, {BREITE:.0f}x{HOEHE:.0f})")


if __name__ == "__main__":
    main(sys.argv[1])
