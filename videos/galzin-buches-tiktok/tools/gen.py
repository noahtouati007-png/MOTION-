# Generates the 6 vertical TikToks of the "Bûches de Noël 2026" series (promo code GALZIN-BUCHE-2026).
# python3 tools/gen.py   → writes index.html in each project folder (../galzin-buche*-tiktok)
import json
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))  # videos/
BASE = os.path.join(ROOT, "galzin-buches-tiktok")
CODE = "GALZIN-BUCHE-2026"

CSS = r"""
      @font-face { font-family: "Bebas Neue"; src: url("assets/fonts/bebas-neue-latin-400-normal.woff2") format("woff2"); font-weight: 400; }
      @font-face { font-family: "Crimson Pro"; src: url("assets/fonts/crimson-pro-latin-600-italic.woff2") format("woff2"); font-weight: 600; font-style: italic; }
      @font-face { font-family: "Crimson Pro"; src: url("assets/fonts/crimson-pro-latin-700-normal.woff2") format("woff2"); font-weight: 700; }
      @font-face { font-family: "Dancing Script"; src: url("assets/fonts/dancing-script-latin-700-normal.woff2") format("woff2"); font-weight: 700; }
      /* THEME — Galzin Christmas leaflet: red sunburst, gold, copper price ovals */
      :root {
        --brown: #5c2e15; --brown-2: #3b1f0e; --cream: #fdf0e2; --gold: #c99a4a; --gold-2: #e3a35a; --yellow: #ffcc4d;
        --cu-1: #8a4a1c; --cu-2: #d89d58; --cu-3: #f1c680; --green: #1f6b3a; --green-2: #124a27;
        --noel: #c8162f; --noel-2: #8e0d1c; --noel-3: #5a0812; --noel-4: #3d050c;
      }
      * { margin: 0; padding: 0; box-sizing: border-box; }
      html, body { width: 1080px; height: 1920px; overflow: hidden; background: var(--noel-4); }
      #root { position: relative; width: 100%; height: 100%; overflow: hidden; font-family: "Bebas Neue", sans-serif; color: var(--cream);
        background: radial-gradient(ellipse at 50% 42%, var(--noel) 0%, var(--noel-2) 50%, var(--noel-3) 85%, var(--noel-4) 100%); }
      #rays { position: absolute; left: 50%; top: 42%; width: 3600px; height: 3600px; margin: -1800px 0 0 -1800px;
        background: repeating-conic-gradient(rgba(255, 255, 255, 0.07) 0deg 7.5deg, rgba(255, 255, 255, 0) 7.5deg 15deg);
        -webkit-mask-image: radial-gradient(circle, #000 12%, transparent 55%); mask-image: radial-gradient(circle, #000 12%, transparent 55%); }
      #snow, #pines { position: absolute; inset: 0; pointer-events: none; }
      #garland { position: absolute; left: 0; top: 0; width: 1080px; height: 120px; }
      .flake { position: absolute; top: 0; border-radius: 50%; background: #fff; }
      #pines svg { position: absolute; left: 0; bottom: -6px; }
      .scene { position: absolute; inset: 0; visibility: hidden; }
      .center { position: absolute; left: 0; right: 0; text-align: center; }
      .h { font-family: "Bebas Neue", sans-serif; line-height: 0.9; text-shadow: 0 8px 0 var(--noel-4), 0 14px 30px rgba(0, 0, 0, 0.45); }
      .gold { background: linear-gradient(180deg, #fff3c4 0%, var(--yellow) 40%, var(--gold-2) 75%, var(--gold) 100%); -webkit-background-clip: text; background-clip: text;
        color: transparent; filter: drop-shadow(0 8px 0 var(--noel-4)) drop-shadow(0 14px 24px rgba(0, 0, 0, 0.45)); text-shadow: none; padding-top: 0.14em; margin-top: -0.14em; }
      .script { font-family: "Dancing Script", cursive; font-weight: 700; color: var(--yellow); text-shadow: 0 4px 12px rgba(0, 0, 0, 0.4); }
      .serif { font-family: "Crimson Pro", serif; font-weight: 700; }
      .it { font-family: "Crimson Pro", serif; font-style: italic; font-weight: 600; }
      .name { font-family: "Crimson Pro", serif; font-weight: 700; color: var(--cream); text-shadow: 0 6px 0 var(--noel-4), 0 12px 26px rgba(0, 0, 0, 0.45); white-space: nowrap; }
      .pill { display: inline-block; padding: 16px 44px 10px; border-radius: 999px; background: linear-gradient(180deg, var(--green) 0%, var(--green-2) 100%);
        border: 4px solid var(--gold); font-family: "Bebas Neue", sans-serif; letter-spacing: 3px; color: var(--cream); box-shadow: 0 10px 24px rgba(0, 0, 0, 0.35); white-space: nowrap; }
      .pill.red { background: linear-gradient(180deg, var(--noel) 0%, var(--noel-2) 100%); }
      .pill.goldbg { background: linear-gradient(180deg, #fff3c4 0%, var(--yellow) 50%, var(--gold-2) 100%); color: var(--noel-2); border-color: var(--noel-4); }
      .oval { position: absolute; width: 340px; height: 190px; border-radius: 50%; text-align: center; font-family: "Crimson Pro", serif; font-weight: 700;
        background: linear-gradient(135deg, var(--cu-1) 0%, var(--cu-2) 38%, var(--cu-3) 55%, var(--cu-2) 72%, var(--cu-1) 100%);
        border: 7px solid var(--brown-2); box-shadow: 0 16px 30px rgba(0, 0, 0, 0.45), inset 0 4px 10px rgba(255, 255, 255, 0.35);
        color: var(--brown-2); font-size: 96px; line-height: 176px; letter-spacing: -1px; }
      .oval small { font-size: 60px; }
      .bimg { position: absolute; object-fit: contain; filter: drop-shadow(0 34px 30px rgba(0, 0, 0, 0.5)); }
      .codebox { position: absolute; left: 60px; width: 960px; height: 230px; border-radius: 30px; background: var(--cream); border: 6px dashed var(--noel);
        box-shadow: 0 0 0 8px var(--cream), 0 0 0 14px var(--gold), 0 30px 50px rgba(0, 0, 0, 0.45); text-align: center; color: var(--noel-2); }
      .codebox .lab { position: absolute; left: 0; right: 0; top: 14px; font-size: 46px; letter-spacing: 8px; color: var(--brown); }
      .codebox .code { position: absolute; left: 0; right: 0; top: 66px; font-size: 118px; line-height: 1; letter-spacing: 3px; white-space: nowrap; }
      .codebox .sub { position: absolute; left: 0; right: 0; top: 184px; font-family: "Crimson Pro", serif; font-style: italic; font-weight: 600; font-size: 34px; color: var(--brown); }
      .badge { position: absolute; border-radius: 50%; text-align: center; background: radial-gradient(circle at 40% 35%, #fff3c4 0%, var(--yellow) 40%, var(--gold-2) 100%);
        border: 8px solid var(--noel-4); color: var(--noel-2); box-shadow: 0 12px 24px rgba(0, 0, 0, 0.45); }
      .arrow { position: absolute; width: 90px; height: 100px; }
      #fade { position: absolute; inset: 0; background: var(--noel-4); }
"""

