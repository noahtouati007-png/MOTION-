# « Flashs » écrans TV Galzin (1920×1080, muets, 8–12 s) — demande du directeur, 16/12/2026.
# python3 tools/gen.py  → (re)crée videos/galzin-flash-*  (puis render + boucles : tools/render.sh)
# Charte galzin-da : Anton (≈ Impact) + Zilla Slab (≈ Eroika Slab), chocolat / crème / cuivre / orange→rouge,
# turquoise réservé au froid (bûches glacées). Un seul message par écran, très gros, du mouvement en continu.
import json
import math
import os
import shutil

V = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
REPO = os.path.dirname(V)
FONT_SRC = os.path.join(REPO, ".claude", "skills", "galzin-da", "assets", "fonts-apercu")
FONTS = ["anton-latin-400-normal.woff2", "zilla-slab-latin-700-normal.woff2", "zilla-slab-latin-700-italic.woff2"]
IMG = {
    "galzin-logo.png": os.path.join(V, "galzin-buches-tiktok/assets/img/galzin-logo.png"),
    "qr-galzin.png": os.path.join(V, "galzin-buches-precommande-tv/assets/img/qr-galzin.png"),
    "pain-figues.png": os.path.join(REPO, "references/pains/pain-figues-trio-detoure.png"),
}
for f in ["citron-pistache", "trois-chocolats", "coeur-hiver", "creme-des-bois", "casse-noisette", "omelette-norvegienne", "pavlova"]:
    IMG[f + ".png"] = os.path.join(V, "galzin-buches-tiktok/assets/img", f + ".png")
IMG["galette.png"] = os.path.join(REPO, "references/galettes/galette-detouree.png")
for i in range(1, 11):
    IMG[f"feve-{i:02d}.png"] = os.path.join(V, "galzin-minions-tv/assets/img", f"feve-{i:02d}.png")

CODE = "GALZIN-BUCHE-2026"
BUCHES = [  # name, image, price, glacée
    ("Citron-Pistache", "citron-pistache.png", "27,50", False),
    ("3 Chocolats", "trois-chocolats.png", "27,50", False),
    ("Cœur d'Hiver", "coeur-hiver.png", "27,50", False),
    ("Crème des bois", "creme-des-bois.png", "27,50", False),
    ("Casse-Noisette", "casse-noisette.png", "27,50", False),
    ("Omelette Norvégienne", "omelette-norvegienne.png", "27,50", True),
    ("Pavlova", "pavlova.png", "28,90", True),
]
FEVES = ["L'ARBITRE", "LE RUGBYMAN", "LE VOLLEYEUR", "LE BOXEUR", "LE BASKETTEUR", "LE FOOTBALLEUR", "LE SPRINTEUR", "LE TENNISMAN", "LE SUPPORTER", "LE CHAMPION"]

