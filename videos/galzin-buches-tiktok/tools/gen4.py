# Story « 1er décembre — bienvenue dans la période de Noël » (1080×1920, ~20 s, voix Chloé v4).
# python3 tools/gen4.py   (times in times4.json = word times of audio/elevenlabs/decembre.wav + 0.40 s)
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen2 import write_project  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
SHOP = ('<svg viewBox="0 0 300 260" style="position: absolute; left: 0; top: 0; width: 100%; height: 100%"><rect x="20" y="96" width="260" height="150" rx="10" fill="#fdf0e2" stroke="#3c1f0e" stroke-width="8" />'
        '<path d="M10 96 L40 36 H260 L290 96 Z" fill="#c8162f" stroke="#3c1f0e" stroke-width="8" stroke-linejoin="round" /><path d="M70 36 L60 96 M120 36 L118 96 M180 36 L182 96 M230 36 L240 96" stroke="#fdf0e2" stroke-width="16" />'
        '<rect x="40" y="128" width="110" height="76" rx="8" fill="#ffcc4d" stroke="#3c1f0e" stroke-width="6" /><rect x="180" y="128" width="72" height="118" rx="6" fill="#572d14" />'
        '<circle cx="238" cy="190" r="5" fill="#ffcc4d" /></svg>')


def decembre():
    t = json.load(open(os.path.join(HERE, "times4.json")))
    D = round(t["end"] + 1.8, 1)
    gifts = "".join(f'<div class="gf" style="position: absolute; left: {x}px; top: {y}px; font-size: {s}px; line-height: 1">{e}</div>'
                    for x, y, s, e in [(90, 1180, 170, "🎁"), (800, 1150, 190, "🎁"), (430, 1260, 150, "🎄"), (640, 1330, 120, "⭐"), (250, 1360, 120, "🎁")])
    body = f"""
      <div class="scene" id="s1" style="visibility: visible">
        <div class="center script" id="a0" style="top: 300px; font-size: 130px">Ça y est !</div>
        <div id="door" style="position: absolute; left: 290px; top: 520px; width: 500px; height: 620px; perspective: 1400px">
          <div id="inside" style="position: absolute; inset: 0; border-radius: 30px; background: radial-gradient(circle at 50% 40%, #fff3c4 0%, var(--yellow) 45%, var(--gold-2) 100%); box-shadow: 0 0 80px 20px rgba(255, 204, 77, 0.45); text-align: center">
            <div class="h" style="font-size: 330px; line-height: 1; margin-top: 40px; color: var(--noel-2); text-shadow: none">1<sup style="font-size: 0.4em">ER</sup></div>
            <div class="h" style="font-size: 110px; color: var(--noel-2); text-shadow: none">DÉCEMBRE</div>
          </div>
          <div id="leaf" style="position: absolute; inset: 0; border-radius: 30px; background: linear-gradient(135deg, var(--green) 0%, var(--green-2) 100%); border: 8px solid var(--gold); transform-origin: 0% 50%; text-align: center; box-shadow: 0 30px 60px rgba(0,0,0,.5)">
            <div class="h" style="font-size: 380px; line-height: 1; margin-top: 90px; color: var(--yellow)">1</div>
            <div style="position: absolute; right: 40px; top: 290px; width: 34px; height: 34px; border-radius: 50%; background: var(--gold)"></div>
          </div>
        </div>
      </div>
      <div class="scene" id="s2">
        <img id="lg" src="assets/img/galzin-logo.png" alt="Galzin" style="position: absolute; left: 400px; top: 300px; width: 280px; height: 280px; filter: drop-shadow(0 14px 24px rgba(0,0,0,.5))" />
        <div class="center h" id="b1" style="top: 640px; font-size: 140px">BIENVENUE DANS</div>
        <div class="center h" id="b2" style="top: 780px; font-size: 110px">LA PÉRIODE</div>
        <div class="center" style="top: 920px"><span class="h gold" id="b3" style="display: inline-block; font-size: 290px">DE NOËL</span></div>
        <div class="center script" id="b4" style="top: 1230px; font-size: 100px">chez Galzin</div>
      </div>
      <div class="scene" id="s3">
        <div class="center h" id="g1" style="top: 330px; font-size: 120px">CETTE ANNÉE,</div>
        <div class="center h" id="g2" style="top: 460px; font-size: 120px">ON A ENVIE</div>
        <div class="center" style="top: 600px"><span class="h gold" id="g3" style="display: inline-block; font-size: 175px; white-space: nowrap">DE VOUS GÂTER</span></div>
        <div class="center script" id="g4" style="top: 900px; font-size: 100px">pour les fêtes…</div>
        {gifts}
      </div>
      <div class="scene" id="s4">
        <div class="center h" id="v1" style="top: 300px; font-size: 120px">DES SURPRISES</div>
        <div class="center h" id="v2" style="top: 420px; font-size: 120px">VOUS ATTENDENT</div>
        <div class="center" style="top: 540px"><span class="h gold" id="v3" style="display: inline-block; font-size: 220px">EN BOUTIQUE</span></div>
        <div id="shop" style="position: absolute; left: 190px; top: 840px; width: 700px; height: 607px">{SHOP}</div>
        <div class="center" id="v4" style="top: 880px; font-size: 150px; line-height: 1">✨</div>
        <div class="center" id="v5" style="top: 1480px"><span class="pill red" style="font-size: 70px">IL Y EN A DÉJÀ PLEIN !</span></div>
      </div>
      <div class="scene" id="s5">
        <div class="center h" id="f1" style="top: 300px; font-size: 130px">SUIVEZ BIEN</div>
        <div class="center" style="top: 430px"><span class="h gold" id="f2" style="display: inline-block; font-size: 240px">LE COMPTE</span></div>
        <div class="center" id="f3" style="top: 720px; font-size: 260px; line-height: 1">🔔</div>
        <div class="center" id="f4" style="top: 1020px"><span class="pill goldbg" style="font-size: 90px">+ S'ABONNER</span></div>
        <div class="center serif" id="f5" style="top: 1210px; font-size: 64px">d'autres surprises arrivent</div>
        <div class="center h" id="f6" style="top: 1300px; font-size: 90px; color: var(--yellow)">DANS LES PROCHAINS JOURS…</div>
        <div class="center h" id="f7" style="top: 1410px; font-size: 90px; color: var(--yellow)">ET LES PROCHAINES SEMAINES !</div>
      </div>"""
    T = f"""
      // S1 « Ça y est, on est le premier décembre ! »  — the advent door opens
      tl.set("#s1", {{ visibility: "hidden" }}, {t["bienvenue"] - 0.1});
      write("#a0", 0.4, 0.6);
      tl.fromTo("#door", {{ autoAlpha: 0, scale: 0.6 }}, {{ autoAlpha: 1, scale: 1, duration: 0.5, ease: "back.out(1.6)" }}, 0.3);
      tl.to("#leaf", {{ rotationY: -115, duration: 0.8, ease: "power2.inOut" }}, {t["premier"] - 0.2});
      tl.fromTo("#inside", {{ scale: 0.9 }}, {{ scale: 1.04, duration: 0.6, ease: "back.out(2)" }}, {t["premier"] + 0.3});
      tl.to("#s1", {{ autoAlpha: 0, scale: 1.1, duration: 0.25, ease: "power2.in" }}, {t["bienvenue"] - 0.35});
      // S2 « Bienvenue dans la période de Noël chez Galzin. »
      show("#s2", {t["bienvenue"] - 0.1}, {t["annee"] - 0.1});
      pop("#lg", {t["bienvenue"] - 0.05}, {{ rotation: -20 }});
      rise("#b1", {t["bienvenue"]}); rise("#b2", {t["periode"]}); slam("#b3", {t["noel"]}, -3);
      tl.to("#b3", {{ scale: 1.06, duration: 0.14, yoyo: true, repeat: 1 }}, {t["noel"] + 0.4});
      write("#b4", {t["chez"]}, 0.6);
      tl.to("#s2", {{ autoAlpha: 0, duration: 0.22 }}, {t["annee"] - 0.35});
      // S3 « Cette année, on a vraiment envie de vous gâter pour les fêtes… »
      show("#s3", {t["annee"] - 0.1}, {t["venez"] - 0.1});
      rise("#g1", {t["annee"] - 0.05}); rise("#g2", {t["envie"] - 0.2}); slam("#g3", {t["gater"] - 0.2}, -3);
      write("#g4", {t["fetes"] - 0.3}, 0.6);
      tl.fromTo("#s3 .gf", {{ autoAlpha: 0, y: 400, rotation: -20 }}, {{ autoAlpha: 1, y: 0, rotation: 0, duration: 0.5, stagger: 0.12, ease: "back.out(1.6)" }}, {t["gater"]});
      tl.to("#s3 .gf", {{ y: -18, duration: 0.4, yoyo: true, repeat: 3, stagger: 0.1, ease: "sine.inOut" }}, {t["gater"] + 0.7});
      tl.to("#s3", {{ autoAlpha: 0, duration: 0.22 }}, {t["venez"] - 0.35});
      // S4 « Venez découvrir nos surprises en boutique : il y en a déjà plein ! »
      show("#s4", {t["venez"] - 0.1}, {t["suivez"] - 0.1});
      rise("#v1", {t["venez"] - 0.05}); rise("#v2", {t["surprises"] - 0.2}); pop("#v3", {t["boutique"] - 0.2});
      tl.fromTo("#shop", {{ autoAlpha: 0, y: 400 }}, {{ autoAlpha: 1, y: 0, duration: 0.5, ease: "back.out(1.3)" }}, {t["venez"] + 0.3});
      tl.fromTo("#v4", {{ autoAlpha: 0, scale: 0.3 }}, {{ autoAlpha: 1, scale: 1, duration: 0.4, ease: "back.out(2)" }}, {t["boutique"] + 0.3});
      tl.to("#v4", {{ rotation: 20, duration: 0.3, yoyo: true, repeat: 3, ease: "sine.inOut" }}, {t["boutique"] + 0.7});
      pop("#v5", {t["plein"] - 0.4}, {{ y: 40 }});
      tl.to("#s4", {{ autoAlpha: 0, duration: 0.22 }}, {t["suivez"] - 0.35});
      // S5 « Et suivez bien notre compte… d'autres surprises arrivent dans les prochains jours, et les prochaines semaines ! »
      show("#s5", {t["suivez"] - 0.1}, D + 1);
      rise("#f1", {t["suivez"] - 0.05}); slam("#f2", {t["compte"] - 0.2}, -3);
      tl.fromTo("#f3", {{ autoAlpha: 0, scale: 0.3 }}, {{ autoAlpha: 1, scale: 1, duration: 0.4, ease: "back.out(2)" }}, {t["compte"] + 0.3});
      tl.to("#f3", {{ rotation: 14, duration: 0.09, yoyo: true, repeat: 9, ease: "sine.inOut" }}, {t["compte"] + 0.7});
      pop("#f4", {t["compte"] + 0.6}, {{ y: 40 }});
      tl.to("#f4", {{ scale: 0.92, duration: 0.1, yoyo: true, repeat: 1 }}, {t["compte"] + 1.3});
      rise("#f5", {t["autres"] - 0.1}); rise("#f6", {t["jours"] - 0.4}); rise("#f7", {t["semaines"] - 0.5});
"""
    return D, body, T


if __name__ == "__main__":
    write_project("galzin-story-1er-decembre", decembre, 2101)