ARROW = '<svg class="arrow" id="{id}" style="left: {x}px; top: {y}px" viewBox="0 0 100 110"><path d="M50 6 V90 M14 58 L50 96 L86 58" fill="none" stroke="{c}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round" /></svg>'


def codebox(id_, top, sub="sur galzin.fr · jusqu'au vendredi 18 décembre inclus"):
    chars = "".join(f'<span class="ch">{c}</span>' for c in CODE)
    return (f'<div class="codebox" id="{id_}" style="top: {top}px"><div class="lab">CODE PROMO</div>'
            f'<div class="code">{chars}</div><div class="sub">{sub}</div></div>')


COMMON_JS = r"""
      let seed = SEED;
      const rand = () => ((seed = (seed * 16807) % 2147483647) - 1) / 2147483646;
      const SVGNS = "http://www.w3.org/2000/svg";
      const el = (tag, attrs, parent) => { const n = document.createElementNS(SVGNS, tag); for (const k in attrs) n.setAttribute(k, attrs[k]); if (parent) parent.appendChild(n); return n; };
      const snowEl = document.getElementById("snow");
      const flakes = [];
      for (let i = 0; i < 90; i++) {
        const f = document.createElement("div"); f.className = "flake";
        const s = 5 + rand() * 10; f.style.width = f.style.height = s + "px";
        f.style.left = Math.round(rand() * 1080) + "px"; f.style.opacity = (0.35 + rand() * 0.5).toFixed(2);
        snowEl.appendChild(f); flakes.push({ el: f, dur: 9 + rand() * 9, off: rand(), drift: -60 + rand() * 120 });
      }
      const pinesSvg = el("svg", { width: 1080, height: 170, viewBox: "0 0 1080 170" }, document.getElementById("pines"));
      for (let x = -20; x < 1100; x += 60 + Math.round(rand() * 30)) { const h = 80 + rand() * 80, w = h * 0.62;
        el("path", { d: `M${x} 170 L${x + w / 2} ${170 - h} L${x + w} 170 Z`, fill: rand() > 0.5 ? "#1f6b3a" : "#124a27" }, pinesSvg); }
      const G = document.getElementById("garland");
      el("path", { d: "M-20 24 Q135 94 270 34 Q405 94 540 34 Q675 94 810 34 Q945 94 1100 24", fill: "none", stroke: "#2a1d14", "stroke-width": 3 }, G);
      const gBulbs = []; const cols = ["#ffcc4d", "#e2132b", "#3fae5a", "#fdf0e2"];
      for (let i = 0; i < 20; i++) { const x = (i + 0.5) * 54; const y = 34 + Math.sin(((x % 270) / 270) * Math.PI) * 30; gBulbs.push(el("circle", { cx: x, cy: y + 10, r: 9, fill: cols[i % 4] }, G)); }

      const tl = gsap.timeline({ paused: true });
      const show = (id, t0, t1) => { tl.set(id, { visibility: "visible" }, t0); tl.set(id, { visibility: "hidden" }, t1); };
      const pop = (sel, t, from) => tl.fromTo(sel, Object.assign({ autoAlpha: 0, scale: 0.5 }, from || {}), { autoAlpha: 1, scale: 1, x: 0, y: 0, rotation: 0, duration: 0.45, ease: "back.out(1.8)" }, t);
      const rise = (sel, t) => tl.fromTo(sel, { autoAlpha: 0, y: 50 }, { autoAlpha: 1, y: 0, duration: 0.4, ease: "power3.out" }, t);
      const slam = (sel, t, rot) => tl.fromTo(sel, { autoAlpha: 0, scale: 2.4, rotation: -30 }, { autoAlpha: 1, scale: 1, rotation: rot || -6, duration: 0.32, ease: "power4.in" }, t);
      const write = (sel, t, d) => tl.fromTo(sel, { autoAlpha: 0, clipPath: "inset(0% 100% 0% 0%)" }, { autoAlpha: 1, clipPath: "inset(0% 0% 0% 0%)", duration: d || 0.6, ease: "power1.inOut" }, t);
      // types the promo code: groups = [[from, to, t0, t1], ...] character index ranges
      const typeCode = (box, groups) => { const ch = document.querySelectorAll(box + " .ch"); tl.set(ch, { autoAlpha: 0 }, 0);
        groups.forEach(([a, b, t0, t1]) => { for (let i = a; i < b; i++) tl.fromTo(ch[i], { autoAlpha: 0, y: -30 }, { autoAlpha: 1, y: 0, duration: 0.12, ease: "back.out(3)" }, t0 + ((t1 - t0) * (i - a)) / Math.max(1, b - a)); }); };
      tl.fromTo("#rays", { rotation: 0 }, { rotation: 40, duration: D, ease: "none" }, 0);
      flakes.forEach((f) => { const ft = gsap.timeline({ repeat: Math.ceil(D / f.dur) + 1 }); ft.fromTo(f.el, { y: -20, x: 0 }, { y: 1940, x: f.drift, duration: f.dur, ease: "none" });
        const t0 = f.off * f.dur; tl.add(ft.tweenFromTo(t0, t0 + D, { ease: "none" }), 0); });
      gBulbs.forEach((b, i) => tl.to(b, { opacity: 0.35, duration: 0.45, yoyo: true, repeat: Math.floor(D / 0.9) * 2 - 1, ease: "sine.inOut" }, (i % 3) * 0.3));
      tl.fromTo("#fade", { autoAlpha: 1 }, { autoAlpha: 0, duration: 0.35 }, 0);
"""