HEAD = """<!doctype html>
<html lang="fr">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1920, height=1080" />
    <script src="assets/vendor/gsap.min.js"></script>
    <style>
      @font-face { font-family: "Anton"; src: url("assets/fonts/anton-latin-400-normal.woff2") format("woff2"); }
      @font-face { font-family: "Zilla"; font-weight: 700; src: url("assets/fonts/zilla-slab-latin-700-normal.woff2") format("woff2"); }
      @font-face { font-family: "Zilla"; font-weight: 700; font-style: italic; src: url("assets/fonts/zilla-slab-latin-700-italic.woff2") format("woff2"); }
      :root { --choco: #5c2e15; --choco-2: #3b1f0e; --creme: #fdf0e2; --sable: #eeddc5; --caramel: #c58243;
              --orange: #e8721d; --rouge: #e30f20; --cu-1: #8a4a1c; --cu-2: #d89d58; --cu-3: #f1c680; --turq: #51a3a3; }
      * { margin: 0; padding: 0; box-sizing: border-box; }
      html, body { width: 1920px; height: 1080px; overflow: hidden; background: var(--choco-2); }
      #root { position: relative; width: 1920px; height: 1080px; overflow: hidden; background: var(--choco-2); color: var(--creme); }
      .an { font-family: "Anton", sans-serif; font-weight: 400; text-transform: uppercase; line-height: 1; }
      .zs { font-family: "Zilla", serif; font-weight: 700; }
      .it { font-style: italic; }
      .bg { position: absolute; inset: 0; }
      .bg-choco { background: radial-gradient(circle at 50% 45%, #7a3d1c 0%, #5c2e15 45%, #3b1f0e 100%); }
      .bg-rouge { background: radial-gradient(circle at 50% 45%, #f08a2a 0%, #e8721d 30%, #e30f20 100%); }
      .bg-creme { background: radial-gradient(circle at 50% 45%, #fffaf2 0%, #fdf0e2 50%, #eeddc5 100%); }
      .bg-turq { background: radial-gradient(circle at 50% 45%, #7cc7bb 0%, #51a3a3 55%, #2f6f70 100%); }
      .rays { position: absolute; left: 50%; top: 50%; width: 3000px; height: 3000px; margin: -1500px 0 0 -1500px; opacity: 0.09;
              background: repeating-conic-gradient(from 0deg, #fff 0deg 9deg, transparent 9deg 18deg); }
      .bg-creme .rays { opacity: 0.25; background: repeating-conic-gradient(from 0deg, #fff 0deg 9deg, transparent 9deg 18deg); }
      .scene { position: absolute; inset: 0; visibility: hidden; }
      .c { position: absolute; left: 0; right: 0; text-align: center; white-space: nowrap; }
      .sh { text-shadow: 0 10px 0 rgba(59, 31, 14, 0.9); }
      .pill { display: inline-block; padding: 14px 46px; border-radius: 999px; background: var(--creme); color: var(--choco); border: 8px solid var(--choco-2); box-shadow: 0 12px 0 var(--choco-2); }
      .pill.red { background: linear-gradient(90deg, var(--orange), var(--rouge)); color: var(--creme); }
      .pill.choco { background: var(--choco); color: var(--creme); }
      .pill.turq { background: var(--turq); color: var(--creme); }
      .oval { position: absolute; width: 400px; height: 250px; border-radius: 50%; border: 10px solid var(--choco-2);
              background: linear-gradient(160deg, var(--cu-3) 0%, var(--cu-2) 45%, var(--cu-1) 100%); color: var(--choco-2);
              text-align: center; font-family: "Zilla", serif; font-weight: 700; font-size: 120px; line-height: 228px; white-space: nowrap; box-shadow: 0 14px 0 var(--choco-2); }
      .oval small { font-size: 0.55em; }
      .codebox { display: inline-block; padding: 18px 60px; border-radius: 28px; background: var(--creme); border: 10px dashed var(--caramel); color: var(--choco); box-shadow: 0 0 0 10px var(--choco-2), 0 22px 0 10px var(--choco-2); }
      .codebox .ch { display: inline-block; }
      .photo { position: absolute; object-fit: contain; filter: drop-shadow(0 26px 22px rgba(0, 0, 0, 0.45)); }
      #logo { position: absolute; left: 44px; top: 36px; width: 150px; height: 150px; border-radius: 50%; z-index: 20; box-shadow: 0 0 0 6px var(--creme), 0 10px 20px rgba(0,0,0,.35); }
      #wave { position: absolute; left: 0; bottom: 0; width: 1920px; height: 90px; z-index: 19; }
      #flash { position: absolute; inset: 0; background: #fff; z-index: 30; opacity: 0; pointer-events: none; }
      #legal { position: absolute; right: 40px; bottom: 16px; z-index: 21; font-size: 22px; color: var(--creme); opacity: 0.85; }
      .sp { position: absolute; width: 60px; height: 60px; margin: -30px 0 0 -30px; z-index: 15; }
{{CSS}}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{{D}}" data-fps="30" data-width="1920" data-height="1080">
{{BODY}}
      <svg id="wave" viewBox="0 0 1920 90" preserveAspectRatio="none"><path d="M0 40 Q240 0 480 40 T960 40 T1440 40 T1920 40 V90 H0 Z" fill="#c58243" /><path d="M0 56 Q240 16 480 56 T960 56 T1440 56 T1920 56 V90 H0 Z" fill="#3b1f0e" /></svg>
      <img id="logo" src="assets/img/galzin-logo.png" alt="Galzin" />
      {{LEGAL}}
      <div id="flash"></div>
    </div>
    <script>
      const D = {{D}};
      const root = document.getElementById("root");
      const tl = gsap.timeline({ paused: true });
      // Calm mode (retour client : « trop rapide, trop dynamique ») : every cue is stretched by K,
      // entrances last ≥ 0.9 s with soft easing, and the jittery loops (pulse / wobble / hop) are dropped.
      const K = {{K}};
      const soft = (v) => { v = Object.assign({}, v); if (typeof v.duration === "number") v.duration = Math.max(v.duration * K * 1.6, 0.9);
        if (typeof v.ease === "string" && /back|power4|elastic/.test(v.ease)) v.ease = "power2.out"; if (typeof v.stagger === "number") v.stagger *= K * 1.6; return v; };
      const tame = (v) => { v = Object.assign({}, v); if (typeof v.scale === "number" && v.scale !== 1) v.scale = 1 + (v.scale - 1) * 0.35;
        ["x", "y"].forEach((k) => { if (typeof v[k] === "number") v[k] *= 0.4; }); if (typeof v.rotation === "number") v.rotation *= 0.3; return v; };
      const P = (p) => (typeof p === "number" ? p * K : p);
      const _ft = tl.fromTo.bind(tl), _to = tl.to.bind(tl), _set = tl.set.bind(tl);
      tl.fromTo = (t, a, b, p) => (b.ease === "none" ? _ft(t, a, b, P(p)) : _ft(t, tame(a), soft(b), P(p)));
      tl.to = (t, b, p) => (b.repeat ? tl : _to(t, b.ease === "none" ? b : soft(b), P(p)));
      tl.set = (t, b, p) => _set(t, b, P(p));
      document.querySelectorAll(".rays").forEach((r, i) => _ft(r, { rotation: 0 }, { rotation: i % 2 ? -8 : 8, duration: D, ease: "none" }, 0));
      // Scene on/off with a punchy white flash on the cut.
      const scene = (sel, t0, t1) => { tl.set(sel, { visibility: "visible" }, t0); if (t1 < D) tl.set(sel, { visibility: "hidden" }, t1); };
      const flash = () => {};
      const slam = (sel, t, rot) => tl.fromTo(sel, { autoAlpha: 0, scale: 2.6, rotation: rot || -8 }, { autoAlpha: 1, scale: 1, rotation: 0, duration: 0.32, ease: "power4.in" }, t);
      const pop = (sel, t, o) => tl.fromTo(sel, Object.assign({ autoAlpha: 0, scale: 0.3 }, o || {}), { autoAlpha: 1, scale: 1, x: 0, y: 0, rotation: 0, duration: 0.42, ease: "back.out(2)" }, t);
      const rise = (sel, t) => tl.fromTo(sel, { autoAlpha: 0, y: 90 }, { autoAlpha: 1, y: 0, duration: 0.38, ease: "power3.out" }, t);
      const slide = (sel, t, dx) => tl.fromTo(sel, { autoAlpha: 0, x: dx }, { autoAlpha: 1, x: 0, duration: 0.45, ease: "power3.out" }, t);
      const pulse = (sel, t, n, s) => tl.to(sel, { scale: s || 1.06, duration: 0.25, yoyo: true, repeat: (n || 2) * 2 - 1, ease: "sine.inOut" }, t);
      const wobble = (sel, t, n) => tl.to(sel, { rotation: 3, duration: 0.2, yoyo: true, repeat: (n || 3) * 2 - 1, ease: "sine.inOut" }, t);
      const typeCode = (box, t0, t1) => { const ch = document.querySelectorAll(box + " .ch"); tl.set(ch, { autoAlpha: 0 }, 0);
        ch.forEach((c, i) => tl.fromTo(c, { autoAlpha: 0, y: -40 }, { autoAlpha: 1, y: 0, duration: 0.12, ease: "back.out(3)" }, t0 + ((t1 - t0) * i) / Math.max(1, ch.length - 1))); };
      const COLORS = ["#f1c680", "#fdf0e2", "#e8721d", "#c58243", "#e30f20"];
      function burst() {}
      function burstOld(x, y, t, n, r) {
        for (let i = 0; i < n; i++) {
          const s = document.createElementNS("http://www.w3.org/2000/svg", "svg");
          s.setAttribute("viewBox", "0 0 34 34"); s.setAttribute("class", "sp");
          s.style.left = x + "px"; s.style.top = y + "px";
          s.innerHTML = '<path d="M17 0 L21 13 L34 17 L21 21 L17 34 L13 21 L0 17 L13 13 Z" fill="' + COLORS[i % COLORS.length] + '" stroke="#3b1f0e" stroke-width="1.5"/>';
          root.appendChild(s); gsap.set(s, { autoAlpha: 0 });
          const a = (i / n) * Math.PI * 2 + 0.3, rr = r * (0.8 + (i % 3) * 0.2);
          tl.fromTo(s, { autoAlpha: 1, x: 0, y: 0, scale: 0.4, rotation: 0 }, { x: Math.cos(a) * rr, y: Math.sin(a) * rr, scale: 1.2 - (i % 3) * 0.25, rotation: 220, duration: 0.7, ease: "power3.out", immediateRender: false }, t);
          tl.to(s, { autoAlpha: 0, duration: 0.25 }, t + 0.5 + (i % 4) * 0.05);
        }
      }
      tl.fromTo("#logo", { autoAlpha: 0, scale: 0.3, rotation: -120 }, { autoAlpha: 1, scale: 1, rotation: 0, duration: 0.5, ease: "back.out(1.8)" }, 0.05);
{{JS}}
      window.__timelines = window.__timelines || {};
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
"""


