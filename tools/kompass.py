"""Kompassrose (Windrose) als SVG-Gruppe für die Weltkarte."""
import math

# Himmelsrichtungen im Uhrzeigersinn, beginnend oben
RICHTUNGEN = ["N", "O", "S", "W"]


def _zacke(cx, cy, winkel, laenge, breite):
    """Liefert die zwei Hälften (hell, dunkel) einer Kompasszacke als Punktlisten."""
    w = math.radians(winkel)
    spitze = (cx + laenge * math.sin(w), cy - laenge * math.cos(w))
    links = (cx + breite * math.sin(w - math.pi / 2), cy - breite * math.cos(w - math.pi / 2))
    rechts = (cx + breite * math.sin(w + math.pi / 2), cy - breite * math.cos(w + math.pi / 2))
    mitte = (cx, cy)
    return [mitte, links, spitze], [mitte, spitze, rechts]


def _polygon(punkte, klasse):
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in punkte)
    return f'<polygon class="{klasse}" points="{pts}"/>'


def kompass_svg(cx, cy, r):
    """Erzeugt eine Kompassrose mit Mittelpunkt (cx, cy) und Radius r."""
    teile = [f'<g class="kompass" aria-hidden="true">',
             f'<circle class="kompass-ring" cx="{cx}" cy="{cy}" r="{r * 0.62:.1f}"/>']
    # kleine Zwischenzacken (NO, SO, SW, NW), dann die Hauptzacken darüber
    for winkel in (45, 135, 225, 315):
        hell, dunkel = _zacke(cx, cy, winkel, r * 0.5, r * 0.1)
        teile += [_polygon(hell, "kompass-hell"), _polygon(dunkel, "kompass-dunkel")]
    for i, richtung in enumerate(RICHTUNGEN):
        hell, dunkel = _zacke(cx, cy, i * 90, r * 0.82, r * 0.16)
        norden = " kompass-nord" if richtung == "N" else ""
        teile += [_polygon(hell, "kompass-hell" + norden), _polygon(dunkel, "kompass-dunkel" + norden)]
        w = math.radians(i * 90)
        tx, ty = cx + 1.05 * r * math.sin(w), cy - 1.05 * r * math.cos(w)
        teile.append(f'<text class="kompass-text" x="{tx:.1f}" y="{ty:.1f}">{richtung}</text>')
    teile.append("</g>")
    return "".join(teile)