def page(D, seed, body, timeline):
    return f"""<!doctype html>
<html lang="fr">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/vendor/gsap.min.js"></script>
    <style>{CSS}    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-fps="30" data-width="1080" data-height="1920">
      <div id="rays"></div>
      <div id="snow"></div>
      <div id="pines"></div>
{body}
      <svg id="garland" viewBox="0 0 1080 120"></svg>
      <div id="fade"></div>
    </div>
    <script>
      const D = {D};{COMMON_JS.replace("SEED", str(seed))}
{timeline}
      tl.to("#fade", {{ autoAlpha: 1, duration: 0.5, ease: "power1.in" }}, D - 0.5);
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
"""


BUCHES = {
    "citron-pistache": dict(name="Citron-Pistache", img="citron-pistache.png", desc="toute fraîche"),
    "coeur-hiver": dict(name="Cœur d'Hiver", img="coeur-hiver.png", desc="aux fruits rouges"),
    "creme-des-bois": dict(name="Crème des bois", img="creme-des-bois.png", desc="au marron · sans gluten"),
    "casse-noisette": dict(name="Casse-Noisette", img="casse-noisette.png", desc="praliné & chocolat au lait"),
}

# ───────────────────────── 1. PROMO (voice take B, +0.40 s) ─────────────────────────
def promo():
    D = 53.5
    b = BUCHES
    body = f"""
      <div class="scene" id="s1" style="visibility: visible">
        <img id="s1-logo" src="assets/img/galzin-logo.png" alt="Galzin" style="position: absolute; left: 420px; top: 150px; width: 240px; height: 240px; filter: drop-shadow(0 14px 24px rgba(0,0,0,.5))" />
        <div class="center h" id="s1-t1" style="top: 430px; font-size: 150px">NOS BÛCHES</div>
        <div class="center" style="top: 560px"><span class="h gold" id="s1-t2" style="display: inline-block; font-size: 190px">DE NOËL</span></div>
        <div class="center script" id="s1-t3" style="top: 760px; font-size: 100px">sont arrivées !</div>
        <img class="bimg" id="s1-b1" src="assets/img/citron-pistache.png" alt="" style="left: 20px; top: 930px; width: 520px; height: 380px" />
        <img class="bimg" id="s1-b2" src="assets/img/coeur-hiver.png" alt="" style="left: 540px; top: 930px; width: 520px; height: 380px" />
        <img class="bimg" id="s1-b3" src="assets/img/creme-des-bois.png" alt="" style="left: 20px; top: 1250px; width: 520px; height: 380px" />
        <img class="bimg" id="s1-b4" src="assets/img/casse-noisette.png" alt="" style="left: 540px; top: 1250px; width: 520px; height: 380px" />
        <div class="center" id="s1-gift" style="top: 1050px; font-size: 300px; line-height: 1">🎁</div>
        <div class="center script" id="s1-cad" style="top: 1390px; font-size: 90px">un petit cadeau…</div>
      </div>
      <div class="scene" id="s2">
        <div class="center" style="top: 220px"><span class="h gold" id="s2-10" style="display: inline-block; font-size: 420px">-10&nbsp;%</span></div>
        <div class="center h" id="s2-t" style="top: 640px; font-size: 110px">SUR NOS BÛCHES</div>
        <div class="center" id="s2-pre" style="top: 770px"><span class="pill" style="font-size: 70px">EN PRÉCOMMANDE SUR GALZIN.FR</span></div>
        <div class="center serif" id="s2-av" style="top: 960px; font-size: 64px">avec le code :</div>
        {codebox("s2-code", 1060)}
      </div>
      <div class="scene" id="s3">
        <div class="center script" id="s3-k" style="top: 190px; font-size: 100px">Alors…</div>
        <div class="center h" id="s3-t" style="top: 320px; font-size: 130px">LAQUELLE VOUS<br /><span class="gold">FAIT CRAQUER ?</span></div>
""" + "".join(
        f"""        <div id="s3-{i}" style="position: absolute; inset: 0; visibility: hidden">
          <img class="bimg" src="assets/img/{v['img']}" alt="" style="left: 80px; top: 640px; width: 920px; height: 640px" />
          <div class="center name" style="top: 1290px; font-size: 120px">{v['name']}</div>
          <div class="center it" style="top: 1430px; font-size: 60px; color: var(--yellow)">{v['desc']}</div>
        </div>
""" for i, v in enumerate(b.values(), 1)) + f"""      </div>
      <div class="scene" id="s4">
        <div class="center h" id="s4-t" style="top: 220px; font-size: 140px">NOS BÛCHES<br /><span class="gold">PRESTIGE</span></div>
        <img class="bimg" id="s4-b1" src="assets/img/coeur-hiver.png" alt="" style="left: 60px; top: 560px; width: 560px; height: 420px" />
        <img class="bimg" id="s4-b2" src="assets/img/casse-noisette.png" alt="" style="left: 460px; top: 640px; width: 580px; height: 420px" />
        <div class="oval" id="s4-o" style="left: 370px; top: 1090px">27,50<small>&nbsp;€</small></div>
        <div id="s4-strike" style="position: absolute; left: 380px; top: 1178px; width: 320px; height: 12px; border-radius: 6px; background: var(--noel); transform-origin: 0 50%"></div>
        <div class="center" id="s4-new" style="top: 1310px"><span class="pill goldbg" style="font-size: 88px">24,75&nbsp;€ AVEC LE CODE</span></div>
        <div class="center it" id="s4-calc" style="top: 1450px; font-size: 40px">soit -10&nbsp;% sur une bûche Prestige à 27,50&nbsp;€</div>
      </div>
      <div class="scene" id="s5">
        <div class="center script" id="s5-k" style="top: 200px; font-size: 96px">Et retrouvez aussi…</div>
        <div class="center" id="s5-p1" style="top: 380px"><span class="pill red" style="font-size: 96px">NOS BÛCHES TRADITION</span></div>
        <div class="center" id="s5-p2" style="top: 550px"><span class="pill" style="font-size: 96px">NOS BÛCHES GLACÉES</span></div>
        <div class="center" id="s5-p3" style="top: 720px"><span class="pill red" style="font-size: 96px">NOS BÛCHETTES</span></div>
        <div class="center h" id="s5-site" style="top: 900px; font-size: 90px">SUR <span style="color: var(--yellow)">GALZIN.FR</span></div>
        <div class="badge" id="s5-m" style="left: 290px; top: 1060px; width: 500px; height: 500px">
          <div style="font-size: 200px; line-height: 1; margin-top: 110px">100%</div><div style="font-size: 120px; line-height: 1">MAISON</div>
        </div>
        <div class="center it" id="s5-chef" style="top: 1580px; font-size: 52px; color: var(--yellow)">fait par nos chefs pâtissiers</div>
      </div>
      <div class="scene" id="s6">
        <div class="center h" id="s6-t" style="top: 200px; font-size: 120px">CODE VALABLE<br />SUR <span class="gold">GALZIN.FR</span></div>
        <div id="s6-cal" style="position: absolute; left: 330px; top: 500px; width: 420px; height: 440px; border-radius: 34px; background: var(--cream); box-shadow: 0 0 0 6px var(--gold), 0 30px 60px rgba(0,0,0,.5); overflow: hidden; text-align: center">
          <div style="height: 110px; background: var(--noel); color: var(--cream); font-size: 70px; line-height: 118px; letter-spacing: 4px">DÉCEMBRE</div>
          <div style="font-size: 250px; line-height: 1; color: var(--noel-2); margin-top: 16px">18</div>
          <div style="font-size: 60px; color: var(--brown)">VENDREDI</div>
        </div>
        <div class="center h" id="s6-j" style="top: 980px; font-size: 90px">JUSQU'AU 18 DÉCEMBRE <span style="color: var(--yellow)">INCLUS</span></div>
        <div id="s6-fid" style="position: absolute; left: 90px; top: 1150px; width: 900px; height: 320px">
          <img src="assets/img/card.png" alt="" style="position: absolute; left: 0; top: 0; width: 470px; border-radius: 22px; transform: rotate(-6deg); box-shadow: 0 0 0 4px var(--gold), 0 24px 40px rgba(0,0,0,.5)" />
          <div class="h" style="position: absolute; left: 520px; top: 10px; font-size: 200px; color: var(--yellow)">+5%</div>
          <div class="serif" style="position: absolute; left: 520px; top: 200px; width: 400px; font-size: 40px; line-height: 1.1">toujours crédités sur votre carte de fidélité</div>
        </div>
      </div>
      <div class="scene" id="s7">
        <img id="s7-logo" src="assets/img/galzin-logo.png" alt="Galzin" style="position: absolute; left: 420px; top: 160px; width: 240px; height: 240px; filter: drop-shadow(0 14px 24px rgba(0,0,0,.5))" />
        <div class="center h" id="s7-t" style="top: 440px; font-size: 140px">À VOS <span class="gold">COMMANDES !</span></div>
        {codebox("s7-code", 640)}
        <div class="center" id="s7-desc" style="top: 940px"><span class="pill goldbg" style="font-size: 76px">CODE EN DESCRIPTION</span></div>
        {ARROW.format(id="s7-ar", x=495, y=1060, c="#ffcc4d")}
        <div class="center script" id="s7-jf" style="top: 1200px; font-size: 110px">Joyeuses fêtes !</div>
        <div class="center it" id="s7-legal" style="top: 1390px; left: 90px; right: 90px; font-size: 30px; line-height: 1.25; opacity: 0.85">Code GALZIN-BUCHE-2026 : -10&nbsp;% sur les bûches de Noël commandées sur galzin.fr, jusqu'au vendredi 18 décembre 2026 inclus. Photos non contractuelles.</div>
      </div>"""
    T = r"""
      // S1 0 → 5.1  « Les bûches de Noël Galzin sont arrivées ! Et cette année, on vous fait un petit cadeau… »
      tl.set("#s1", { visibility: "hidden" }, 5.1);
      pop("#s1-logo", 0.15, { rotation: -20 });
      rise("#s1-t1", 0.45); pop("#s1-t2", 0.95); write("#s1-t3", 1.9);
      ["#s1-b1", "#s1-b2", "#s1-b3", "#s1-b4"].forEach((s, i) => tl.fromTo(s, { autoAlpha: 0, y: 500, rotation: i % 2 ? 12 : -12 }, { autoAlpha: 1, y: 0, rotation: 0, duration: 0.55, ease: "back.out(1.3)" }, 0.5 + i * 0.15));
      tl.to(["#s1-b1", "#s1-b2", "#s1-b3", "#s1-b4"], { autoAlpha: 0, scale: 0.6, duration: 0.3, ease: "power2.in" }, 3.2);
      tl.fromTo("#s1-gift", { autoAlpha: 0, scale: 0.2, rotation: -30 }, { autoAlpha: 1, scale: 1, rotation: 0, duration: 0.5, ease: "back.out(2)" }, 3.5);
      tl.to("#s1-gift", { rotation: 8, duration: 0.12, yoyo: true, repeat: 5, ease: "sine.inOut" }, 4.0);
      write("#s1-cad", 4.0);
      tl.to("#s1", { autoAlpha: 0, scale: 1.1, duration: 0.25, ease: "power2.in" }, 4.95);

      // S2 5.1 → 13.9  « -10 % sur nos bûches, en précommande sur notre site ! Il suffit d'entrer le code : GALZIN-BUCHE-2026 »
      show("#s2", 5.1, 13.95);
      slam("#s2-10", 5.15, -4);
      tl.to("#s2-10", { scale: 1.06, duration: 0.14, yoyo: true, repeat: 1 }, 5.5);
      rise("#s2-t", 6.3); pop("#s2-pre", 7.0, { y: 40 });
      rise("#s2-av", 8.8);
      tl.fromTo("#s2-code", { autoAlpha: 0, scale: 0.7 }, { autoAlpha: 1, scale: 1, duration: 0.4, ease: "back.out(1.6)" }, 9.3);
      typeCode("#s2-code", [[0, 6, 10.16, 10.55], [6, 7, 10.7, 10.7], [7, 12, 11.25, 11.65], [12, 13, 11.82, 11.82], [13, 17, 12.36, 12.95]]);
      tl.to("#s2-code", { scale: 1.04, duration: 0.15, yoyo: true, repeat: 1 }, 13.2);
      tl.to("#s2", { autoAlpha: 0, duration: 0.22 }, 13.7);

      // S3 13.95 → 26.3  « Alors… laquelle vous fait craquer ? Citron-Pistache… Cœur d'Hiver… Crème des bois… Casse-Noisette ? »
      show("#s3", 13.9, 26.3);
      write("#s3-k", 13.95); pop("#s3-t", 14.35);
      const S3 = [15.85, 18.2, 20.45, 23.6];
      tl.to(["#s3-k", "#s3-t"], { y: -60, scale: 0.85, duration: 0.4, ease: "power2.inOut" }, 15.6);
      S3.forEach((t, i) => {
        const id = "#s3-" + (i + 1);
        tl.set(id, { visibility: "visible" }, t - 0.1);
        tl.fromTo(id + " img", { autoAlpha: 0, x: i % 2 ? 900 : -900, rotation: i % 2 ? 10 : -10 }, { autoAlpha: 1, x: 0, rotation: 0, duration: 0.45, ease: "power3.out" }, t - 0.1);
        tl.fromTo(id + " .name", { autoAlpha: 0, y: 40 }, { autoAlpha: 1, y: 0, duration: 0.35 }, t + 0.05);
        write(id + " .it", t + 0.75, 0.5);
        const tEnd = i < 3 ? S3[i + 1] - 0.25 : 26.05;
        tl.to(id, { autoAlpha: 0, x: i % 2 ? -200 : 200, duration: 0.22, ease: "power2.in" }, tEnd);
        tl.set(id, { visibility: "hidden" }, tEnd + 0.25);
      });

      // S4 26.3 → 31.75  (rire) « Nos bûches Prestige, c'est 27,50 €… et -10 % avec le code ! »
      show("#s4", 26.25, 31.8);
      pop("#s4-t", 26.35);
      tl.fromTo("#s4-b1", { autoAlpha: 0, x: -600 }, { autoAlpha: 1, x: 0, duration: 0.5, ease: "power3.out" }, 26.5);
      tl.fromTo("#s4-b2", { autoAlpha: 0, x: 600 }, { autoAlpha: 1, x: 0, duration: 0.5, ease: "power3.out" }, 26.65);
      tl.fromTo("#s4-o", { autoAlpha: 0, scale: 0.2, rotation: -60 }, { autoAlpha: 1, scale: 1, rotation: -6, duration: 0.5, ease: "back.out(1.7)" }, 28.4);
      tl.fromTo("#s4-strike", { autoAlpha: 0, scaleX: 0, rotation: -8 }, { autoAlpha: 1, scaleX: 1, rotation: -8, duration: 0.3, ease: "power2.out" }, 29.85);
      pop("#s4-new", 30.2, { y: 40 }); rise("#s4-calc", 30.6);
      tl.to("#s4", { autoAlpha: 0, duration: 0.22 }, 31.55);

      // S5 31.8 → 39.6  « Et retrouvez aussi nos bûches Tradition, glacées, bûchettes sur le site. Tout est 100 % maison… »
      show("#s5", 31.75, 39.6);
      write("#s5-k", 31.8);
      pop("#s5-p1", 32.95, { y: 40 }); pop("#s5-p2", 34.15, { y: 40 }); pop("#s5-p3", 34.95, { y: 40 });
      rise("#s5-site", 35.6);
      tl.fromTo("#s5-m", { autoAlpha: 0, scale: 2.2, rotation: -40 }, { autoAlpha: 1, scale: 1, rotation: -8, duration: 0.35, ease: "power4.in" }, 36.6);
      tl.to("#s5-m", { scale: 1.06, duration: 0.15, yoyo: true, repeat: 1 }, 37.5);
      write("#s5-chef", 37.7, 0.6);
      tl.to("#s5", { autoAlpha: 0, duration: 0.22 }, 39.35);

      // S6 39.6 → 48.0  « Le code est valable sur galzin.fr, jusqu'au vendredi 18 décembre inclus. Et en plus, 5 % sur votre carte de fidélité. »
      show("#s6", 39.55, 48.0);
      pop("#s6-t", 39.65);
      tl.fromTo("#s6-cal", { autoAlpha: 0, y: 300, rotation: 10 }, { autoAlpha: 1, y: 0, rotation: -3, duration: 0.5, ease: "back.out(1.5)" }, 41.8);
      rise("#s6-j", 42.6);
      tl.fromTo("#s6-fid", { autoAlpha: 0, x: -600 }, { autoAlpha: 1, x: 0, duration: 0.5, ease: "power3.out" }, 44.4);
      tl.to("#s6", { autoAlpha: 0, duration: 0.22 }, 47.75);

      // S7 48.0 → 53.5  « Le code est en description… à vos commandes ! Joyeuses fêtes ! »
      show("#s7", 47.95, D + 1);
      pop("#s7-logo", 48.0, { rotation: -20 });
      tl.fromTo("#s7-code", { autoAlpha: 0, scale: 0.7 }, { autoAlpha: 1, scale: 1, duration: 0.4, ease: "back.out(1.6)" }, 48.1);
      pop("#s7-desc", 48.6, { y: 40 });
      tl.fromTo("#s7-ar", { autoAlpha: 0, y: -20 }, { autoAlpha: 1, y: 0, duration: 0.3 }, 48.9);
      tl.to("#s7-ar", { y: 22, duration: 0.28, yoyo: true, repeat: 7, ease: "sine.inOut" }, 49.2);
      pop("#s7-t", 49.55);
      write("#s7-jf", 50.35, 0.7);
      tl.fromTo("#s7-legal", { autoAlpha: 0 }, { autoAlpha: 0.85, duration: 0.5 }, 50.6);
"""
    return D, body, T