def bg(cls, id_):
    return f'<div class="bg {cls}" id="{id_}"><div class="rays"></div></div>'


def codebox(id_, size=110):
    return f'<div class="codebox an" id="{id_}" style="font-size: {size}px">' + "".join(f'<span class="ch">{c}</span>' for c in CODE) + "</div>"


def galette_svg(*_):
    return '<img src="assets/img/galette.png" alt="Galette des rois Galzin" style="width: 100%; height: 100%; object-fit: contain; filter: drop-shadow(0 26px 22px rgba(0,0,0,.45))" />'


def galette_svg_old(fill1="#f6c46a", fill2="#c9822f", stroke="#8a4a1c", score="#a8621f"):
    # Illustrated galette (no photo yet): golden disc, scalloped edge, rosace scoring.
    pts = []
    for k in range(48):
        r = 470 if k % 2 == 0 else 448
        a = k * math.pi / 24
        pts.append(f"{500 + r * math.cos(a):.1f},{500 + r * math.sin(a):.1f}")
    arcs = "".join(f'<path d="M500 500 Q{500 + 260 * math.cos(a + 0.5):.0f} {500 + 260 * math.sin(a + 0.5):.0f} {500 + 420 * math.cos(a):.0f} {500 + 420 * math.sin(a):.0f}" stroke="{score}" stroke-width="10" fill="none" stroke-linecap="round" opacity="0.75" />'
                   for a in [k * math.pi / 8 for k in range(16)])
    return (f'<svg viewBox="0 0 1000 1000" style="width: 100%; height: 100%"><defs><radialGradient id="gg" cx="45%" cy="40%" r="65%">'
            f'<stop offset="0" stop-color="{fill1}" /><stop offset="0.7" stop-color="{fill2}" /><stop offset="1" stop-color="{stroke}" /></radialGradient></defs>'
            f'<polygon points="{" ".join(pts)}" fill="#3b1f0e" transform="translate(0 24)" />'
            f'<polygon points="{" ".join(pts)}" fill="url(#gg)" stroke="#3b1f0e" stroke-width="14" stroke-linejoin="round" />{arcs}'
            f'<circle cx="500" cy="500" r="34" fill="{score}" opacity="0.8" /></svg>')


