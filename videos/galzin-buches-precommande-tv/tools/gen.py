# TV 16:9 muette « Précommande -10 % avec le code GALZIN-BUCHE-2026 » (45 s, en boucle).
# python3 tools/gen.py  → index.html (reprend le CSS / décor de ../galzin-buches-prestige)
import os
HERE = os.path.dirname(os.path.abspath(__file__))
PRJ = os.path.dirname(HERE)
src = open(os.path.join(PRJ, "..", "galzin-buches-prestige", "index.html")).read()
css = src[src.index("<style>") + 7:src.index("</style>")]
bg_html = src[src.index('      <div id="rays"></div>'):src.index("      <!-- Intro -->")]
a = src.index("      let seed")
b = src.index("      tl.fromTo(\"#rays\"")
js_bg = src[a:b].replace("const tl = gsap.timeline({ paused: true });", "const tl = gsap.timeline({ paused: true });\n      // (no stretch wrapper here: cues are written for 45 s)") 
js_bg = js_bg[:js_bg.index("// Slower TV cut")] + js_bg[js_bg.index("const show"):] if "// Slower TV cut" in js_bg else js_bg
amb = src[b:src.index("      // Intro 0")]
amb = "\n".join(l for l in amb.splitlines() if "#legal" not in l) + "\n"

extra_css = """
      .codebox { position: absolute; border-radius: 30px; background: var(--cream); border: 6px dashed var(--noel);
        box-shadow: 0 0 0 8px var(--cream), 0 0 0 14px var(--gold), 0 30px 50px rgba(0, 0, 0, 0.45); text-align: center; color: var(--noel-2); }
      .codebox .lab { position: absolute; left: 0; right: 0; top: 16px; font-size: 50px; letter-spacing: 10px; color: var(--brown); }
      .codebox .code { position: absolute; left: 0; right: 0; top: 74px; font-size: 140px; line-height: 1; letter-spacing: 4px; white-space: nowrap; }
      .codebox .sub { position: absolute; left: 0; right: 0; bottom: 20px; font-family: "Crimson Pro", serif; font-style: italic; font-weight: 600; font-size: 40px; color: var(--brown); }
      .bimg { position: absolute; object-fit: contain; filter: drop-shadow(0 30px 26px rgba(0, 0, 0, 0.5)); }
      .step { position: absolute; top: 300px; width: 540px; height: 560px; border-radius: 36px; background: rgba(61, 5, 12, 0.6); border: 5px solid var(--gold); box-shadow: 0 24px 44px rgba(0,0,0,.45); text-align: center; }
      .step .n { position: absolute; left: 50%; top: -70px; margin-left: -70px; width: 140px; height: 140px; border-radius: 50%; background: radial-gradient(circle at 40% 35%, #fff3c4 0%, var(--yellow) 40%, var(--gold-2) 100%); border: 7px solid var(--noel-4); color: var(--noel-2); font-size: 110px; line-height: 136px; }
      .step .ic { margin-top: 100px; font-size: 130px; line-height: 1; }
      .step .tt { margin: 26px 30px 0; font-size: 64px; line-height: 1; }
      .step .st { margin: 18px 30px 0; font-family: "Crimson Pro", serif; font-style: italic; font-weight: 600; font-size: 40px; line-height: 1.15; color: var(--yellow); }
      .ex { position: absolute; top: 300px; width: 820px; height: 600px; }
      .strike { position: absolute; height: 12px; border-radius: 6px; background: var(--noel); transform-origin: 0 50%; }
"""
CODE = "GALZIN-BUCHE-2026"
CH = "".join(f'<span class="ch">{c}</span>' for c in CODE)


def cb(id_, left, top, w, h, sub, fs=140):
    return (f'<div class="codebox" id="{id_}" style="left: {left}px; top: {top}px; width: {w}px; height: {h}px"><div class="lab">CODE PROMO</div>'
            f'<div class="code" style="font-size: {fs}px">{CH}</div><div class="sub">{sub}</div></div>')


