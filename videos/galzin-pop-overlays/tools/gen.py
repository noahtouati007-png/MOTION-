# Overlays « pop » à incruster dans CapCut (1080×1920, fond transparent → rendu MOV alpha + MP4 fond vert).
# python3 tools/gen.py   → (re)crée videos/galzin-pop-{site,code,buches,moins10}
# Charte galzin-da : Anton (≈ Impact) + Zilla Slab (≈ Eroika Slab), chocolat / crème / cuivre / orange-rouge.
# Fond vert : pas d'ombres floues ni de vert dans les éléments (contours et ombres pleines, pour un détourage net).
import json
import os
import shutil

V = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TPL = os.path.join(V, "galzin-buches-tiktok")
IMG = os.path.join(TPL, "assets", "img")
FONTS = ["anton-latin-400-normal.woff2", "zilla-slab-latin-700-normal.woff2", "zilla-slab-latin-700-italic.woff2"]
FONT_SRC = os.path.join(V, "..", ".claude", "skills", "galzin-da", "assets", "fonts-apercu")

HEAD = """<!doctype html>
<html lang="fr">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/vendor/gsap.min.js"></script>
    <style>
      @font-face { font-family: "Anton"; src: url("assets/fonts/anton-latin-400-normal.woff2") format("woff2"); }
      @font-face { font-family: "Zilla"; font-weight: 700; src: url("assets/fonts/zilla-slab-latin-700-normal.woff2") format("woff2"); }
      @font-face { font-family: "Zilla"; font-weight: 700; font-style: italic; src: url("assets/fonts/zilla-slab-latin-700-italic.woff2") format("woff2"); }
      :root { --choco: #5c2e15; --choco-2: #3b1f0e; --creme: #fdf0e2; --sable: #eeddc5; --caramel: #c58243;
              --orange: #e8721d; --rouge: #e30f20; --cuivre-1: #8a4a1c; --cuivre-2: #d89d58; --cuivre-3: #f1c680; }
      * { margin: 0; padding: 0; box-sizing: border-box; }
      html, body { width: 1080px; height: 1920px; overflow: hidden; background: transparent; }
      #root { position: relative; width: 1080px; height: 1920px; overflow: hidden; background: transparent; }
      .ring { position: absolute; width: 200px; height: 200px; margin: -100px 0 0 -100px; border-radius: 50%; }
      .sp { position: absolute; width: 46px; height: 46px; margin: -23px 0 0 -23px; }
      .an { font-family: "Anton", sans-serif; font-weight: 400; }
      .zs { font-family: "Zilla", serif; font-weight: 700; }
{{CSS}}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{{D}}" data-width="1080" data-height="1920">
{{BODY}}
    </div>
    <script>
      const root = document.getElementById("root");
      const tl = gsap.timeline({ paused: true });
      const COLORS = ["#f1c680", "#fdf0e2", "#e8721d", "#c58243", "#e30f20", "#fdf0e2"];
      // Burst at (x, y): two rings + n star sparks flying out (seek-safe, deterministic).
      function burst(x, y, t, n, r, size) {
        size = size || 1;
        ["#e8721d", "#fdf0e2"].forEach((c, k) => {
          const d = document.createElement("div");
          d.className = "ring";
          Object.assign(d.style, { left: x + "px", top: y + "px", border: (k ? 8 : 14) + "px solid " + c });
          root.appendChild(d);
          gsap.set(d, { autoAlpha: 0 });
          tl.fromTo(d, { autoAlpha: 1, scale: 0.2 }, { autoAlpha: 0, scale: (k ? 4.2 : 5.5) * size, duration: 0.55, ease: "power2.out", immediateRender: false }, t + 0.05 + k * 0.08);
        });
        for (let i = 0; i < n; i++) {
          const s = document.createElementNS("http://www.w3.org/2000/svg", "svg");
          s.setAttribute("viewBox", "0 0 34 34");
          s.setAttribute("class", "sp");
          s.style.left = x + "px"; s.style.top = y + "px";
          s.innerHTML = '<path d="M17 0 L21 13 L34 17 L21 21 L17 34 L13 21 L0 17 L13 13 Z" fill="' + COLORS[i % COLORS.length] + '" stroke="#3b1f0e" stroke-width="1.5"/>';
          root.appendChild(s);
          gsap.set(s, { autoAlpha: 0 });
          const a = (i / n) * Math.PI * 2 + 0.2, rr = r + (i % 3) * r * 0.2;
          tl.fromTo(s, { autoAlpha: 1, x: 0, y: 0, scale: 0.4 * size, rotation: 0 },
            { x: Math.cos(a) * rr, y: Math.sin(a) * rr * 0.9, scale: (1.3 - (i % 3) * 0.25) * size, rotation: 200, duration: 0.7, ease: "power3.out", immediateRender: false }, t + 0.07);
          tl.to(s, { autoAlpha: 0, scale: 0.2, duration: 0.3 }, t + 0.55 + (i % 4) * 0.06);
        }
      }
      // Pop out of the hand (from below), overshoot, settle.
      function popIn(sel, t, o) {
        o = o || {};
        gsap.set(sel, { autoAlpha: 0, scale: 0, y: o.y === undefined ? 380 : o.y, rotation: o.rot === undefined ? -18 : o.rot });
        tl.to(sel, { autoAlpha: 1, duration: 0.05 }, t);
        tl.to(sel, { scale: 1.12, y: -20, rotation: 4, duration: 0.38, ease: "back.out(2.2)" }, t);
        tl.to(sel, { scale: 1, y: 0, rotation: 0, duration: 0.25, ease: "power2.out" }, t + 0.38);
      }
      // Anticipation, then spins back down into the hand.
      function popOut(sel, t, o) {
        o = o || {};
        tl.to(sel, { scale: 1.08, y: -40, duration: 0.15, ease: "power2.out" }, t);
        tl.to(sel, { scale: 0, y: o.y === undefined ? 380 : o.y, rotation: o.rot === undefined ? 200 : o.rot, duration: 0.45, ease: "back.in(1.6)" }, t + 0.15);
        tl.to(sel, { autoAlpha: 0, duration: 0.05 }, t + 0.58);
      }
{{JS}}
      window.__timelines = window.__timelines || {};
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
"""

