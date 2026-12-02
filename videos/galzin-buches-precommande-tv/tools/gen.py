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
      <div class="scene" id="s6">
        <div id="qrc" style="position: absolute; left: 150px; top: 150px; width: 580px; height: 730px; border-radius: 40px; background: var(--cream); border: 8px solid var(--green); box-shadow: 0 0 0 6px var(--gold), 0 30px 60px rgba(0,0,0,.5); overflow: hidden; text-align: center">
          <div style="height: 120px; background: var(--noel-2); color: var(--cream); font-size: 76px; line-height: 128px; letter-spacing: 4px">SCANNEZ-MOI</div>
          <img src="assets/img/qr-galzin.png" alt="QR code galzin.fr" style="display: block; margin: 24px auto 0; width: 480px; height: 480px" />
          <div style="font-family: 'Crimson Pro'; font-style: italic; font-weight: 600; font-size: 44px; color: var(--brown)">pour commander sur galzin.fr</div>
        </div>
        <img id="elg" src="assets/img/galzin-logo.png" alt="" style="position: absolute; left: 1215px; top: 60px; width: 170px; height: 170px" />
        <div class="h" id="e1" style="position: absolute; left: 820px; right: 60px; top: 260px; text-align: center; font-size: 110px">PRÉCOMMANDEZ À <span class="gold">-10&nbsp;%</span></div>
        <div class="center" id="e2" style="left: 820px; right: 60px; top: 395px"><span style="display: inline-block; padding: 18px 70px 10px; border-radius: 999px; background: linear-gradient(180deg, #fff3c4 0%, var(--yellow) 50%, var(--gold-2) 100%); border: 6px solid var(--noel-4); color: var(--noel-2); font-size: 96px; letter-spacing: 4px; box-shadow: 0 16px 30px rgba(0,0,0,.4)">WWW.GALZIN.FR</span></div>
        {cb("cb2", 840, 570, 1000, 270, "jusqu'au 18 décembre · uniquement sur galzin.fr", 112)}
      </div>
      <div class="center serif" id="legal2" style="top: 1010px; font-size: 26px; font-style: italic; font-weight: 600; opacity: 0.8">Photos non contractuelles</div>
"""

T = """
      const typeCode = (box, t0, t1) => { const ch = document.querySelectorAll(box + " .ch"); tl.set(ch, { autoAlpha: 0 }, 0);
        ch.forEach((c, i) => tl.fromTo(c, { autoAlpha: 0, y: -30 }, { autoAlpha: 1, y: 0, duration: 0.12, ease: "back.out(3)" }, t0 + ((t1 - t0) * i) / ch.length)); };
      const pop = (sel, t, from) => tl.fromTo(sel, Object.assign({ autoAlpha: 0, scale: 0.5 }, from || {}), { autoAlpha: 1, scale: 1, x: 0, y: 0, rotation: 0, duration: 0.5, ease: "back.out(1.8)" }, t);
      const rise = (sel, t) => tl.fromTo(sel, { autoAlpha: 0, y: 40 }, { autoAlpha: 1, y: 0, duration: 0.45, ease: "power3.out" }, t);
      const out = (id, t) => { tl.to(id, { autoAlpha: 0, duration: 0.35 }, t); };
      tl.fromTo("#legal2", { autoAlpha: 0 }, { autoAlpha: 0.8, duration: 0.6 }, 1.5);
      // S1 0 → 8.0  Précommandez votre bûche de Noël
      pop("#lg", 0.3, { rotation: -20 }); rise("#t1", 0.8); pop("#t2", 1.3);
      tl.fromTo("#s1 .r", { autoAlpha: 0, y: -400 }, { autoAlpha: 1, y: 0, duration: 0.7, stagger: 0.3, ease: "bounce.out" }, 2.2);
      tl.to("#s1 .r", { y: -16, duration: 0.7, yoyo: true, repeat: 3, stagger: 0.15, ease: "sine.inOut" }, 4.4);
      out("#s1", 7.6); tl.set("#s1", { visibility: "hidden" }, 8.0);
      // S2 8.0 → 22  -10 % · site · code · QR (long hold to scan)
      show("#s6", 8.0, D + 1);
      tl.fromTo("#qrc", { autoAlpha: 0, y: 300, rotation: -8 }, { autoAlpha: 1, y: 0, rotation: -2, duration: 0.6, ease: "back.out(1.4)" }, 8.05);
      pop("#elg", 8.25, { rotation: -20 }); pop("#e1", 8.55); pop("#e2", 9.0, { y: 40 });
      tl.fromTo("#cb2", { autoAlpha: 0, y: 120 }, { autoAlpha: 1, y: 0, duration: 0.5, ease: "back.out(1.5)" }, 9.5);
      typeCode("#cb2", 9.9, 11.4);
      tl.to("#e1", { scale: 1.05, duration: 0.2, yoyo: true, repeat: 1 }, 12.0);
      tl.to("#e2", { scale: 1.05, duration: 0.2, yoyo: true, repeat: 3 }, 13.0);
      tl.to("#cb2", { scale: 1.03, duration: 0.25, yoyo: true, repeat: 3 }, 16.0);
      tl.to("#qrc", { rotation: 1, duration: 0.8, yoyo: true, repeat: 3, ease: "sine.inOut" }, 14.5);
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
    <div id="root" data-composition-id="main" data-start="0" data-duration="22" data-fps="30" data-width="1920" data-height="1080">
{bg_html}{body}{tail_html}    </div>
    <script>
      const D = 22;
{js_bg}{amb}{T}    </script>
  </body>
</html>
"""
open(os.path.join(PRJ, "index.html"), "w").write(html)
print("ok")