# ───────────────────────────── 1. -10 % bûches (jusqu'au 18/12) ─────────────────────────────
def moins10(dernier=False):
    D = 10
    s3_t1, s3_t2 = ("DERNIER JOUR !", "Aujourd'hui seulement !<br />Vendredi 18 décembre") if dernier else ("PLUS QUE QUELQUES JOURS !", "Jusqu'au vendredi<br />18 décembre inclus")
    body = f"""
      <div class="scene" id="s1" style="visibility: visible">{bg("bg-rouge", "b1")}
        <img class="photo" id="bl" src="assets/img/coeur-hiver.png" alt="" style="left: 40px; top: 560px; width: 560px; height: 420px" />
        <img class="photo" id="br" src="assets/img/casse-noisette.png" alt="" style="left: 1320px; top: 560px; width: 560px; height: 420px" />
        <div class="c an sh" id="m10" style="top: 110px; font-size: 470px; color: var(--creme)">-10<span style="font-size: 0.6em">%</span></div>
        <div class="c" id="m10t" style="top: 650px"><span class="pill choco an" style="font-size: 96px">SUR VOS BÛCHES DE NOËL</span></div>
        <div class="c" id="m10p" style="top: 860px"><span class="zs it sh" style="font-size: 64px">en précommande sur galzin.fr</span></div>
      </div>
      <div class="scene" id="s2">{bg("bg-choco", "b2")}
        <div class="c an sh" id="c1" style="top: 170px; font-size: 120px">PRÉCOMMANDEZ SUR <span style="color: var(--cu-3)">GALZIN.FR</span></div>
        <div class="c zs it" id="c2" style="top: 370px; font-size: 70px">avec le code</div>
        <div class="c" id="c3" style="top: 500px">{codebox("cb", 150)}</div>
        <div class="c" id="c4" style="top: 780px"><span class="pill red an" style="font-size: 84px">-10 % SUR VOTRE BÛCHE</span></div>
      </div>
      <div class="scene" id="s3">{bg("bg-rouge", "b3")}
        <div id="qr" style="position: absolute; left: 1290px; top: 190px; width: 500px; padding: 30px; border-radius: 34px; background: #fff; border: 10px solid var(--choco-2); box-shadow: 0 16px 0 var(--choco-2); text-align: center">
          <img src="assets/img/qr-galzin.png" alt="QR code galzin.fr" style="width: 420px; height: 420px; display: block" />
          <div class="an" style="color: var(--choco); font-size: 60px; margin-top: 10px">SCANNEZ-MOI</div>
        </div>
        <div class="an sh" id="u1" style="position: absolute; left: 130px; top: 210px; width: 1100px; font-size: {170 if dernier else 140}px; line-height: 1.05; white-space: normal">{s3_t1}</div>
        <div id="cal" style="position: absolute; left: 130px; top: {560 if dernier else 560}px; width: 290px; height: 300px; border-radius: 26px; background: var(--creme); border: 8px solid var(--choco-2); box-shadow: 0 14px 0 var(--choco-2); overflow: hidden; text-align: center">
          <div class="an" style="height: 76px; background: var(--choco); color: var(--creme); font-size: 50px; line-height: 80px">DÉCEMBRE</div>
          <div class="an" style="font-size: 170px; color: var(--rouge); margin-top: 12px">18</div>
        </div>
        <div class="zs" id="u2" style="position: absolute; left: 470px; top: 600px; width: 760px; font-size: 66px; line-height: 1.15">{s3_t2}</div>
        <div class="zs it" id="u3" style="position: absolute; left: 470px; top: 790px; width: 760px; font-size: 52px; color: var(--cu-3)">Code {CODE}</div>
      </div>"""
    js = f"""
      // S1 0 → 3.4 : -10 % slam
      scene("#s1", 0, 3.4);
      slam("#m10", 0.15, -10); burst(960, 330, 0.45, 18, 520);
      pulse("#m10", 0.8, 3, 1.05);
      pop("#m10t", 0.6, {{ y: 60 }}); rise("#m10p", 1.0);
      slide("#bl", 0.4, -700); slide("#br", 0.5, 700);
      wobble("#bl", 1.0, 4); wobble("#br", 1.1, 4);
      // S2 3.4 → 6.8 : le code
      scene("#s2", 3.4, 6.8); flash(3.4);
      rise("#c1", 3.45); rise("#c2", 3.75);
      pop("#c3", 3.9, {{ y: 80 }}); typeCode("#cb", 4.05, 5.0);
      pop("#c4", 5.2, {{ y: 60 }}); pulse("#c4", 5.7, 2, 1.05);
      // S3 6.8 → 10 : date + QR
      scene("#s3", 6.8, D + 1); flash(6.8);
      slam("#u1", 6.85, -4); {'pulse("#u1", 7.3, 4, 1.04);' if dernier else ''}
      pop("#cal", 7.3, {{ rotation: -20 }}); tl.to("#cal", {{ rotation: -4, duration: 0.3 }}, 7.75);
      rise("#u2", 7.5); rise("#u3", 7.8);
      pop("#qr", 7.1, {{ x: 400, rotation: 15 }}); pulse("#qr", 8.0, 3, 1.04);
"""
    return D, "", body, js, ""


def boutique():
    # Note interne du 18/12 : -10 % sur toutes les commandes de bûches EN BOUTIQUE, jusqu'au 24/12 inclus,
    # remise appliquée sur chaque bûche (ligne par ligne). Version client pour les écrans.
    D = 10
    trio = [("citron-pistache.png", 170), ("coeur-hiver.png", 720), ("casse-noisette.png", 1270)]
    row = "".join(f"""
        <div class="tb" id="tb{i}" style="left: {x}px">
          <img class="photo" src="assets/img/{f}" alt="" style="left: 0; top: 0; width: 480px; height: 360px" />
          <div class="an tg">-10 %</div>
        </div>""" for i, (f, x) in enumerate(trio))
    css = """
      .tb { position: absolute; top: 400px; width: 480px; height: 380px; }
      .tg { position: absolute; right: 10px; top: -10px; width: 150px; height: 150px; border-radius: 50%; background: linear-gradient(135deg, var(--orange), var(--rouge));
            border: 7px solid var(--choco-2); box-shadow: 0 8px 0 var(--choco-2); color: var(--creme); font-size: 50px; line-height: 136px; text-align: center; transform: rotate(10deg); }"""
    body = f"""
      <div class="scene" id="s1" style="visibility: visible">{bg("bg-rouge", "b1")}
        <img class="photo" id="bl" src="assets/img/trois-chocolats.png" alt="" style="left: 40px; top: 560px; width: 560px; height: 420px" />
        <img class="photo" id="br" src="assets/img/creme-des-bois.png" alt="" style="left: 1320px; top: 560px; width: 560px; height: 420px" />
        <div class="c an sh" id="m10" style="top: 110px; font-size: 470px; color: var(--creme)">-10<span style="font-size: 0.6em">%</span></div>
        <div class="c" id="m10t" style="top: 650px"><span class="pill choco an" style="font-size: 96px">SUR VOS BÛCHES DE NOËL</span></div>
        <div class="c" id="m10p" style="top: 860px"><span class="zs it sh" style="font-size: 64px">commandées en boutique</span></div>
      </div>
      <div class="scene" id="s2">{bg("bg-choco", "b2")}
        <div class="c an sh" id="c1" style="top: 120px; font-size: 108px">COMMANDEZ VOTRE BÛCHE <span style="color: var(--cu-3)">EN BOUTIQUE</span></div>
        <div class="c zs it" id="c2" style="top: 270px; font-size: 64px">auprès de nos vendeuses et vendeurs</div>
        {row}
        <div class="c" id="c4" style="top: 820px"><span class="pill red an" style="font-size: 80px">-10 % SUR CHAQUE BÛCHE COMMANDÉE</span></div>
      </div>
      <div class="scene" id="s3">{bg("bg-rouge", "b3")}
        <div class="an sh" id="u1" style="position: absolute; left: 160px; top: 200px; font-size: 170px">JUSQU'AU</div>
        <div id="cal" style="position: absolute; left: 160px; top: 440px; width: 360px; height: 380px; border-radius: 30px; background: var(--creme); border: 10px solid var(--choco-2); box-shadow: 0 16px 0 var(--choco-2); overflow: hidden; text-align: center; transform: rotate(-4deg)">
          <div class="an" style="height: 96px; background: var(--choco); color: var(--creme); font-size: 62px; line-height: 100px">DÉCEMBRE</div>
          <div class="an" style="font-size: 220px; color: var(--rouge); margin-top: 14px">24</div>
        </div>
        <div class="zs" id="u2" style="position: absolute; left: 620px; top: 470px; width: 1200px; font-size: 92px; line-height: 1.1">Jeudi 24 décembre<br />inclus</div>
        <div id="u3" style="position: absolute; left: 620px; top: 720px"><span class="pill choco an" style="font-size: 64px">RENDEZ-VOUS EN BOUTIQUE !</span></div>
        <img class="photo" id="u4" src="assets/img/pavlova.png" alt="" style="left: 1380px; top: 80px; width: 460px; height: 380px" />
      </div>"""
    js = """
      scene("#s1", 0, 3.4);
      slam("#m10", 0.15, -10); pop("#m10t", 0.6, { y: 60 }); rise("#m10p", 1.0);
      slide("#bl", 0.4, -700); slide("#br", 0.5, 700);
      scene("#s2", 3.4, 6.8);
      rise("#c1", 3.45); rise("#c2", 3.7);
      [0, 1, 2].forEach((i) => { rise("#tb" + i, 3.9 + i * 0.25); pop("#tb" + i + " .tg", 4.3 + i * 0.25, { rotation: -30 }); });
      pop("#c4", 5.0, { y: 60 });
      scene("#s3", 6.8, D + 1);
      slam("#u1", 6.85, -4); pop("#cal", 7.15, { rotation: -20 }); rise("#u2", 7.4); pop("#u3", 7.8, { y: 40 }); slide("#u4", 7.2, 500);
"""
    return D, css, body, js, '<div id="legal" class="zs it">Remise de 10 % appliquée sur chaque bûche commandée en boutique, jusqu\'au 24/12/2026 inclus · Photos non contractuelles</div>'