CURSOR = ('<svg viewBox="0 0 60 80" style="width: 100%; height: 100%"><path d="M6 4 L6 64 L20 51 L30 74 L41 69 L31 47 L50 47 Z" '
          'fill="#fdf0e2" stroke="#3b1f0e" stroke-width="5" stroke-linejoin="round" /></svg>')


def site():
    D = 5
    css = """
      #site { position: absolute; left: 60px; top: 840px; width: 960px; height: 260px; transform-origin: 50% 100%; }
      #pill { position: absolute; left: 110px; top: 20px; width: 840px; height: 220px; border-radius: 110px; background: var(--creme);
              border: 12px solid var(--choco-2); box-shadow: 0 16px 0 var(--choco-2); }
      #url { position: absolute; left: 150px; right: 0; top: 0; line-height: 196px; text-align: center; font-size: 150px; color: var(--choco); white-space: nowrap; letter-spacing: -1px; }
      #url b { color: var(--rouge); }
      #logo { position: absolute; left: 0; top: 0; width: 260px; height: 260px; border-radius: 50%; border: 10px solid var(--choco-2); background: var(--creme); }
      #logo img { width: 100%; height: 100%; border-radius: 50%; display: block; }
      #tag { position: absolute; left: 330px; top: -78px; padding: 6px 30px; background: linear-gradient(90deg, var(--orange), var(--rouge)); color: var(--creme);
             font-size: 62px; line-height: 1.1; letter-spacing: 3px; border: 8px solid var(--choco-2); border-radius: 16px; transform: rotate(-4deg); white-space: nowrap; }
      #cur { position: absolute; left: 770px; top: 1050px; width: 120px; height: 160px; }"""
    body = f"""
      <div id="site">
        <div id="pill"><div id="url" class="zs">galzin<b>.</b>fr</div></div>
        <div id="logo"><img src="assets/img/galzin-logo.png" alt="Galzin" /></div>
        <div id="tag" class="an">RENDEZ-VOUS SUR</div>
      </div>
      <div id="cur">{CURSOR}</div>"""
    js = """
      popIn("#site", 0.05);
      burst(540, 970, 0.05, 16, 470);
      gsap.set("#tag", { autoAlpha: 0, scale: 0 });
      tl.to("#tag", { autoAlpha: 1, scale: 1, duration: 0.35, ease: "back.out(2.5)" }, 0.5);
      tl.fromTo("#logo", { rotation: -200 }, { rotation: 0, duration: 0.7, ease: "back.out(1.4)", immediateRender: false }, 0.1);
      // the cursor comes in and clicks the address
      gsap.set("#cur", { autoAlpha: 0, x: 220, y: 300 });
      tl.to("#cur", { autoAlpha: 1, x: 0, y: 0, duration: 0.5, ease: "power3.out" }, 0.9);
      tl.to("#cur", { scale: 0.82, duration: 0.09, yoyo: true, repeat: 1 }, 1.45);
      tl.to("#pill", { scale: 0.95, duration: 0.09, yoyo: true, repeat: 1 }, 1.45);
      burst(830, 1060, 1.45, 8, 160, 0.6);
      tl.to("#cur", { autoAlpha: 0, x: 200, y: 260, duration: 0.4, ease: "power2.in" }, 2.1);
      // float
      tl.to("#site", { y: -18, duration: 0.6, ease: "sine.inOut", yoyo: true, repeat: 3 }, 1.7);
      tl.to("#tag", { rotation: 2, duration: 0.6, ease: "sine.inOut", yoyo: true, repeat: 3 }, 1.7);
      popOut("#site", 4.15);
"""
    return D, css, body, js