# ───────────────────────── 2–5. One TikTok per bûche ─────────────────────────
SPOT = {
    "citron-pistache": dict(D=15.0, voice="pistache.wav", kick="BÛCHE PRESTIGE", name_t=0.5,
        comps=[("Biscuit joconde pistache", 1.9), ("Crémeux pistache", 3.35), ("Mousse citron", 4.75), ("Chantilly pistache", 6.0)],
        extra=None, price_t=7.6, cta_t=10.05),
    "coeur-hiver": dict(D=15.3, voice="coeur-hiver.wav", kick="BÛCHE PRESTIGE", name_t=0.5,
        comps=[("Biscuit chou", 2.05), ("Croustillant popcorn", 3.4), ("Mousse fruits rouges", 4.9), ("Ganache chocolat blanc vanille", 6.5)],
        extra=("EXISTE AUSSI EN BÛCHETTE !", 8.7), price_t=1.2, cta_t=10.35),
    "creme-des-bois": dict(D=15.7, voice="creme-des-bois.wav", kick="BÛCHE PRESTIGE", name_t=0.5,
        comps=[("Pâte de marron", 3.65), ("Cœur crème brûlée vanille", 5.0), ("Mousse légère au marron", 6.6), ("Compotée de myrtille", 9.1)],
        extra=("SANS GLUTEN", 2.15), price_t=1.2, cta_t=10.75),
    "casse-noisette": dict(D=16.6, voice="casse-noisette.wav", kick="BÛCHE PRESTIGE", name_t=4.3,
        comps=[("Biscuit succès noisette", 5.4), ("Croustillant & insert praliné", 6.9), ("Mousse vanille", 8.8), ("Glaçage chocolat au lait", 9.9)],
        extra=None, price_t=4.9, cta_t=11.7),
}