# ───────────────────────────── 2. Nos bûches (carrousel) ─────────────────────────────
def buches():
    # Retour client : un écran fixe par bûche (photo + description + prix), 30 s, fondus doux, rien d'autre.
    DESC = {
        "Citron-Pistache": "Biscuit joconde pistache, crémeux pistache, mousse citron, chantilly pistache.",
        "3 Chocolats": "Biscuit brownies, croustillant caramel beurre salé, mousse chocolat noir, mousse chocolat lait, mousse chocolat blanc, glaçage.",
        "Cœur d'Hiver": "Biscuit chou, croustillant popcorn, mousse fruits rouges, roulé aux fruits rouges, ganache montée chocolat blanc vanille.",
        "Crème des bois": "Biscuit sans gluten à la pure pâte de marron, streusel, cœur de crème brûlée vanille, mousse légère au marron, compotée de myrtille.",
        "Casse-Noisette": "Biscuit succès avec éclat de noisette, croustillant praliné, insert praliné, mousse vanille, glaçage chocolat lait.",
        "Omelette Norvégienne": "Génoise vanille, glace vanille, sorbet framboise, meringue italienne, glaçage chocolat blanc rocher.",
        "Pavlova": "Meringue suisse, sorbet mangue, sorbet passion, sorbet framboise, sorbet cassis, décors chantilly vanillé.",
    }
    KICK = {"Crème des bois": "BÛCHE PRESTIGE · SANS GLUTEN"}
    TAG = {"3 Chocolats": "EXISTE AUSSI EN BÛCHETTE", "Cœur d'Hiver": "EXISTE AUSSI EN BÛCHETTE"}
    D = 30
    per = D / len(BUCHES)
    css = """
      .fl { position: absolute; inset: 0; background: radial-gradient(circle at 30% 50%, #7a3d1c 0%, #5c2e15 50%, #3b1f0e 100%); }
      .fl.gl { background: radial-gradient(circle at 30% 50%, #7cc7bb 0%, #51a3a3 50%, #2f6f70 100%); }
      .bu-img { position: absolute; left: 60px; top: 170px; width: 900px; height: 740px; object-fit: contain; filter: drop-shadow(0 30px 26px rgba(0,0,0,.45)); }
      .bu-kick { position: absolute; left: 1020px; top: 170px; }
      .bu-name { position: absolute; left: 1020px; top: 270px; width: 860px; font-size: 100px; line-height: 1.05; white-space: normal; }
      .bu-desc { position: absolute; left: 1020px; width: 820px; font-size: 44px; line-height: 1.3; color: var(--sable); }
      .bu-ov { left: 1040px; transform: rotate(-5deg); }
      .bu-tag { position: absolute; left: 1470px; }"""
    scenes, js = [], ""
    for i, (n, f, p, gl) in enumerate(BUCHES):
        kick = KICK.get(n, "BÛCHE GLACÉE" if gl else "BÛCHE PRESTIGE")
        two = len(n) > 15
        y_desc = 500 if two else 410
        y_ov = y_desc + 230
        tag = f'<div class="bu-tag" style="top: {y_ov + 60}px"><span class="pill red an" style="font-size: 38px; padding: 10px 30px">{TAG[n]}</span></div>' if n in TAG else ""
        scenes.append(f"""
      <div class="scene" id="k{i}" style="visibility: visible">
        <div class="fl{' gl' if gl else ''}"></div>
        <img class="bu-img" src="assets/img/{f}" alt="Bûche {n}" />
        <div class="bu-kick"><span class="pill {'turq ' if gl else ''}an" style="font-size: 46px">{kick}</span></div>
        <div class="bu-name zs sh">{n}</div>
        <div class="bu-desc zs it" style="top: {y_desc}px">{DESC[n]}</div>
        <div class="oval bu-ov" style="top: {y_ov}px">{p}<small>&nbsp;€</small></div>
        {tag}
      </div>""")
        t0 = i * per
        k = f"#k{i}"
        if i:  # crossfade in over the previous screen
            js += f'\n      tl.fromTo("{k}", {{ autoAlpha: 0 }}, {{ autoAlpha: 1, duration: 0.8, ease: "sine.inOut" }}, {t0 - 0.4:.2f});'
            js += f'\n      tl.set("#k{i - 1}", {{ autoAlpha: 0 }}, {t0 + 0.45:.2f});'
        js += f'\n      tl.fromTo("{k} .bu-img", {{ scale: 1 }}, {{ scale: 1.04, duration: {per + 0.4:.2f}, ease: "none" }}, {max(0, t0 - 0.4):.2f});'
    # the last screen fades out to the first so the loop is seamless
    js += f'\n      tl.set("#k0", {{ autoAlpha: 1 }}, {D - 0.85:.2f});'
    js += f'\n      tl.fromTo("#k{len(BUCHES) - 1}", {{ autoAlpha: 1 }}, {{ autoAlpha: 0, duration: 0.8, ease: "sine.inOut", immediateRender: false }}, {D - 0.8:.2f});'
    return D, css, "".join(scenes), js + "\n", '<div id="legal" class="zs it">Photos non contractuelles</div>'


