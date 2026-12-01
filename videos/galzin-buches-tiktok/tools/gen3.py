# TikTok « Jeu de Noël — 3 bûches à gagner chaque semaine » (Google Form, tirages 3, 10, 17 décembre).
# python3 tools/gen3.py   (voice: audio/elevenlabs/tirage.wav, placed at +0.40 s)
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen import ARROW  # noqa: E402
from gen2 import write_project  # noqa: E402


def cal(id_, day, x, y, w=280):
    return (f'<div class="cal" id="{id_}" style="position: absolute; left: {x}px; top: {y}px; width: {w}px; height: {int(w * 1.1)}px; border-radius: 26px; background: var(--cream); '
            f'box-shadow: 0 0 0 5px var(--gold), 0 24px 44px rgba(0,0,0,.5); overflow: hidden; text-align: center">'
            f'<div style="height: {int(w * 0.27)}px; background: var(--noel); color: var(--cream); font-size: {int(w * 0.19)}px; line-height: {int(w * 0.29)}px; letter-spacing: 2px">JEUDI</div>'
            f'<div style="font-size: {int(w * 0.6)}px; line-height: 1; color: var(--noel-2); margin-top: 8px">{day}</div>'
            f'<div style="font-size: {int(w * 0.16)}px; color: var(--brown)">DÉCEMBRE</div>'
            f'<div class="ok" style="position: absolute; right: 8px; top: 8px; width: 64px; height: 64px; font-size: 46px; line-height: 70px; border-radius: 50%; background: var(--green); color: var(--cream)">✓</div></div>')


FIELDS = ["N° de carte de fidélité", "Nom", "Prénom", "Téléphone", "E-mail", "Boutique de retrait"]