B = ["citron-pistache", "coeur-hiver", "creme-des-bois", "casse-noisette", "pavlova"]
row = "".join(f'<img class="bimg r" src="assets/img/{b}.png" alt="" style="left: {20 + i * 380}px; top: {660 if b != "pavlova" else 600}px; width: 360px; height: {280 if b != "pavlova" else 340}px" />' for i, b in enumerate(B))
oval = lambda id_, x, y, p, w=330, h=180, fs=92: f'<div class="oval" id="{id_}" style="left: {x}px; top: {y}px; width: {w}px; height: {h}px; line-height: {h - 14}px; font-size: {fs}px">{p}<small>&nbsp;€</small></div>'

body = f"""
      <div class="scene" id="s1" style="visibility: visible">
        <img id="lg" src="assets/img/galzin-logo.png" alt="Galzin" style="position: absolute; left: 860px; top: 70px; width: 200px; height: 200px; filter: drop-shadow(0 14px 24px rgba(0,0,0,.5))" />
        <div class="center h" id="t1" style="top: 290px; font-size: 120px; letter-spacing: 4px">PRÉCOMMANDEZ</div>
        <div class="center" style="top: 400px"><span class="h gold" id="t2" style="display: inline-block; font-size: 190px; letter-spacing: 4px">VOTRE BÛCHE DE NOËL</span></div>
        {row}
      </div>
      <div class="scene" id="s2">
        <div class="h gold" id="m10" style="position: absolute; left: 90px; top: 130px; font-size: 440px">-10&nbsp;%</div>
        <div class="h" id="m1" style="position: absolute; left: 1010px; top: 190px; font-size: 120px">SUR LES BÛCHES</div>
        <div class="h" id="m2" style="position: absolute; left: 1010px; top: 310px; font-size: 120px; color: var(--yellow)">DE NOËL</div>
        <div class="serif" id="m3" style="position: absolute; left: 1014px; top: 450px; width: 840px; font-size: 54px; font-style: italic; font-weight: 600; line-height: 1.2">en précommande sur www.galzin.fr, avec le code promo :</div>
        {cb("cb1", 210, 640, 1500, 300, "à saisir dans votre panier, sur le site internet galzin.fr")}
      </div>
      <div class="scene" id="s3">
        <div class="center h" id="h3" style="top: 70px; font-size: 140px; letter-spacing: 4px">COMMENT <span class="gold">FAIRE ?</span></div>
        <div class="step" id="st1" style="left: 70px"><div class="n">1</div><div class="ic">🌐</div><div class="h tt">RENDEZ-VOUS SUR</div><div class="h tt" style="color: var(--yellow); margin-top: 6px">WWW.GALZIN.FR</div></div>
        <div class="step" id="st2" style="left: 690px"><div class="n">2</div><div class="ic">🛒</div><div class="h tt">CHOISISSEZ VOTRE BÛCHE</div><div class="st">et ajoutez-la au panier</div></div>
        <div class="step" id="st3" style="left: 1310px"><div class="n">3</div><div class="ic">🏷️</div><div class="h tt">SAISISSEZ LE CODE</div><div class="h tt" style="color: var(--yellow); font-size: 56px; margin-top: 10px">GALZIN-BUCHE-2026</div><div class="st">et profitez de -10 % !</div></div>
      </div>
      <div class="scene" id="s4">
        <div class="center h" id="h4" style="top: 70px; font-size: 130px; letter-spacing: 4px">AVEC LE CODE, <span class="gold">C'EST -10 %</span></div>
        <div class="ex" id="ex1" style="left: 80px">
          <img class="bimg" src="assets/img/coeur-hiver.png" alt="" style="left: 40px; top: 0; width: 560px; height: 360px" />
          <div class="center serif" style="top: 360px; font-size: 54px">Bûche Prestige</div>
          {oval("o1", 40, 440, "27,50", 300, 160, 80)}<div class="strike" id="k1" style="left: 50px; top: 520px; width: 290px"></div>
          <div class="h" id="n1" style="position: absolute; left: 400px; top: 440px; font-size: 140px; color: var(--yellow)">24,75&nbsp;€</div>
        </div>
        <div class="ex" id="ex2" style="left: 1020px">
          <img class="bimg" src="assets/img/pavlova.png" alt="" style="left: 120px; top: -20px; width: 400px; height: 390px" />
          <div class="center serif" style="top: 360px; font-size: 54px">Bûche glacée Pavlova</div>
          {oval("o2", 40, 440, "28,90", 300, 160, 80)}<div class="strike" id="k2" style="left: 50px; top: 520px; width: 290px"></div>
          <div class="h" id="n2" style="position: absolute; left: 400px; top: 440px; font-size: 140px; color: var(--yellow)">26,01&nbsp;€</div>
        </div>
      </div>
      <div class="scene" id="s5">
        <div id="cal" style="position: absolute; left: 180px; top: 170px; width: 520px; height: 560px; border-radius: 40px; background: var(--cream); box-shadow: 0 0 0 8px var(--gold), 0 30px 60px rgba(0,0,0,.5); overflow: hidden; text-align: center">
          <div style="height: 130px; background: var(--noel); color: var(--cream); font-size: 90px; line-height: 140px; letter-spacing: 6px">DÉCEMBRE</div>
          <div style="font-size: 320px; line-height: 1; color: var(--noel-2); margin-top: 16px">18</div>
          <div style="font-size: 80px; color: var(--brown)">VENDREDI</div>
        </div>
        <div class="h" id="d1" style="position: absolute; left: 790px; top: 170px; font-size: 100px">OFFRE VALABLE DÈS MAINTENANT</div>
        <div class="h gold" id="d2" style="position: absolute; left: 790px; top: 280px; font-size: 150px">JUSQU'AU 18/12 INCLUS</div>
        <div id="d3" style="position: absolute; left: 790px; top: 470px"><span class="h" style="display: inline-block; padding: 14px 40px 8px; border-radius: 999px; background: linear-gradient(180deg, var(--noel) 0%, var(--noel-2) 100%); border: 4px solid var(--gold); font-size: 60px; letter-spacing: 2px; text-shadow: none">⚠ UNIQUEMENT SUR LE SITE INTERNET</span></div>
        <div id="d4" style="position: absolute; left: 790px; top: 620px; width: 960px; height: 170px; border-radius: 999px; background: var(--brown-2); border: 5px solid var(--gold); box-shadow: 0 12px 24px rgba(0,0,0,.4)">
          <div class="h" style="position: absolute; left: 40px; top: 22px; font-size: 140px; line-height: 1; color: var(--yellow); text-shadow: none">+5%</div>
          <div class="serif" style="position: absolute; left: 290px; top: 34px; font-size: 46px; line-height: 1.12">toujours crédités en plus<br />sur votre <span style="color: var(--yellow)">carte de fidélité</span></div>
        </div>
      </div>
      <div class="scene" id="s6">
        <div id="qrc" style="position: absolute; left: 150px; top: 150px; width: 580px; height: 730px; border-radius: 40px; background: var(--cream); border: 8px solid var(--green); box-shadow: 0 0 0 6px var(--gold), 0 30px 60px rgba(0,0,0,.5); overflow: hidden; text-align: center">
          <div style="height: 120px; background: var(--noel-2); color: var(--cream); font-size: 76px; line-height: 128px; letter-spacing: 4px">SCANNEZ-MOI</div>
          <img src="assets/img/qr-galzin.png" alt="QR code galzin.fr" style="display: block; margin: 24px auto 0; width: 480px; height: 480px" />
          <div style="font-family: 'Crimson Pro'; font-style: italic; font-weight: 600; font-size: 44px; color: var(--brown)">pour commander sur galzin.fr</div>
        </div>
        <img id="elg" src="assets/img/galzin-logo.png" alt="" style="position: absolute; left: 1215px; top: 60px; width: 170px; height: 170px" />
        <div class="h" id="e1" style="position: absolute; left: 820px; right: 60px; top: 260px; text-align: center; font-size: 110px">PRÉCOMMANDEZ À <span class="gold">-10&nbsp;%</span></div>
        <div class="center" id="e2" style="left: 820px; right: 60px; top: 395px"><span style="display: inline-block; padding: 18px 70px 10px; border-radius: 999px; background: linear-gradient(180deg, #fff3c4 0%, var(--yellow) 50%, var(--gold-2) 100%); border: 6px solid var(--noel-4); color: var(--noel-2); font-size: 96px; letter-spacing: 4px; box-shadow: 0 16px 30px rgba(0,0,0,.4)">WWW.GALZIN.FR</span></div>
        {cb("cb2", 840, 570, 1000, 270, "jusqu'au vendredi 18 décembre inclus", 112)}
      </div>
      <div class="center serif" id="legal2" style="top: 1010px; font-size: 26px; font-style: italic; font-weight: 600; opacity: 0.8">Code GALZIN-BUCHE-2026 : -10 % sur les bûches de Noël commandées sur galzin.fr jusqu'au vendredi 18/12/2026 inclus · Photos non contractuelles</div>
"""