def code():
    D = 5.5
    letters = "".join(f'<span class="l">{c}</span>' for c in "GALZIN-BUCHE-2026")
    css = """
      #tk { position: absolute; left: 60px; top: 700px; width: 960px; height: 560px; transform-origin: 50% 100%; }
      #card { position: absolute; inset: 0; border-radius: 40px; background: var(--creme); border: 12px solid var(--choco-2); box-shadow: 0 18px 0 var(--choco-2); overflow: hidden; }
      #band { position: absolute; left: 0; right: 0; top: 0; height: 150px; background: var(--choco); }
      #band svg { position: absolute; left: 0; bottom: -38px; width: 100%; height: 40px; }
      #hd { position: absolute; left: 0; right: 0; top: 14px; text-align: center; font-size: 100px; line-height: 1.2; letter-spacing: 8px; color: var(--creme); }
      #box { position: absolute; left: 50px; right: 50px; top: 215px; height: 170px; border: 8px dashed var(--caramel); border-radius: 24px; background: #fff8ee; }
      #cd { position: absolute; left: 0; right: 0; top: 0; line-height: 154px; text-align: center; font-size: 104px; color: var(--choco); white-space: nowrap; letter-spacing: 1px; }
      #cd .l { display: inline-block; }
      #sub { position: absolute; left: 0; right: 0; top: 405px; text-align: center; font-size: 64px; font-style: italic; color: var(--rouge); white-space: nowrap; }
      #sub2 { position: absolute; left: 0; right: 0; top: 478px; text-align: center; font-size: 40px; color: var(--choco); white-space: nowrap; }
      #shine { position: absolute; top: -50px; left: -300px; width: 160px; height: 700px; background: linear-gradient(90deg, rgba(255,255,255,0), rgba(255,255,255,.75), rgba(255,255,255,0)); transform: rotate(18deg); }
      #badge { position: absolute; left: 790px; top: -110px; width: 240px; height: 240px; border-radius: 50%;
               background: linear-gradient(135deg, var(--orange), var(--rouge)); border: 10px solid var(--choco-2); color: var(--creme);
               text-align: center; font-size: 96px; line-height: 220px; white-space: nowrap; transform: rotate(12deg); }"""
    body = f"""
      <div id="tk">
        <div id="card">
          <div id="band"><svg viewBox="0 0 960 40" preserveAspectRatio="none"><path d="M0 0 H960 V10 Q900 40 840 10 T720 10 T600 10 T480 10 T360 10 T240 10 T120 10 T0 10 Z" fill="#5c2e15" /></svg></div>
          <div id="hd" class="an">CODE PROMO</div>
          <div id="box"><div id="cd" class="an">{letters}</div></div>
          <div id="sub" class="zs">-10 % sur votre bûche de Noël</div>
          <div id="sub2" class="zs">en précommande sur galzin.fr · jusqu'au 18/12</div>
          <div id="shine"></div>
        </div>
        <div id="badge" class="an">-10%</div>
      </div>"""
    js = """
      popIn("#tk", 0.05);
      burst(540, 980, 0.05, 18, 520);
      // the code letters pop one by one
      gsap.set("#cd .l", { autoAlpha: 0, scale: 0, y: 30 });
      tl.to("#cd .l", { autoAlpha: 1, scale: 1, y: 0, duration: 0.3, stagger: 0.04, ease: "back.out(3)" }, 0.45);
      gsap.set(["#sub", "#sub2"], { autoAlpha: 0, y: 30 });
      tl.to("#sub", { autoAlpha: 1, y: 0, duration: 0.35, ease: "back.out(2)" }, 1.15);
      tl.to("#sub2", { autoAlpha: 1, y: 0, duration: 0.35, ease: "power2.out" }, 1.3);
      gsap.set("#badge", { autoAlpha: 0, scale: 3, rotation: -30 });
      tl.to("#badge", { autoAlpha: 1, scale: 1, rotation: 12, duration: 0.35, ease: "back.out(1.8)" }, 1.4);
      burst(910, 790, 1.45, 10, 220, 0.7);
      tl.to("#badge", { scale: 1.1, duration: 0.25, ease: "sine.inOut", yoyo: true, repeat: 5 }, 2.0);
      tl.fromTo("#shine", { x: 0 }, { x: 1500, duration: 0.7, ease: "power2.inOut", immediateRender: false }, 1.7);
      tl.fromTo("#shine", { x: 0 }, { x: 1500, duration: 0.7, ease: "power2.inOut", immediateRender: false }, 3.3);
      tl.to("#tk", { y: -16, duration: 0.7, ease: "sine.inOut", yoyo: true, repeat: 3 }, 1.8);
      popOut("#tk", 4.6);
"""
    return D, css, body, js


