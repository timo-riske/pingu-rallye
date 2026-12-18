"""Namensschilder mit Pfeil für die Weltkarte (zunächst unsichtbar, per CSS eingeblendet)."""
import math

SCHRIFT = 17          # Schriftgröße im SVG-Koordinatensystem
ZEICHENBREITE = 0.62  # geschätzte Breite eines Zeichens relativ zur Schriftgröße
RAND_X, RAND_Y = 9, 6
SPITZE_LAENGE, SPITZE_BREITE = 11, 6


def _pfeilspitze(von, nach):
    """Dreieck mit der Spitze bei `nach`, ausgerichtet entlang der Linie von `von`."""
    winkel = math.atan2(nach[1] - von[1], nach[0] - von[0])
    basis = (nach[0] - SPITZE_LAENGE * math.cos(winkel), nach[1] - SPITZE_LAENGE * math.sin(winkel))
    quer = (-math.sin(winkel) * SPITZE_BREITE, math.cos(winkel) * SPITZE_BREITE)
    punkte = [nach, (basis[0] + quer[0], basis[1] + quer[1]), (basis[0] - quer[0], basis[1] - quer[1])]
    return " ".join(f"{x:.1f},{y:.1f}" for x, y in punkte), basis


def schild_svg(code, name, spitze, versatz, gruppe):
    """Ein Namensschild: Text im Kasten bei spitze+versatz, Pfeil zeigt auf `spitze`."""
    mitte = (spitze[0] + versatz[0], spitze[1] + versatz[1])
    breite = len(name) * SCHRIFT * ZEICHENBREITE + 2 * RAND_X
    hoehe = SCHRIFT + 2 * RAND_Y
    dreieck, basis = _pfeilspitze(mitte, spitze)
    return (
        f'<g class="schild schild-{gruppe}" data-land="{code}">'
        f'<line class="schild-linie" x1="{mitte[0]:.1f}" y1="{mitte[1]:.1f}" x2="{basis[0]:.1f}" y2="{basis[1]:.1f}"/>'
        f'<polygon class="schild-spitze" points="{dreieck}"/>'
        f'<rect class="schild-kasten" x="{mitte[0] - breite / 2:.1f}" y="{mitte[1] - hoehe / 2:.1f}" '
        f'width="{breite:.1f}" height="{hoehe:.1f}" rx="{hoehe / 2:.1f}"/>'
        f'<text class="schild-text" x="{mitte[0]:.1f}" y="{mitte[1]:.1f}">{name}</text>'
        f"</g>"
    )
