"""Carte de visite « Commandes professionnelles » Galzin, 85 x 55 mm, un SVG pour le recto, un SVG pour le verso.

Usage : python3 build.py  ->  galzin-carte-visite-pro.svg (+ PDF 2 pages via le script d'aperçu).
1 unité = 0,1 mm. Fond perdu 2 mm. QR code = mail pré-rempli à gestion@galzin.fr.
"""
import sys
from pathlib import Path
from urllib.parse import quote

import qrcode

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parents[1] / ".claude/skills/galzin-da/scripts"))
from galzin_kit import C, IMPACT, HEROICA, svg, text, logo, tirets  # noqa: E402

W, H, GAP = 850, 550, 100
MAIL = "gestion@galzin.fr"
QR_URL = (f"mailto:{MAIL}?subject=" + quote("Commande professionnelle")
          + "&body=" + quote("Nom :\r\nPrénom :\r\nEntreprise :\r\nDétail de la commande :\r\n"))
CH, CR, CA, CC, CF = C["chocolat"], C["creme"], C["caramel"], C["cuivre_clair"], C["chocolat_fonce"]


def qr(x, y, size):
    q = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, border=0)
    q.add_data(QR_URL)
    q.make(fit=True)
    m = q.get_matrix()
    c = size / len(m)
    d = "".join(f"M{x + j * c:.2f} {y + i * c:.2f}h{c:.2f}v{c:.2f}h{-c:.2f}z"
                for i, row in enumerate(m) for j, v in enumerate(row) if v)
    p = c * 2.5
    return (f'<g id="QR_CODE"><rect x="{x - p:.1f}" y="{y - p:.1f}" width="{size + 2 * p:.1f}" '
            f'height="{size + 2 * p:.1f}" rx="10" fill="#FFFFFF"/><path fill="{CF}" d="{d}"/></g>')


def recto():
    return (f'<rect x="-20" y="-20" width="{W + 40}" height="{H + 40}" fill="{CH}"/>'
            f'<rect x="35" y="35" width="{W - 70}" height="{H - 70}" rx="16" fill="none" stroke="{CA}" stroke-width="3"/>'
            + logo(W / 2 - 115, 70, 230)
            + text(W / 2, 395, "COMMANDES", 62, CR, spacing=8)
            + text(W / 2, 460, "professionnelles", 54, CC, HEROICA, italic=True, bold=True)
            + tirets(175, 425, "g", CA, 0.45) + tirets(675, 425, "d", CA, 0.45))


def verso():
    return (f'<rect x="-20" y="-20" width="{W + 40}" height="{H + 40}" fill="{CR}"/>'
            f'<rect x="-20" y="-20" width="{W + 40}" height="110" fill="{CH}"/>'
            + text(50, 70, "COMMANDE PROFESSIONNELLE", 42, CR, anchor="start", spacing=3)
            + text(50, 165, "Envoyez-nous un mail :", 30, CH, HEROICA, "start", bold=True)
            + text(50, 215, MAIL, 40, CA, HEROICA, "start", bold=True)
            + text(50, 270, "Précisez :", 26, CH, HEROICA, "start", italic=True, bold=True)
            + "".join(text(70, 310 + i * 36, f"• {t}", 25, CH, HEROICA, "start", bold=True)
                      for i, t in enumerate(["Nom, prénom", "Entreprise", "Détail de la commande"]))
            + text(50, 455, "Nous traitons votre commande avec plaisir", 24, CH, HEROICA, "start", italic=True, bold=True)
            + text(50, 490, "et vous envoyons la facture. Merci !", 24, CH, HEROICA, "start", italic=True, bold=True)
            + qr(610, 150, 200)
            + text(710, 400, "Scannez", 26, CH, HEROICA, italic=True, bold=True)
            + text(710, 432, "pour écrire", 26, CH, HEROICA, italic=True, bold=True))


if __name__ == "__main__":
    # un fichier par face (un SVG = un plan de travail dans Illustrator)
    (HERE / "galzin-carte-visite-pro-recto.svg").write_text(
        svg(W, H, f'<g id="RECTO">{recto()}</g>', "Galzin - Carte de visite pro recto"), encoding="utf-8")
    (HERE / "galzin-carte-visite-pro-verso.svg").write_text(
        svg(W, H, f'<g id="VERSO">{verso()}</g>', "Galzin - Carte de visite pro verso"), encoding="utf-8")