# ───────────────────────────── 3. Pain aux figues (+ version noix) ─────────────────────────────
def figues():
    D = 9
    body = f"""
      <div class="scene" id="s1" style="visibility: visible">{bg("bg-choco", "b1")}
        <div id="ph" style="position: absolute; left: 60px; top: 150px; width: 940px; height: 780px">
          <img class="photo" src="assets/img/pain-figues.png" alt="Pains aux figues Galzin" style="left: 0; top: 0; width: 100%; height: 100%" />
        </div>
        <div class="an" id="t0" style="position: absolute; left: 1030px; top: 120px; font-size: 80px; color: var(--cu-3)">POUR VOS TABLES DE FÊTES</div>
        <div class="an sh" id="t1" style="position: absolute; left: 1030px; top: 220px; font-size: 170px; line-height: 0.95">LE PAIN<br />AUX <span style="color: var(--cu-3)">FIGUES</span></div>
        <div class="oval" id="ov" style="left: 1080px; top: 690px; transform: rotate(-6deg)">2,60<small>&nbsp;€</small></div>
        <div id="nx" style="position: absolute; left: 1440px; top: 620px; width: 380px; height: 380px; border-radius: 50%; background: linear-gradient(135deg, var(--orange), var(--rouge)); border: 10px solid var(--choco-2); box-shadow: 0 14px 0 var(--choco-2); text-align: center; transform: rotate(10deg)">
          <div class="an" style="font-size: 48px; margin-top: 100px">EXISTE AUSSI</div>
          <div class="an" style="font-size: 92px; color: var(--creme); margin-top: 6px">AUX NOIX</div>
        </div>
      </div>"""
    js = """
      scene("#s1", 0, D + 1);
      tl.fromTo("#ph", { autoAlpha: 0, x: -300 }, { autoAlpha: 1, x: 0, duration: 0.55, ease: "power2.out" }, 0.15);
      tl.fromTo("#ph img", { scale: 1.0 }, { scale: 1.05, duration: 13, ease: "none" }, 0.15);
      rise("#t0", 0.4); slam("#t1", 0.6, -5);
      tl.fromTo("#ov", { autoAlpha: 0, scale: 2.6, rotation: -50 }, { autoAlpha: 1, scale: 1, rotation: -6, duration: 0.3, ease: "power4.in" }, 1.5);
      burst(1280, 815, 1.8, 14, 330); flash(1.8, 0.4);
      pulse("#ov", 2.4, 2, 1.06);
      tl.fromTo("#nx", { autoAlpha: 0, scale: 0, rotation: -90 }, { autoAlpha: 1, scale: 1, rotation: 10, duration: 0.5, ease: "back.out(2.2)" }, 3.6);
      burst(1630, 810, 3.9, 12, 280);
      wobble("#nx", 4.3, 5);
      pulse("#t1", 5.5, 3, 1.03);
"""
    return D, "", body, js, '<div id="legal" class="zs it">Photo non contractuelle</div>'


# ───────────────────────────── 4. Teaser galettes (alternance 25 → 29/12) ─────────────────────────────
def teaser():
    D = 8
    fev = "".join(f'<img class="photo fv" src="assets/img/feve-{i + 1:02d}.png" alt="" style="left: {110 + i * 172}px; top: {720 + (i % 2) * 60}px; width: 170px; height: 220px" />' for i in range(10))
    body = f"""
      <div class="scene" id="s1" style="visibility: visible">{bg("bg-creme", "b1")}
        <div id="gal" style="position: absolute; left: 60px; top: 150px; width: 820px; height: 560px">{galette_svg()}</div>
        <div class="an" id="t1" style="position: absolute; left: 930px; top: 150px; font-size: 160px; color: var(--choco); text-shadow: 0 8px 0 var(--cu-3)">LES GALETTES</div>
        <div class="an" id="t2" style="position: absolute; left: 930px; top: 330px; font-size: 200px; color: var(--rouge); text-shadow: 0 10px 0 var(--choco-2)">ARRIVENT !</div>
        <div id="t3" style="position: absolute; left: 930px; top: 580px"><span class="pill choco an" style="font-size: 50px">BIENTÔT CHEZ GALZIN · AVEC LES MINIONS</span></div>
        {fev}
      </div>"""
    js = """
      scene("#s1", 0, D + 1);
      tl.fromTo("#gal", { autoAlpha: 0, x: -200 }, { autoAlpha: 1, x: 0, duration: 0.8, ease: "power2.out" }, 0.1);
      tl.fromTo("#gal img", { scale: 1 }, { scale: 1.05, duration: 7, ease: "none" }, 0.9);
      slam("#t1", 0.4, -6); slam("#t2", 0.9, 6); burst(960, 470, 1.15, 20, 640); flash(1.15, 0.5);
      pop("#t3", 1.7, { y: 60 });
      tl.fromTo(".fv", { autoAlpha: 0, y: 500, rotation: -25 }, { autoAlpha: 1, y: 0, rotation: 0, duration: 0.45, stagger: 0.08, ease: "back.out(1.7)" }, 2.2);
      tl.to(".fv", { y: -26, duration: 0.35, yoyo: true, repeat: 7, stagger: 0.05, ease: "sine.inOut" }, 3.2);
      pulse("#t2", 3.0, 4, 1.05);
"""
    return D, "", body, js, ""