BUCHES = [  # name, image, x centre, y centre, width (symmetric arch above the head)
    ("Citron-Pistache", "citron-pistache.png", 119, 709, 290),
    ("Trois Chocolats", "trois-chocolats.png", 201, 529, 290),
    ("Cœur d'Hiver", "coeur-hiver.png", 352, 405, 290),
    ("Crème des bois", "creme-des-bois.png", 540, 360, 290),
    ("Casse-Noisette", "casse-noisette.png", 728, 405, 290),
    ("Omelette Norvégienne", "omelette-norvegienne.png", 879, 529, 290),
    ("Pavlova", "pavlova.png", 961, 709, 250),
]


def buches():
    D = 6
    css = """
      .bu { position: absolute; transform-origin: 50% 80%; }
      .bu img { display: block; width: 100%; }"""
    body = "\n".join(f'      <div class="bu" id="b{i}" style="left: {x - w // 2}px; top: {y - w // 2}px; width: {w}px"><img src="assets/img/{f}" alt="Bûche {n}" /></div>'
                     for i, (n, f, x, y, w) in enumerate(BUCHES))
    js = ""
    for i, (n, f, x, y, w) in enumerate(BUCHES):
        t = 0.1 + i * 0.14
        js += f"""
      popIn("#b{i}", {t:.2f}, {{ y: 140, rot: {-20 if i % 2 else 20} }});
      burst({x}, {y}, {t:.2f}, 8, 190, 0.55);
      tl.to("#b{i}", {{ y: -16, rotation: {2 if i % 2 else -2}, duration: {0.55 + (i % 3) * 0.08:.2f}, ease: "sine.inOut", yoyo: true, repeat: 3 }}, {1.3 + (i % 3) * 0.07:.2f});
      popOut("#b{i}", {4.6 + (6 - i) * 0.08:.2f}, {{ y: 140, rot: {-160 if i % 2 else 160} }});"""
    return D, css, body, js