def spot(key):
    s, b = SPOT[key], BUCHES[key]
    comps = "".join(f'<div class="cp it" style="position: absolute; left: 110px; top: {1120 + i * 76}px; font-size: 54px"><span style="color: var(--yellow); font-style: normal">✦</span> {c}</div>' for i, (c, _) in enumerate(s["comps"]))
    extra = f'<div class="center" id="ex" style="top: {"440" if key == "creme-des-bois" else "1440"}px"><span class="pill red" style="font-size: 64px">{s["extra"][0]}</span></div>' if s["extra"] else ""
    hook = ('<div class="center script" id="hook" style="top: 330px; font-size: 110px">Les fans de praliné…</div>'
            '<img class="bimg" id="sil" src="assets/img/casse-noisette.png" alt="" style="left: 70px; top: 520px; width: 940px; height: 660px; filter: brightness(0) drop-shadow(0 0 30px rgba(255, 204, 77, 0.6)); opacity: 0.85" />'
            '<div class="center h" id="q" style="top: 700px; font-size: 300px; color: var(--yellow)">?</div>'
            '<div class="center h" id="hook2" style="top: 1260px; font-size: 90px">CELLE-CI EST <span class="gold">POUR VOUS !</span></div>') if key == "casse-noisette" else ""
    body = f"""
      <div class="scene" id="main" style="visibility: visible">
        <div class="center h" id="kick" style="top: 175px; font-size: 64px; letter-spacing: 8px; color: var(--yellow)">{s["kick"]}</div>
        <div class="center name" id="nm" style="top: 245px; font-size: 140px">{b["name"]}</div>
        {hook}
        <img class="bimg" id="bimg" src="assets/img/{b["img"]}" alt="{b["name"]}" style="left: 70px; top: 430px; width: 940px; height: 660px" />
        <div class="oval" id="ov" style="left: 680px; top: 900px">27,50<small>&nbsp;€</small></div>
        <div id="comps">{comps}</div>
        {extra}
        <div id="cta" style="position: absolute; inset: 0; visibility: hidden">
          <div class="center" style="top: 1090px"><span class="h gold" id="c10" style="display: inline-block; font-size: 190px">-10&nbsp;%</span></div>
          <div class="center h" id="cpre" style="top: 1260px; font-size: 64px">EN PRÉCOMMANDE · CODE EN DESCRIPTION</div>
          {codebox("cb", 1350, "sur galzin.fr · jusqu'au 18 décembre inclus")}
        </div>
      </div>"""
    lines = [
        f'      pop("#kick", 0.15, {{ y: -30 }});',
        f'      tl.fromTo("#bimg", {{ autoAlpha: 0, x: -900, rotation: -10 }}, {{ autoAlpha: 1, x: 0, rotation: 0, duration: 0.6, ease: "power3.out" }}, 0.2);',
        f'      tl.fromTo("#bimg", {{ scale: 1 }}, {{ scale: 1.06, duration: D - 0.8, ease: "none" }}, 0.8);',
        f'      pop("#nm", {s["name_t"]});',
    ]
    if key == "casse-noisette":
        lines += ['      write("#hook", 0.45, 0.8);',
                  '      tl.fromTo("#sil", { autoAlpha: 0, scale: 0.8 }, { autoAlpha: 0.85, scale: 1, duration: 0.6, ease: "power2.out" }, 0.9);',
                  '      pop("#q", 1.4); tl.to("#q", { rotation: 10, duration: 0.2, yoyo: true, repeat: 5, ease: "sine.inOut" }, 1.9);',
                  '      rise("#hook2", 2.3);',
                  '      tl.to(["#hook", "#q", "#hook2"], { autoAlpha: 0, duration: 0.25 }, 3.9);',
                  '      tl.to("#sil", { autoAlpha: 0, scale: 1.1, duration: 0.3 }, 4.1);']
        lines[1] = lines[1].replace(", 0.2);", ", 4.15);")
    lines.append(f'      tl.fromTo("#ov", {{ autoAlpha: 0, scale: 0.2, rotation: -60 }}, {{ autoAlpha: 1, scale: 1, rotation: -6, duration: 0.5, ease: "back.out(1.7)" }}, {s["price_t"]});')
    for i, (_, t) in enumerate(s["comps"]):
        lines.append(f'      tl.fromTo("#comps .cp:nth-child({i + 1})", {{ autoAlpha: 0, x: -80 }}, {{ autoAlpha: 1, x: 0, duration: 0.35, ease: "power3.out" }}, {t});')
    if s["extra"]:
        lines.append(f'      pop("#ex", {s["extra"][1]}, {{ y: 40 }});')
    if key == "citron-pistache":
        lines.append('      tl.to("#ov", { scale: 1.12, duration: 0.15, yoyo: true, repeat: 1 }, 7.7);')
    c = s["cta_t"]
    lines += [
        '      tl.to(' + ('["#comps", "#ex"]' if s["extra"] and key != "creme-des-bois" else '"#comps"') + f', {{ autoAlpha: 0, x: -120, duration: 0.25, ease: "power2.in" }}, {c - 0.3});',
        f'      tl.set("#cta", {{ visibility: "visible" }}, {c - 0.05});',
        f'      slam("#c10", {c}, -4);',
        f'      rise("#cpre", {c + 0.35});',
        f'      tl.fromTo("#cb", {{ autoAlpha: 0, y: 120 }}, {{ autoAlpha: 1, y: 0, duration: 0.4, ease: "back.out(1.5)" }}, {c + 0.5});',
        f'      typeCode("#cb", [[0, 17, {c + 0.75}, {c + 1.6}]]);',
        f'      tl.to("#cb", {{ scale: 1.04, duration: 0.15, yoyo: true, repeat: 1 }}, {c + 2.2});',
    ]
    return s["D"], body, "\n".join(lines)