def tirage():
    D = 25.5
    fields = "".join(f'<div class="fd" style="margin: 0 34px 12px; text-align: left"><div class="serif" style="font-size: 30px; color: var(--brown)">{f}</div>'
                     f'<div style="height: 48px; border-radius: 12px; background: #fff; border: 3px solid #e3d3bd"></div></div>' for f in FIELDS)
    body = f"""
      <div class="scene" id="s1" style="visibility: visible">
        <div class="center h" id="h1" style="top: 300px; font-size: 130px">ET SI VOTRE BÛCHE</div>
        <div class="center" style="top: 430px"><span class="h gold" id="h2" style="display: inline-block; font-size: 210px">DE NOËL</span></div>
        <div class="center h" id="h3" style="top: 640px; font-size: 130px">ÉTAIT <span style="color: var(--yellow)">OFFERTE ?</span></div>
        <img class="bimg" id="hb" src="assets/img/casse-noisette.png" alt="" style="left: 120px; top: 860px; width: 840px; height: 580px" />
        <div class="center" id="hg" style="top: 820px; left: 560px; font-size: 220px; line-height: 1">🎁</div>
      </div>
      <div class="scene" id="s2">
        <img id="lg" src="assets/img/galzin-logo.png" alt="Galzin" style="position: absolute; left: 440px; top: 200px; width: 200px; height: 200px; filter: drop-shadow(0 14px 24px rgba(0,0,0,.5))" />
        <div class="center" style="top: 420px"><span class="h gold" id="g3" style="display: inline-block; font-size: 270px; white-space: nowrap">3 BÛCHES</span></div>
        <div class="center h" id="g4" style="top: 740px; font-size: 110px">À GAGNER</div>
        <div class="center" id="g5" style="top: 870px"><span class="pill red" style="font-size: 96px">CHAQUE SEMAINE !</span></div>
        <img class="bimg gb" src="assets/img/citron-pistache.png" alt="" style="left: 0px; top: 1120px; width: 400px; height: 300px" />
        <img class="bimg gb" src="assets/img/coeur-hiver.png" alt="" style="left: 340px; top: 1180px; width: 400px; height: 300px" />
        <img class="bimg gb" src="assets/img/creme-des-bois.png" alt="" style="left: 680px; top: 1120px; width: 400px; height: 300px" />
      </div>
      <div class="scene" id="s3">
        <div class="center h" id="t1" style="top: 260px; font-size: 140px">TIRAGES</div>
        <div class="center" style="top: 390px"><span class="h gold" id="t2" style="display: inline-block; font-size: 190px">AU SORT</span></div>
        {cal("c1", 3, 70, 700)}{cal("c2", 10, 400, 760)}{cal("c3", 17, 730, 700)}
        <div class="center it" id="t3" style="top: 1130px; font-size: 56px; color: var(--yellow)">3 bûches à gagner à chaque tirage</div>
        <div id="one" style="position: absolute; inset: 0; visibility: hidden">
          <div class="center" id="o1" style="top: 1230px"><span class="pill goldbg" style="font-size: 76px">1 SEULE INSCRIPTION SUFFIT</span></div>
          <div class="center serif" id="o2" style="top: 1370px; font-size: 52px">vous participez à <span style="color: var(--yellow)">tous les tirages restants</span></div>
        </div>
      </div>
      <div class="scene" id="s4">
        <div class="center h" id="f1" style="top: 230px; font-size: 130px">POUR <span class="gold">PARTICIPER</span></div>
        <div class="center serif" id="f2" style="top: 380px; font-size: 64px">remplissez le formulaire</div>
        <div id="ph" style="position: absolute; left: 230px; top: 480px; width: 620px; height: 900px; border-radius: 60px; background: #140707; padding: 16px; box-shadow: 0 0 0 5px var(--gold), 0 40px 70px rgba(0,0,0,.55)">
          <div style="position: relative; width: 588px; height: 868px; border-radius: 46px; overflow: hidden; background: #fffaf2">
            <div style="height: 150px; background: var(--noel-2); color: var(--cream); text-align: center; padding-top: 40px">
              <div class="h" style="font-size: 56px; text-shadow: none">JEU DE NOËL MAISON GALZIN</div>
              <div class="it" style="font-size: 30px; color: var(--yellow)">3 bûches à gagner chaque semaine</div>
            </div>
            <div style="height: 26px"></div>
            {fields}
            <div class="center" id="snd" style="top: 790px"><span class="pill" style="font-size: 44px">ENVOYER ✓</span></div>
          </div>
        </div>
        <div class="center" id="f3" style="top: 1410px"><span class="pill goldbg" style="font-size: 76px">🔗 LIEN EN DESCRIPTION</span></div>
        {ARROW.format(id="far", x=495, y=1530, c="#ffcc4d")}
      </div>
      <div class="scene" id="s5">
        <div class="center h" id="i1" style="top: 240px; font-size: 110px">INSCRIPTIONS JUSQU'AU</div>
        <div id="ical" style="position: absolute; left: 330px; top: 380px; width: 420px; height: 470px; border-radius: 34px; background: var(--cream); box-shadow: 0 0 0 6px var(--gold), 0 30px 60px rgba(0,0,0,.5); overflow: hidden; text-align: center">
          <div style="height: 110px; background: var(--noel); color: var(--cream); font-size: 70px; line-height: 118px; letter-spacing: 3px">MERCREDI</div>
          <div style="font-size: 250px; line-height: 1; color: var(--noel-2); margin-top: 12px">16</div>
          <div style="font-size: 56px; color: var(--brown)">DÉC. · 23H59</div>
        </div>
        <div class="center h" id="k1" style="top: 920px; font-size: 84px">IL VOUS FAUT JUSTE <span style="color: var(--yellow)">VOTRE CARTE</span></div>
        <img id="k2" src="assets/img/card.png" alt="Carte de fidélité Galzin" style="position: absolute; left: 240px; top: 1040px; width: 600px; border-radius: 26px; box-shadow: 0 0 0 5px var(--gold), 0 30px 50px rgba(0,0,0,.5)" />
        <div class="center it" id="k3" style="top: 1440px; font-size: 44px">pas encore de carte ? activez-la gratuitement sur galzin.fr/fidelite</div>
      </div>
      <div class="scene" id="s6">
        <img id="elg" src="assets/img/galzin-logo.png" alt="" style="position: absolute; left: 420px; top: 200px; width: 240px; height: 240px; filter: drop-shadow(0 14px 24px rgba(0,0,0,.5))" />
        <div class="center script" id="e1" style="top: 470px; font-size: 150px">Bonne chance !</div>
        <div class="center h" id="e2" style="top: 690px; font-size: 100px">3 BÛCHES <span class="gold">CHAQUE SEMAINE</span></div>
        <div class="center h" id="e3" style="top: 810px; font-size: 80px; color: var(--yellow)">TIRAGES LES JEUDIS 3, 10 ET 17 DÉCEMBRE</div>
        <div class="center" id="e4" style="top: 960px"><span class="pill goldbg" style="font-size: 80px">🔗 INSCRIPTION EN DESCRIPTION</span></div>
        {ARROW.format(id="ear", x=495, y=1085, c="#ffcc4d")}
        <div class="center it" id="e5" style="top: 1260px; left: 90px; right: 90px; font-size: 30px; line-height: 1.3; opacity: 0.85">Jeu gratuit réservé aux personnes majeures résidant en France métropolitaine et titulaires d'une carte de fidélité Galzin. Une seule participation par personne. Inscriptions jusqu'au mercredi 16 décembre 2026 à 23h59. Gagnants contactés par téléphone et/ou e-mail, bûche à retirer dans la boutique Galzin choisie. Règlement complet accessible depuis le formulaire. Ce jeu n'est ni organisé ni parrainé par Google. Photos non contractuelles.</div>
      </div>"""
    T = r"""
      // S1 0 → 2.9  « Et si votre bûche de Noël était offerte ? »
      tl.set("#s1", { visibility: "hidden" }, 2.9);
      rise("#h1", 0.45); slam("#h2", 1.05, -3); rise("#h3", 1.75);
      tl.fromTo("#hb", { autoAlpha: 0, y: 400 }, { autoAlpha: 1, y: 0, duration: 0.5, ease: "back.out(1.3)" }, 0.6);
      tl.fromTo("#hg", { autoAlpha: 0, scale: 0.2, rotation: -30 }, { autoAlpha: 1, scale: 1, rotation: 10, duration: 0.45, ease: "back.out(2)" }, 2.05);
      tl.to("#s1", { autoAlpha: 0, scale: 1.08, duration: 0.22, ease: "power2.in" }, 2.7);
      // S2 2.9 → 6.05  « Chez Galzin, on vous fait gagner trois bûches chaque semaine ! »
      show("#s2", 2.9, 6.05);
      pop("#lg", 2.92, { rotation: -20 });
      slam("#g3", 4.35, -4); tl.to("#g3", { scale: 1.06, duration: 0.14, yoyo: true, repeat: 1 }, 4.72);
      rise("#g4", 4.6); pop("#g5", 5.05, { y: 40 });
      tl.fromTo("#s2 .gb", { autoAlpha: 0, y: -500 }, { autoAlpha: 1, y: 0, duration: 0.55, stagger: 0.12, ease: "bounce.out" }, 3.3);
      tl.to("#s2", { autoAlpha: 0, duration: 0.2 }, 5.85);
      // S3 6.05 → 9.4 + 13.9 → 17.5  « Tirages les jeudis 3, 10 et 17 décembre » … « une seule inscription suffit »
      show("#s3", 6.05, 9.4);
      rise("#t1", 6.08); pop("#t2", 6.4);
      tl.set("#s3 .ok", { autoAlpha: 0 }, 0);
      [["#c1", 7.2], ["#c2", 7.7], ["#c3", 8.22]].forEach(([s, t]) => tl.fromTo(s, { autoAlpha: 0, y: 300, rotation: 12 }, { autoAlpha: 1, y: 0, rotation: s === "#c2" ? 0 : (s === "#c1" ? -5 : 5), duration: 0.4, ease: "back.out(1.6)" }, t));
      rise("#t3", 8.7);
      tl.to("#s3", { autoAlpha: 0, duration: 0.2 }, 9.2);
      // S4 9.4 → 13.85  « Pour participer, remplissez le formulaire… le lien est en description ! »
      show("#s4", 9.4, 13.9);
      pop("#f1", 9.42); rise("#f2", 11.1);
      tl.fromTo("#ph", { autoAlpha: 0, y: 600 }, { autoAlpha: 1, y: 0, duration: 0.55, ease: "power3.out" }, 9.7);
      tl.fromTo("#ph .fd", { autoAlpha: 0, x: -60 }, { autoAlpha: 1, x: 0, duration: 0.25, stagger: 0.16, ease: "power2.out" }, 10.3);
      pop("#snd", 11.8, { y: 20 }); tl.to("#snd", { scale: 0.9, duration: 0.1, yoyo: true, repeat: 1 }, 12.3);
      pop("#f3", 12.55, { y: 40 });
      tl.fromTo("#far", { autoAlpha: 0, y: -20 }, { autoAlpha: 1, y: 0, duration: 0.3 }, 12.85);
      tl.to("#far", { y: 22, duration: 0.25, yoyo: true, repeat: 1, ease: "sine.inOut" }, 13.15);
      tl.to("#s4", { autoAlpha: 0, duration: 0.2 }, 13.7);
      // S3 again 13.9 → 17.5  (ticks on the 3 dates)
      tl.set("#s3", { visibility: "visible", autoAlpha: 1 }, 13.9);
      tl.set("#s3", { visibility: "hidden" }, 17.5);
      tl.set("#one", { visibility: "visible" }, 13.9);
      pop("#o1", 13.95, { y: 40 }); rise("#o2", 15.1);
      [".cal#c1 .ok", ".cal#c2 .ok", ".cal#c3 .ok"].forEach((s, i) => tl.fromTo(s, { autoAlpha: 0, scale: 2.4 }, { autoAlpha: 1, scale: 1, duration: 0.28, ease: "power4.in" }, 15.9 + i * 0.32));
      tl.to("#s3", { autoAlpha: 0, duration: 0.2 }, 17.3);
      // S5 17.5 → 22.6  « Inscriptions jusqu'au mercredi 16 décembre. Il vous faut juste votre carte de fidélité Galzin. »
      show("#s5", 17.5, 22.6);
      rise("#i1", 17.52);
      tl.fromTo("#ical", { autoAlpha: 0, y: 300, rotation: 10 }, { autoAlpha: 1, y: 0, rotation: -3, duration: 0.5, ease: "back.out(1.5)" }, 18.3);
      rise("#k1", 20.0);
      tl.fromTo("#k2", { autoAlpha: 0, x: -700, rotation: -12 }, { autoAlpha: 1, x: 0, rotation: -4, duration: 0.55, ease: "power3.out" }, 20.8);
      rise("#k3", 21.6);
      tl.to("#s5", { autoAlpha: 0, duration: 0.2 }, 22.4);
      // S6 22.6 → 25.5  « Bonne chance ! »
      show("#s6", 22.6, D + 1);
      pop("#elg", 22.6, { rotation: -20 }); write("#e1", 22.7, 0.7);
      rise("#e2", 23.3); rise("#e3", 23.6); pop("#e4", 23.9, { y: 40 });
      tl.fromTo("#ear", { autoAlpha: 0, y: -20 }, { autoAlpha: 1, y: 0, duration: 0.3 }, 24.2);
      tl.to("#ear", { y: 22, duration: 0.25, yoyo: true, repeat: 1, ease: "sine.inOut" }, 24.5);
      tl.fromTo("#e5", { autoAlpha: 0 }, { autoAlpha: 0.85, duration: 0.4 }, 23.6);
"""
    return D, body, T


if __name__ == "__main__":
    write_project("galzin-jeu-buches-tiktok", tirage, 2001)