def moins10():
    D = 4.5
    import math
    pts = []
    for k in range(32):
        r = 400 if k % 2 == 0 else 330
        a = k * math.pi / 16 - math.pi / 2
        pts.append(f"{500 + r * math.cos(a):.1f},{500 + r * math.sin(a):.1f}")
    star = ('<svg viewBox="0 0 1000 1000" style="position: absolute; inset: 0; width: 100%; height: 100%"><defs><linearGradient id="og" x1="0" y1="0" x2="1" y2="1">'
            '<stop offset="0" stop-color="#e8721d" /><stop offset="1" stop-color="#e30f20" /></linearGradient></defs>'
            f'<polygon points="{" ".join(pts)}" fill="#3b1f0e" transform="translate(0 22)" />'
            f'<polygon points="{" ".join(pts)}" fill="url(#og)" stroke="#3b1f0e" stroke-width="16" stroke-linejoin="round" /></svg>')
    css = """
      #bam { position: absolute; left: 40px; top: 460px; width: 1000px; height: 1000px; }
      #star { position: absolute; inset: 0; }
      #txt { position: absolute; left: 0; right: 0; top: 260px; text-align: center; font-size: 330px; line-height: 1; color: var(--creme); white-space: nowrap; text-shadow: 0 14px 0 var(--choco-2); letter-spacing: -4px; }
      #txt small { font-size: 0.62em; letter-spacing: 0; }
      #rib { position: absolute; left: 70px; right: 70px; top: 650px; height: 150px; background: var(--choco); border: 10px solid var(--choco-2); border-radius: 22px;
             color: var(--creme); text-align: center; font-size: 84px; line-height: 128px; white-space: nowrap; letter-spacing: 4px; transform: rotate(-4deg); box-shadow: 0 14px 0 var(--choco-2); }
      #rib b { color: var(--cuivre-3); font-weight: 400; }"""
    body = f"""
      <div id="bam">
        <div id="star">{star}</div>
        <div id="txt" class="an">-10<small>%</small></div>
        <div id="rib" class="an">SUR VOTRE <b>COMMANDE</b></div>
      </div>"""
    js = """
      // BAM: slams in from big, shakes, then the ribbon pops
      gsap.set("#bam", { autoAlpha: 0, scale: 2.6, rotation: -25 });
      tl.to("#bam", { autoAlpha: 1, duration: 0.05 }, 0.05);
      tl.to("#bam", { scale: 0.92, rotation: 4, duration: 0.22, ease: "power4.in" }, 0.05);
      tl.to("#bam", { scale: 1, rotation: 0, duration: 0.3, ease: "back.out(3)" }, 0.27);
      burst(540, 960, 0.25, 20, 560, 1.2);
      tl.to("#bam", { x: 14, duration: 0.04, yoyo: true, repeat: 5, ease: "none" }, 0.27);
      tl.fromTo("#star", { rotation: 0 }, { rotation: 40, duration: 4.0, ease: "none", immediateRender: false }, 0.05);
      gsap.set("#rib", { autoAlpha: 0, scale: 0, rotation: -20 });
      tl.to("#rib", { autoAlpha: 1, scale: 1, rotation: -4, duration: 0.4, ease: "back.out(2.4)" }, 0.55);
      tl.to("#txt", { scale: 1.08, duration: 0.3, ease: "sine.inOut", yoyo: true, repeat: 5 }, 1.0);
      popOut("#bam", 3.65, { y: 200, rot: 120 });
"""
    return D, css, body, js


def write(name, fn):
    D, css, body, js = fn()
    P = os.path.join(V, name)
    for d in ["assets/img", "assets/fonts", "assets/vendor", "renders"]:
        os.makedirs(os.path.join(P, d), exist_ok=True)
    shutil.copy(os.path.join(TPL, "assets/vendor/gsap.min.js"), os.path.join(P, "assets/vendor"))
    for f in FONTS:
        shutil.copy(os.path.join(FONT_SRC, f), os.path.join(P, "assets/fonts"))
    imgs = ["galzin-logo.png"] if name == "galzin-pop-site" else [b[1] for b in BUCHES] if name == "galzin-pop-buches" else []
    for f in imgs:
        shutil.copy(os.path.join(IMG, f), os.path.join(P, "assets/img"))
    for f in ["CLAUDE.md", "AGENTS.md", "hyperframes.json"]:
        if os.path.exists(os.path.join(TPL, f)):
            shutil.copy(os.path.join(TPL, f), P)
    json.dump({"id": name, "name": name, "createdAt": "2026-12-02T14:00:00.000Z"}, open(os.path.join(P, "meta.json"), "w"), indent=2)
    pkg = json.load(open(os.path.join(TPL, "package.json")))
    pkg["name"] = name
    json.dump(pkg, open(os.path.join(P, "package.json"), "w"), indent=2)
    open(os.path.join(P, "index.html"), "w").write(HEAD.replace("{{CSS}}", css).replace("{{BODY}}", body).replace("{{JS}}", js).replace("{{D}}", str(D)))
    print(name, D)


if __name__ == "__main__":
    write("galzin-pop-site", site)
    write("galzin-pop-code", code)
    write("galzin-pop-buches", buches)
    write("galzin-pop-moins10", moins10)