# ───────────────────────── 6. Vote (music only) ─────────────────────────
def vote():
    D = 14.0
    pos = [(30, 520), (550, 520), (30, 980), (550, 980)]
    cells = ""
    for i, (k, v) in enumerate(BUCHES.items()):
        x, y = pos[i]
        cells += f"""        <div class="cell" id="v{i + 1}" style="position: absolute; left: {x}px; top: {y}px; width: 500px; height: 440px">
          <img class="bimg" src="assets/img/{v['img']}" alt="" style="left: 10px; top: 40px; width: 480px; height: 320px" />
          <div class="center name" style="top: 360px; font-size: 54px">{v['name']}</div>
          <div class="badge" style="left: 0; top: 0; width: 120px; height: 120px; font-size: 90px; line-height: 112px">{i + 1}</div>
        </div>
"""
    body = f"""
      <div class="scene" id="main" style="visibility: visible">
        <div class="center h" id="vt" style="top: 190px; font-size: 140px">TU CHOISIS</div>
        <div class="center" style="top: 320px"><span class="h gold" id="vt2" style="display: inline-block; font-size: 170px">LAQUELLE ?</span></div>
{cells}        <div class="center" id="vc" style="top: 1440px"><span class="pill goldbg" style="font-size: 72px">DIS-LE EN COMMENTAIRE : 1, 2, 3 OU 4</span></div>
        {ARROW.format(id="var", x=495, y=1540, c="#ffcc4d")}
        <div id="vp" style="position: absolute; inset: 0; visibility: hidden">
          <div class="center" style="top: 560px"><span class="h gold" id="vp10" style="display: inline-block; font-size: 300px">-10&nbsp;%</span></div>
          <div class="center h" id="vpt" style="top: 880px; font-size: 90px">SUR TOUTES CES BÛCHES</div>
          {codebox("vcb", 1030, "en précommande sur galzin.fr · jusqu'au 18 décembre inclus")}
          <div class="center" id="vdesc" style="top: 1330px"><span class="pill goldbg" style="font-size: 70px">CODE EN DESCRIPTION</span></div>
          <div class="center script" id="vjf" style="top: 1460px; font-size: 96px">Joyeuses fêtes !</div>
        </div>
      </div>"""
    T = r"""
      rise("#vt", 0.2); pop("#vt2", 0.55);
      ["#v1", "#v2", "#v3", "#v4"].forEach((s, i) => {
        tl.fromTo(s + " img", { autoAlpha: 0, y: -400, rotation: -10 + i * 7 }, { autoAlpha: 1, y: 0, rotation: 0, duration: 0.55, ease: "bounce.out" }, 1.0 + i * 0.45);
        tl.fromTo(s + " .name", { autoAlpha: 0, y: 20 }, { autoAlpha: 1, y: 0, duration: 0.3 }, 1.35 + i * 0.45);
        tl.fromTo(s + " .badge", { autoAlpha: 0, scale: 2.4, rotation: -40 }, { autoAlpha: 1, scale: 1, rotation: -8, duration: 0.3, ease: "power4.in" }, 1.4 + i * 0.45);
      });
      pop("#vc", 3.4, { y: 40 });
      tl.fromTo("#var", { autoAlpha: 0, y: -20 }, { autoAlpha: 1, y: 0, duration: 0.3 }, 3.7);
      tl.to("#var", { y: 22, duration: 0.28, yoyo: true, repeat: 5, ease: "sine.inOut" }, 4.0);
      // suspense: each one pulses in turn, twice
      for (let r = 0; r < 2; r++) ["#v1", "#v2", "#v3", "#v4"].forEach((s, i) => tl.to(s, { scale: 1.08, duration: 0.17, yoyo: true, repeat: 1, ease: "sine.inOut" }, 4.4 + r * 1.5 + i * 0.37));
      tl.to(["#v1", "#v2", "#v3", "#v4", "#vt", "#vt2", "#vc", "#var"], { autoAlpha: 0, scale: 0.85, duration: 0.3, ease: "power2.in" }, 7.6);
      tl.set("#vp", { visibility: "visible" }, 7.9);
      tl.fromTo("#vp10", { autoAlpha: 0, scale: 2.4, rotation: -14 }, { autoAlpha: 1, scale: 1, rotation: -4, duration: 0.35, ease: "power4.in" }, 8.0);
      rise("#vpt", 8.5);
      tl.fromTo("#vcb", { autoAlpha: 0, y: 120 }, { autoAlpha: 1, y: 0, duration: 0.4, ease: "back.out(1.5)" }, 8.8);
      typeCode("#vcb", [[0, 17, 9.1, 10.0]]);
      tl.to("#vcb", { scale: 1.04, duration: 0.15, yoyo: true, repeat: 1 }, 10.6);
      pop("#vdesc", 10.4, { y: 40 }); write("#vjf", 11.2, 0.7);
"""
    return D, body, T