# ───────────────────────────── 5. Galettes × Minions (10 fèves) ─────────────────────────────
def minions():
    D = 10
    grid = "".join(f'<div class="fb" id="f{i}" style="left: {150 + (i % 5) * 330}px; top: {i // 5 * 330 + 300}px"><img src="assets/img/feve-{i + 1:02d}.png" alt="" /><div class="an">{n}</div></div>' for i, n in enumerate(FEVES))
    css = """
      .fb { position: absolute; width: 300px; height: 310px; text-align: center; }
      .fb img { width: 230px; height: 250px; object-fit: contain; filter: drop-shadow(0 12px 10px rgba(0,0,0,.4)); }
      .fb div { font-size: 34px; color: var(--creme); margin-top: -6px; text-shadow: 0 4px 0 var(--choco-2); }
      #hero { position: absolute; left: 1400px; top: 260px; width: 460px; height: 580px; object-fit: contain; filter: drop-shadow(0 30px 24px rgba(0,0,0,.45)); }"""
    body = f"""
      <div class="scene" id="s1" style="visibility: visible">{bg("bg-rouge", "b1")}
        <div class="an sh" id="a1" style="position: absolute; left: 140px; top: 210px; font-size: 100px; color: var(--cu-3)">GALZIN × LES MINIONS</div>
        <div class="an sh" id="a2" style="position: absolute; left: 140px; top: 340px; font-size: 190px; line-height: 0.95">10 FÈVES<br />À COLLECTIONNER</div>
        <img id="hero" src="assets/img/feve-10.png" alt="Fève Minion champion" />
      </div>
      <div class="scene" id="s2">{bg("bg-choco", "b2")}
        <div class="c an sh" id="g1" style="top: 140px; font-size: 110px">TOUTE <span style="color: var(--cu-3)">L'ÉQUIPE</span></div>
        {grid}
      </div>
      <div class="scene" id="s3">{bg("bg-creme", "b3")}
        <div id="gal" style="position: absolute; left: 60px; top: 230px; width: 760px; height: 560px">{galette_svg()}</div>
        <div class="an" id="q1" style="position: absolute; left: 860px; top: 230px; font-size: 140px; color: var(--choco); text-shadow: 0 8px 0 var(--cu-3)">QUEL CHAMPION</div>
        <div class="an" id="q2" style="position: absolute; left: 860px; top: 410px; font-size: 140px; color: var(--rouge); text-shadow: 0 10px 0 var(--choco-2)">SE CACHE DANS</div>
        <div class="an" id="q3" style="position: absolute; left: 860px; top: 590px; font-size: 140px; color: var(--choco); text-shadow: 0 8px 0 var(--cu-3)">VOTRE GALETTE ?</div>
      </div>"""
    js = """
      scene("#s1", 0, 3.2);
      rise("#a1", 0.2); slam("#a2", 0.5, -5); flash(0.8, 0.4);
      tl.fromTo("#hero", { autoAlpha: 0, y: 600, rotation: 20 }, { autoAlpha: 1, y: 0, rotation: -4, duration: 0.55, ease: "back.out(1.6)" }, 0.9);
      burst(1630, 550, 1.3, 16, 420);
      wobble("#hero", 1.6, 4);
      scene("#s2", 3.2, 6.8); flash(3.2);
      rise("#g1", 3.25);
      tl.fromTo("#s2 .fb", { autoAlpha: 0, scale: 0, rotation: -30 }, { autoAlpha: 1, scale: 1, rotation: 0, duration: 0.35, stagger: 0.12, ease: "back.out(2.2)" }, 3.45);
      tl.to("#s2 .fb", { y: -20, duration: 0.3, yoyo: true, repeat: 3, stagger: 0.05, ease: "sine.inOut" }, 5.0);
      scene("#s3", 6.8, D + 1); flash(6.8);
      tl.fromTo("#gal", { autoAlpha: 0, x: -200 }, { autoAlpha: 1, x: 0, duration: 0.7, ease: "power2.out" }, 6.85);
      slam("#q1", 7.0, -4); slam("#q2", 7.35, 4); slam("#q3", 7.7, -4); burst(960, 520, 8.0, 18, 640);
      pulse("#q3", 8.4, 2, 1.05);
"""
    return D, css, body, js, '<div id="legal" class="zs it">Fèves selon arrivage · visuels non contractuels</div>'


# ───────────────────────────── 6. Galettes : prix par parts ─────────────────────────────
def prix():
    D = 8
    rows = [("4", "12,90"), ("6", "17,90"), ("8", "22,90")]
    body = f"""
      <div class="scene" id="s1" style="visibility: visible">{bg("bg-choco", "b1")}
        <div id="gal" style="position: absolute; left: 60px; top: 300px; width: 820px; height: 570px">{galette_svg()}</div>
        <img class="photo" id="fv" src="assets/img/feve-06.png" alt="" style="left: 640px; top: 600px; width: 240px; height: 300px" />
        <div class="an sh" id="t1" style="position: absolute; left: 950px; top: 120px; font-size: 150px">LA GALETTE</div>
        <div class="an sh" id="t2" style="position: absolute; left: 950px; top: 270px; font-size: 150px; color: var(--cu-3)">DES ROIS</div>
""" + "".join(f"""        <div class="row" id="r{i}" style="position: absolute; left: 950px; top: {460 + i * 175}px; width: 880px; height: 150px">
          <div class="an" style="position: absolute; left: 0; top: 10px; font-size: 110px">{p} <span style="font-size: 60px">PARTS</span></div>
          <div class="oval" style="left: 440px; top: -8px; width: 360px; height: 160px; line-height: 140px; font-size: 90px; transform: rotate(-5deg)">{e}<small>&nbsp;€</small></div>
        </div>
""" for i, (p, e) in enumerate(rows)) + "      </div>"
    js = """
      scene("#s1", 0, D + 1);
      tl.fromTo("#gal", { autoAlpha: 0, x: -300 }, { autoAlpha: 1, x: 0, duration: 0.8, ease: "power2.out" }, 0.1);
      tl.fromTo("#fv", { autoAlpha: 0, y: 400, rotation: 30 }, { autoAlpha: 1, y: 0, rotation: -8, duration: 0.5, ease: "back.out(1.8)" }, 0.9);
      wobble("#fv", 1.5, 6);
      slam("#t1", 0.3, -5); slam("#t2", 0.6, 5); flash(0.9, 0.4);
      [0, 1, 2].forEach((i) => { tl.fromTo("#r" + i, { autoAlpha: 0, x: 600 }, { autoAlpha: 1, x: 0, duration: 0.4, ease: "back.out(1.6)" }, 1.4 + i * 0.55);
        burst(1600, 535 + i * 175, 1.65 + i * 0.55, 8, 200); });
      [0, 1, 2].forEach((i) => pulse("#r" + i + " .oval", 3.6 + i * 0.35, 1, 1.08));
"""
    return D, "", body, js, '<div id="legal" class="zs it">Visuel non contractuel</div>'


