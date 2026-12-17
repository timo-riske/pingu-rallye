"""Erzeugt assets/img/weltkarte.svg aus Natural-Earth-Daten (gemeinfrei).

Aufruf:  py tools/build_map.py <ne_110m_admin_0_countries.geojson>
Quelle:  https://github.com/nvkelso/natural-earth-vector (geojson/ne_110m_admin_0_countries.geojson)
Projektion: "Natural Earth" (Šavrič et al.), damit die Antarktis nicht riesig wird.
"""
import json
import math
import sys
from pathlib import Path

from kompass import kompass_svg

# Länder, die auf der Karte markiert (anklickbar) sind
MARKIERT = {"ZA", "AQ", "AR", "NZ", "DE", "NO", "CA", "CN"}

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


def main(quelle):
    daten = json.loads(Path(quelle).read_text(encoding="utf-8"))
    xmax, _ = projiziere(180, 0)
    _, ymax = projiziere(0, 90)
    skala = BREITE / (2 * xmax)
    hoehe = 2 * ymax * skala

    def punkt(lon, lat):
        x, y = projiziere(lon, lat)
        return (x + xmax) * skala, (ymax - y) * skala

    pfade = []
    for f in daten["features"]:
        code = f["properties"]["ISO_A2_EH"]
        geo = f["geometry"]
        polys = geo["coordinates"] if geo["type"] == "MultiPolygon" else [geo["coordinates"]]
        d = []
        for poly in polys:
            for ring in poly:
                pts = [punkt(lon, lat) for lon, lat in ring]
                d.append("M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + "Z")
        cls = "land markiert" if code in MARKIERT else "land"
        attrs = f' data-land="{code}"' if code in MARKIERT else ""
        pfade.append((code in MARKIERT, f'<path class="{cls}"{attrs} d="{"".join(d)}"/>'))

    # markierte Länder zuletzt zeichnen, damit sie oben liegen
    pfade.sort(key=lambda t: t[0])
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {BREITE:.0f} {hoehe:.0f}" '
        f'class="weltkarte" role="img" aria-label="Weltkarte">\n'
        + "\n".join(p for _, p in pfade)
        + "\n" + kompass_svg(*KOMPASS)
        + "\n</svg>\n"
    )
    ziel = Path(__file__).resolve().parent.parent / "assets" / "img" / "weltkarte.svg"
    ziel.parent.mkdir(parents=True, exist_ok=True)
    ziel.write_text(svg, encoding="utf-8")
    print(f"{ziel}  ({len(svg) // 1024} KB, {BREITE:.0f}x{hoehe:.0f})")


if __name__ == "__main__":
    main(sys.argv[1])