T = """
      const typeCode = (box, t0, t1) => { const ch = document.querySelectorAll(box + " .ch"); tl.set(ch, { autoAlpha: 0 }, 0);
        ch.forEach((c, i) => tl.fromTo(c, { autoAlpha: 0, y: -30 }, { autoAlpha: 1, y: 0, duration: 0.12, ease: "back.out(3)" }, t0 + ((t1 - t0) * i) / ch.length)); };
      const pop = (sel, t, from) => tl.fromTo(sel, Object.assign({ autoAlpha: 0, scale: 0.5 }, from || {}), { autoAlpha: 1, scale: 1, x: 0, y: 0, rotation: 0, duration: 0.5, ease: "back.out(1.8)" }, t);
      const rise = (sel, t) => tl.fromTo(sel, { autoAlpha: 0, y: 40 }, { autoAlpha: 1, y: 0, duration: 0.45, ease: "power3.out" }, t);
      const out = (id, t) => { tl.to(id, { autoAlpha: 0, duration: 0.35 }, t); };
      tl.fromTo("#legal2", { autoAlpha: 0 }, { autoAlpha: 0.8, duration: 0.6 }, 1.5);
      // S1 0 → 6.3  Précommandez votre bûche de Noël
      pop("#lg", 0.2, { rotation: -20 }); rise("#t1", 0.6); pop("#t2", 1.0);
      tl.fromTo("#s1 .r", { autoAlpha: 0, y: -400 }, { autoAlpha: 1, y: 0, duration: 0.7, stagger: 0.25, ease: "bounce.out" }, 1.8);
      tl.to("#s1 .r", { y: -16, duration: 0.6, yoyo: true, repeat: 3, stagger: 0.15, ease: "sine.inOut" }, 3.6);
      out("#s1", 5.9); tl.set("#s1", { visibility: "hidden" }, 6.3);
      // S2 6.3 → 14.3  -10 % + le code
      show("#s2", 6.3, 14.35);
      tl.fromTo("#m10", { autoAlpha: 0, scale: 2.4, rotation: -14 }, { autoAlpha: 1, scale: 1, rotation: -4, duration: 0.45, ease: "power4.in" }, 6.4);
      tl.to("#m10", { scale: 1.05, duration: 0.18, yoyo: true, repeat: 1 }, 6.9);
      tl.fromTo("#m1", { autoAlpha: 0, x: 120 }, { autoAlpha: 1, x: 0, duration: 0.45, ease: "power3.out" }, 7.2);
      tl.fromTo("#m2", { autoAlpha: 0, x: 120 }, { autoAlpha: 1, x: 0, duration: 0.45, ease: "power3.out" }, 7.5);
      rise("#m3", 8.2);
      tl.fromTo("#cb1", { autoAlpha: 0, scale: 0.7 }, { autoAlpha: 1, scale: 1, duration: 0.5, ease: "back.out(1.6)" }, 9.0);
      typeCode("#cb1", 9.4, 11.0);
      tl.to("#cb1", { scale: 1.03, duration: 0.2, yoyo: true, repeat: 1 }, 11.4);
      out("#s2", 13.95);
      // S3 14.35 → 24.0  Comment faire ?
      show("#s3", 14.35, 24.05);
      pop("#h3", 14.4);
      [["#st1", 15.0], ["#st2", 17.0], ["#st3", 19.0]].forEach(([s, t]) => {
        tl.fromTo(s, { autoAlpha: 0, y: 300 }, { autoAlpha: 1, y: 0, duration: 0.55, ease: "back.out(1.3)" }, t);
        tl.fromTo(s + " .n", { scale: 0, rotation: -90 }, { scale: 1, rotation: 0, duration: 0.45, ease: "back.out(2)" }, t + 0.3);
        tl.to(s, { scale: 1.04, duration: 0.25, yoyo: true, repeat: 1 }, t + 1.0);
      });
      out("#s3", 23.65);
      // S4 24.05 → 32.0  Exemples de prix
      show("#s4", 24.05, 32.05);
      pop("#h4", 24.1);
      [["1", 24.6], ["2", 27.0]].forEach(([i, t]) => {
        tl.fromTo("#ex" + i + " img", { autoAlpha: 0, y: 300 }, { autoAlpha: 1, y: 0, duration: 0.55, ease: "back.out(1.3)" }, t);
        tl.fromTo("#ex" + i + " .serif", { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.4 }, t + 0.4);
        tl.fromTo("#o" + i, { autoAlpha: 0, scale: 0.2, rotation: -60 }, { autoAlpha: 1, scale: 1, rotation: -6, duration: 0.5, ease: "back.out(1.7)" }, t + 0.7);
        tl.fromTo("#k" + i, { autoAlpha: 0, scaleX: 0, rotation: -8 }, { autoAlpha: 1, scaleX: 1, rotation: -8, duration: 0.35, ease: "power2.out" }, t + 1.4);
        tl.fromTo("#n" + i, { autoAlpha: 0, scale: 2.2, rotation: -20 }, { autoAlpha: 1, scale: 1, rotation: -4, duration: 0.4, ease: "power4.in" }, t + 1.8);
      });
      out("#s4", 31.65);
      // S5 32.05 → 38.6  Validité + site uniquement + fidélité
      show("#s5", 32.05, 38.65);
      tl.fromTo("#cal", { autoAlpha: 0, y: 300, rotation: 10 }, { autoAlpha: 1, y: 0, rotation: -3, duration: 0.6, ease: "back.out(1.5)" }, 32.1);
      rise("#d1", 32.4); pop("#d2", 32.9);
      pop("#d3", 34.0, { y: 30 });
      tl.fromTo("#d4", { autoAlpha: 0, x: 400 }, { autoAlpha: 1, x: 0, duration: 0.55, ease: "back.out(1.4)" }, 35.2);
      out("#s5", 38.25);
      // S6 38.65 → 45  QR code + code (long hold to scan)
      show("#s6", 38.65, D + 1);
      tl.fromTo("#qrc", { autoAlpha: 0, y: 300, rotation: -8 }, { autoAlpha: 1, y: 0, rotation: -2, duration: 0.6, ease: "back.out(1.4)" }, 38.7);
      pop("#elg", 38.8, { rotation: -20 }); pop("#e1", 39.1); pop("#e2", 39.5, { y: 40 });
      tl.fromTo("#cb2", { autoAlpha: 0, y: 120 }, { autoAlpha: 1, y: 0, duration: 0.5, ease: "back.out(1.5)" }, 39.9);
      typeCode("#cb2", 40.3, 41.5);
      tl.to("#e2", { scale: 1.05, duration: 0.2, yoyo: true, repeat: 3 }, 42.0);
      tl.to("#qrc", { rotation: 1, duration: 0.6, yoyo: true, repeat: 1, ease: "sine.inOut" }, 42.6);
      tl.to("#fade", { autoAlpha: 1, duration: 0.6, ease: "power1.in" }, D - 0.6);
      window.__timelines = window.__timelines || {};
      window.__timelines["main"] = tl;
      tl.seek(0);
"""
tail_html = """      <img id="logo-corner" src="assets/img/galzin-logo.png" alt="" style="display: none" />
      <div id="legal" style="display: none"></div>
      <svg id="garland" viewBox="0 0 1920 110"></svg>
      <div id="fade"></div>
"""
html = f"""<!doctype html>
<html lang="fr">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1920, height=1080" />
    <script src="assets/vendor/gsap.min.js"></script>
    <style>{css}{extra_css}    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="45" data-fps="30" data-width="1920" data-height="1080">
{bg_html}{body}{tail_html}    </div>
    <script>
      const D = 45;
{js_bg}{amb}{T}    </script>
  </body>
</html>
"""
open(os.path.join(PRJ, "index.html"), "w").write(html)
print("ok")
