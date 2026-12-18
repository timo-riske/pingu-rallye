"""Länder, die auf der Weltkarte (Rätsel 4) eine Rolle spielen.

Je Land: deutscher Name, Pfeilspitze (Längen-, Breitengrad) und Versatz des
Namensschilds gegenüber der Pfeilspitze (dx, dy im SVG-Koordinatensystem).
"""

# anklickbare Länder (richtige und falsche)
MARKIERT = {
    "ZA": ("Südafrika", (24, -30), (75, 35)),
    "AQ": ("Antarktis", (45, -78), (0, -48)),
    "AR": ("Argentinien", (-65, -36), (95, 10)),
    "NZ": ("Neuseeland", (172, -42), (-55, 50)),
    "DE": ("Deutschland", (10, 51), (-95, 22)),
    "NO": ("Norwegen", (9, 61), (-80, -22)),
    "CA": ("Kanada", (-100, 58), (-30, -42)),
    "CN": ("China", (103, 35), (45, 60)),
}

# weitere Länder mit Pinguinen, die erst nach der Lösung hervorgehoben werden
ZUSATZ = {
    "NA": ("Namibia", (17, -21), (-85, 18)),
    "AO": ("Angola", (17.5, -12), (-80, -22)),
    "CL": ("Chile", (-70.5, -27), (-70, 20)),
    "PE": ("Peru", (-75, -10), (-75, -12)),
    "AU": ("Australien", (134, -25), (-40, 62)),
}