# ───────────────────────────── 7. Galettes : les 3 parfums ─────────────────────────────
def parfums():
    D = 9
    P = [("FRANGIPANE", "l'incontournable", ("#f6c46a", "#c9822f", "#8a4a1c", "#a8621f"), "bg-choco"),
         ("NUTELLA", "pour les gourmands", ("#c98a4a", "#6b3a1c", "#3b1f0e", "#3b1f0e"), "bg-rouge"),
         ("POMME", "fruitée et fondante", ("#f8d77a", "#d79a3a", "#8a4a1c", "#b06a22"), "bg-choco")]
    cards = "".join(f"""
        <div class="card" id="p{i}" style="left: {120 + i * 580}px">
          <div class="gw">{galette_svg(*c)}</div>
          <div class="an nm">{n}</div>
          <div class="zs it sb">{s}</div>
        </div>""" for i, (n, s, c, _) in enumerate(P))
    css = """
      .card { position: absolute; top: 300px; width: 520px; height: 650px; border-radius: 40px; background: var(--creme); border: 10px solid var(--choco-2); box-shadow: 0 18px 0 var(--choco-2); text-align: center; color: var(--choco); }
      .card .gw { width: 440px; height: 330px; margin: 50px auto 30px; }
      .card .nm { font-size: 100px; margin-top: 10px; }
      .card .sb { font-size: 46px; color: var(--rouge); }"""
    body = f"""
      <div class="scene" id="s1" style="visibility: visible">{bg("bg-rouge", "b1")}
        <div class="c an sh" id="t1" style="top: 100px; font-size: 150px">3 GALETTES, <span style="color: var(--cu-3)">3 ENVIES</span></div>
        {cards}
      </div>"""
    js = """
      scene("#s1", 0, D + 1);
      slam("#t1", 0.2, -4); flash(0.5, 0.4);
      [0, 1, 2].forEach((i) => {
        tl.fromTo("#p" + i, { autoAlpha: 0, y: 700, rotation: i === 1 ? 0 : (i ? 14 : -14) }, { autoAlpha: 1, y: 0, rotation: i === 1 ? 0 : (i ? 3 : -3), duration: 0.5, ease: "back.out(1.5)" }, 0.8 + i * 0.6);
        burst(380 + i * 580, 520, 1.1 + i * 0.6, 10, 300);
        pulse("#p" + i, 3.6 + i * 1.3, 1, 1.07);
      });
"""
    return D, css, body, js, '<div id="legal" class="zs it">Visuels non contractuels</div>'


PROJECTS = [
    ("galzin-flash-buches-moins10", lambda: moins10(False)),
    ("galzin-flash-buches-dernier-jour", lambda: moins10(True)),
    ("galzin-flash-buches-boutique", boutique),
    ("galzin-flash-buches", buches),
    ("galzin-flash-pain-figues", figues),
    ("galzin-flash-galettes-teaser", teaser),
    ("galzin-flash-galettes-minions", minions),
    ("galzin-flash-galettes-prix", prix),
    ("galzin-flash-galettes-parfums", parfums),
]
TPL = os.path.join(V, "galzin-buches-tiktok")
KCALM = 1.5


def write(name, fn):
    D, css, body, js, legal = fn()
    K = 1.0 if name == "galzin-flash-buches" else KCALM
    D = round(D * K, 2)
    P = os.path.join(V, name)
    for d in ["assets/img", "assets/fonts", "assets/vendor", "renders"]:
        os.makedirs(os.path.join(P, d), exist_ok=True)
    shutil.copy(os.path.join(TPL, "assets/vendor/gsap.min.js"), os.path.join(P, "assets/vendor"))
    for f in FONTS:
        shutil.copy(os.path.join(FONT_SRC, f), os.path.join(P, "assets/fonts"))
    if name == "galzin-flash-buches":  # seamless loop: logo already in place on frame 0
        HEAD_ = HEAD.replace('tl.fromTo("#logo", { autoAlpha: 0, scale: 0.3, rotation: -120 }, { autoAlpha: 1, scale: 1, rotation: 0, duration: 0.5, ease: "back.out(1.8)" }, 0.05);', "")
    else:
        HEAD_ = HEAD
    html = HEAD_.replace("{{CSS}}", css).replace("{{BODY}}", body).replace("{{JS}}", js).replace("{{D}}", str(D)).replace("{{K}}", str(K)).replace("{{LEGAL}}", legal)
    for f, src in IMG.items():
        if "assets/img/" + f in html:
            shutil.copy(src, os.path.join(P, "assets/img", f))
    for f in ["CLAUDE.md", "AGENTS.md", "hyperframes.json"]:
        shutil.copy(os.path.join(TPL, f), P)
    json.dump({"id": name, "name": name, "createdAt": "2026-12-16T10:00:00.000Z"}, open(os.path.join(P, "meta.json"), "w"), indent=2)
    pkg = json.load(open(os.path.join(TPL, "package.json")))
    pkg["name"] = name
    json.dump(pkg, open(os.path.join(P, "package.json"), "w"), indent=2)
    open(os.path.join(P, "index.html"), "w").write(html)
    print(name, D)


if __name__ == "__main__":
    import sys
    only = sys.argv[1:]
    for name, fn in PROJECTS:
        if not only or name in only:
            write(name, fn)
