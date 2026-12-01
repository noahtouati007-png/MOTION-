"""Affiches « Réservé » A6 paysage (148 x 105 mm), DA claire Galzin.

Usage : python3 build.py
  -> galzin-reserve-A6.svg          (simple : RÉSERVÉ)
  -> galzin-reserve-A6-nom-heure.svg (avec lignes « Au nom de » / « À partir de » à remplir au stylo)
1 unité = 0,1 mm. Fond perdu 2 mm ; calque DECOUPE = rectangle de coupe.
"""
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parents[1] / ".claude/skills/galzin-da/scripts"))
from galzin_kit import C, IMPACT, HEROICA, svg, text, logo, tirets  # noqa: E402

W, H = 1480, 1050
CH, CR, CA, CC = C["chocolat"], C["creme"], C["caramel"], C["cuivre_clair"]


def fond():
    return (f'<g id="FOND"><rect x="-20" y="-20" width="{W + 40}" height="{H + 40}" fill="{C["sable"]}"/>'
            f'<rect x="40" y="40" width="{W - 80}" height="{H - 80}" rx="30" fill="{CR}" stroke="{CH}" stroke-width="6"/>'
            f'<rect x="58" y="58" width="{W - 116}" height="{H - 116}" rx="22" fill="none" stroke="{CA}" stroke-width="3"/>'
            f'<path fill="{CH}" d="M40 870H{W - 40}V{H - 70}Q{W - 40} {H - 40} {W - 70} {H - 40}H70Q40 {H - 40} 40 {H - 70}Z"/></g>')


def decoupe():
    return f'<g id="DECOUPE"><rect width="{W}" height="{H}" fill="none" stroke="#E30F20" stroke-width="3"/></g>'


def simple():
    t = ('<g id="TEXTES">'
         + logo(W / 2 - 110, 95, 220)
         + text(W / 2, 610, "RÉSERVÉ", 220, CH, spacing=18)
         + tirets(220, 535, "g", CA) + tirets(1260, 535, "d", CA)
         + text(W / 2, 740, "Cette table est réservée", 70, CA, HEROICA, italic=True, bold=True)
         + text(W / 2, 970, "Merci de votre compréhension", 50, CC, HEROICA, italic=True, bold=True)
         + '</g>')
    return svg(W, H, fond() + t + decoupe(), "Galzin - Réservé A6")


def nom_heure():
    ligne = lambda y: f'<path d="M560 {y}H1340" stroke="{CH}" stroke-width="4" stroke-dasharray="2 16" stroke-linecap="round"/>'
    t = ('<g id="TEXTES">'
         + logo(110, 95, 170)
         + text(W / 2 + 80, 360, "RÉSERVÉ", 200, CH, spacing=16)
         + text(140, 560, "Au nom de :", 64, CA, HEROICA, "start", bold=True) + ligne(565)
         + text(140, 720, "À partir de :", 64, CA, HEROICA, "start", bold=True) + ligne(725)
         + text(W / 2, 970, "Merci de votre compréhension", 50, CC, HEROICA, italic=True, bold=True)
         + '</g>')
    return svg(W, H, fond() + t + decoupe(), "Galzin - Réservé A6 nom heure")


if __name__ == "__main__":
    (HERE / "galzin-reserve-A6.svg").write_text(simple(), encoding="utf-8")
    (HERE / "galzin-reserve-A6-nom-heure.svg").write_text(nom_heure(), encoding="utf-8")