PROJECTS = [("galzin-buches-tiktok", promo, 1801)] + [(f"galzin-buche-{k}-tiktok", (lambda k=k: spot(k)), 1802 + i) for i, k in enumerate(SPOT)] + [("galzin-buches-vote-tiktok", vote, 1810)]

if __name__ == "__main__":
    for name, fn, seed in PROJECTS:
        d = os.path.join(ROOT, name)
        os.makedirs(os.path.join(d, "renders"), exist_ok=True)
        os.makedirs(os.path.join(d, "audio"), exist_ok=True)
        if d != BASE:
            for sub in ("assets",):
                if os.path.exists(os.path.join(d, sub)):
                    shutil.rmtree(os.path.join(d, sub))
                shutil.copytree(os.path.join(BASE, sub), os.path.join(d, sub))
            for f in ("CLAUDE.md", "AGENTS.md", "hyperframes.json"):
                shutil.copy(os.path.join(BASE, f), d)
            pkg = open(os.path.join(BASE, "package.json")).read().replace("galzin-buches-tiktok", name)
            open(os.path.join(d, "package.json"), "w").write(pkg)
            json.dump({"id": name, "name": name, "createdAt": "2026-11-30T12:00:00.000Z"}, open(os.path.join(d, "meta.json"), "w"))
        D, body, T = fn()
        open(os.path.join(d, "index.html"), "w").write(page(D, seed, body, T))
        print(name, D)
