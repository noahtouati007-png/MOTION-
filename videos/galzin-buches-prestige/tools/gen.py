# TV 16:9 muette « Présentation des bûches de Noël » (50 s, en boucle) — 5 Prestige + 2 glacées, avec descriptions.
# python3 tools/gen.py → index.html (garde le <head>/CSS et le décor du fichier existant)
import os, re
PRJ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(PRJ, "index.html")).read()
D = 50
head = src[:src.index("      <!-- Intro -->")]
head = re.sub(r'data-duration="[\d.]+"', f'data-duration="{D}"', head)
# layout with descriptions back
head = re.sub(r"(\.name \{\s*position: absolute;\s*left: 1080px;\s*)top: \d+px;", r"\1top: 312px;", head)
head = re.sub(r"(\.prod \.oval \{\s*)left: \d+px;\s*top: \d+px;", r"\1left: 1400px;\n        top: 770px;", head)
head = re.sub(r"(\.tagline \{\s*position: absolute;\s*left: 1084px;\s*)top: \d+px;", r"\1top: 700px;", head)
head = head.replace("        font-size: 48px;\n        letter-spacing: 2px;\n        box-shadow: 0 10px 20px", "        font-size: 42px;\n        letter-spacing: 2px;\n        box-shadow: 0 10px 20px")
s = src.index("    <script>")
js_top = src[s:src.index("      // ════════ TIMELINE")]
js_top = re.sub(r"const D = [\d.]+;", f"const D = {D};", js_top)

P = [
    ("citron-pistache", "BÛCHE PRESTIGE", "Citron-Pistache", "Biscuit joconde pistache, crémeux pistache, mousse citron, chantilly pistache.", "27,50", None),
    ("trois-chocolats", "BÛCHE PRESTIGE", "3 Chocolats", "Biscuit brownies, croustillant caramel beurre salé, mousse chocolat noir, mousse chocolat lait, mousse chocolat blanc, glaçage.", "27,50", "EXISTE AUSSI EN BÛCHETTE !"),
    ("coeur-hiver", "BÛCHE PRESTIGE", "Cœur d'Hiver", "Biscuit chou, croustillant popcorn, mousse fruits rouges, roulé aux fruits rouges, ganache montée chocolat blanc vanille.", "27,50", "EXISTE AUSSI EN BÛCHETTE !"),
    ("creme-des-bois", "BÛCHE PRESTIGE · SANS GLUTEN", "Crème des bois", "Biscuit sans gluten à la pure pâte de marron, streusel, cœur de crème brûlée vanille, mousse légère au marron, compotée de myrtille.", "27,50", None),
    ("casse-noisette", "BÛCHE PRESTIGE", "Casse-Noisette", "Biscuit succès avec éclat de noisette, croustillant praliné, insert praliné, mousse vanille, glaçage chocolat lait.", "27,50", None),
    ("omelette-norvegienne", "BÛCHE GLACÉE", "Omelette Norvégienne", "Génoise vanille, glace vanille, sorbet framboise, meringue italienne, glaçage chocolat blanc rocher.", "27,50", None),
    ("pavlova", "BÛCHE GLACÉE", "Pavlova", "Meringue suisse, sorbet mangue, sorbet passion, sorbet framboise, sorbet cassis, décors chantilly vanillé.", "28,90", None),
]
prods = ""
for i, (img, kick, name, desc, price, tag) in enumerate(P, 1):
    fs = ' style="font-size: 82px"' if len(name) > 15 else ""
    prods += f'''      <div class="scene prod" id="p{i}">
        <div class="shadow"></div>
        <img class="prod-img" src="assets/img/{img}.png" alt="Bûche {name}" />
        <div class="kick">{kick}</div>
        <div class="name"{fs}>{name}</div>
        <div class="desc">{desc}</div>
''' + (f'        <div class="tagline">{tag}</div>\n' if tag else "") + f'''        <div class="oval">{price}<small>&nbsp;€</small></div>
      </div>
'''
LU = ["citron-pistache", "trois-chocolats", "coeur-hiver", "creme-des-bois", "casse-noisette"]
NM = ["Citron-Pistache", "3 Chocolats", "Cœur d'Hiver", "Crème des bois", "Casse-Noisette"]
lu = "".join(f'<div class="lu" id="l{i + 1}" style="left: {15 + i * 380}px; width: 370px"><img src="assets/img/{b}.png" alt="" style="width: 370px; height: 280px" /><div style="top: 285px; font-size: 46px">{n}</div></div>\n        ' for i, (b, n) in enumerate(zip(LU, NM)))
intro = src[src.index("      <!-- Intro -->"):src.index('      <div class="scene prod" id="p1">')]
endc = src[src.index("      <!-- End card -->"):src.index("    <script>")]
body = intro + prods + f'''
      <!-- Line-up -->
      <div class="scene" id="s5">
        <div class="center h" id="s5-t" style="top: 150px; font-size: 170px; letter-spacing: 4px">NOS BÛCHES <span class="gold">PRESTIGE</span></div>
        {lu}<div class="oval" id="s5-oval" style="left: 780px; top: 860px; width: 360px; height: 180px; line-height: 166px; font-size: 92px">27,50<small>&nbsp;€</small></div>
      </div>

''' + endc

T = f'''      // ════════ TIMELINE (50 s) ════════
      const tl = gsap.timeline({{ paused: true }});
      const show = (id, t0, t1) => {{
        tl.set(id, {{ visibility: "visible" }}, t0);
        tl.set(id, {{ visibility: "hidden" }}, t1);
      }};
      tl.fromTo("#rays", {{ rotation: 0 }}, {{ rotation: 30, duration: D, ease: "none" }}, 0);
      flakes.forEach((f) => {{
        const ft = gsap.timeline({{ repeat: Math.ceil(D / f.dur) + 1 }});
        ft.fromTo(f.el, {{ y: -20, x: 0 }}, {{ y: 1100, x: f.drift, duration: f.dur, ease: "none" }});
        const t0 = f.off * f.dur;
        tl.add(ft.tweenFromTo(t0, t0 + D, {{ ease: "none" }}), 0);
      }});
      gBulbs.forEach((b, i) => tl.to(b, {{ opacity: 0.35, duration: 0.45, yoyo: true, repeat: Math.floor(D / 0.9) * 2 - 1, ease: "sine.inOut" }}, (i % 3) * 0.3));
      tl.fromTo("#fade", {{ autoAlpha: 1 }}, {{ autoAlpha: 0, duration: 0.5, ease: "power1.out" }}, 0);
      tl.fromTo("#legal", {{ autoAlpha: 0 }}, {{ autoAlpha: 0.75, duration: 0.5 }}, 1.5);

      // Intro 0 → 4.0
      tl.fromTo("#s0-logo", {{ autoAlpha: 0, scale: 0.5, rotation: -15 }}, {{ autoAlpha: 1, scale: 1, rotation: 0, duration: 0.8, ease: "back.out(1.7)" }}, 0.2);
      tl.fromTo("#s0-k", {{ autoAlpha: 0, clipPath: "inset(0% 100% 0% 0%)" }}, {{ autoAlpha: 1, clipPath: "inset(0% 0% 0% 0%)", duration: 0.8, ease: "power1.inOut" }}, 0.7);
      tl.fromTo("#s0-t", {{ autoAlpha: 0, scale: 0.4 }}, {{ autoAlpha: 1, scale: 1, duration: 0.6, ease: "back.out(2)" }}, 1.2);
      tl.fromTo("#s0-s", {{ autoAlpha: 0, y: 30 }}, {{ autoAlpha: 1, y: 0, duration: 0.5 }}, 1.9);
      tl.to("#s0", {{ autoAlpha: 0, scale: 1.08, duration: 0.4, ease: "power2.in" }}, 3.6);
      tl.set("#s0", {{ visibility: "hidden" }}, 4.0);
      tl.fromTo("#logo-corner", {{ autoAlpha: 0, scale: 0.4 }}, {{ autoAlpha: 1, scale: 1, duration: 0.45, ease: "back.out(2)" }}, 4.0);
      tl.to("#logo-corner", {{ autoAlpha: 0, duration: 0.3 }}, 44.7);

      // 7 bûches, 5.2 s chacune : 4.0 → 40.4
      {[f"#p{i}" for i in range(1, len(P) + 1)]}.forEach((p, i) => {{
        const t0 = 4.0 + i * 5.2;
        show(p, t0, t0 + 5.25);
        tl.fromTo(p + " .prod-img", {{ autoAlpha: 0, x: -900, rotation: -8 }}, {{ autoAlpha: 1, x: 0, rotation: 0, duration: 0.6, ease: "power3.out" }}, t0);
        tl.fromTo(p + " .shadow", {{ autoAlpha: 0, scaleX: 0.4 }}, {{ autoAlpha: 1, scaleX: 1, duration: 0.6, ease: "power3.out" }}, t0);
        tl.fromTo(p + " .prod-img", {{ scale: 1 }}, {{ scale: 1.05, duration: 4.4, ease: "none" }}, t0 + 0.6);
        tl.fromTo(p + " .kick", {{ autoAlpha: 0, x: 60 }}, {{ autoAlpha: 1, x: 0, duration: 0.35, ease: "power2.out" }}, t0 + 0.25);
        tl.fromTo(p + " .name", {{ autoAlpha: 0, x: 80 }}, {{ autoAlpha: 1, x: 0, duration: 0.45, ease: "power3.out" }}, t0 + 0.35);
        tl.fromTo(p + " .desc", {{ autoAlpha: 0, y: 30 }}, {{ autoAlpha: 1, y: 0, duration: 0.5, ease: "power2.out" }}, t0 + 0.7);
        if (document.querySelector(p + " .tagline")) tl.fromTo(p + " .tagline", {{ autoAlpha: 0, scale: 0.6 }}, {{ autoAlpha: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }}, t0 + 1.6);
        tl.fromTo(p + " .oval", {{ autoAlpha: 0, scale: 0.2, rotation: -60 }}, {{ autoAlpha: 1, scale: 1, rotation: -6, duration: 0.55, ease: "back.out(1.7)" }}, t0 + 1.1);
        tl.to(p + " .oval", {{ scale: 1.07, duration: 0.18, yoyo: true, repeat: 1 }}, t0 + 2.0);
        tl.to(p, {{ autoAlpha: 0, x: 120, duration: 0.3, ease: "power2.in" }}, t0 + 4.95);
      }});

      // Les 5 Prestige 40.4 → 45.0
      show("#s5", 40.4, 45.05);
      tl.fromTo("#s5-t", {{ autoAlpha: 0, scale: 0.6 }}, {{ autoAlpha: 1, scale: 1, duration: 0.5, ease: "back.out(1.8)" }}, 40.45);
      ["#l1", "#l2", "#l3", "#l4", "#l5"].forEach((s, i) => {{
        tl.fromTo(s + " img", {{ autoAlpha: 0, y: -380, rotation: -10 + i * 5 }}, {{ autoAlpha: 1, y: 0, rotation: 0, duration: 0.6, ease: "bounce.out" }}, 40.8 + i * 0.15);
        tl.fromTo(s + " div", {{ autoAlpha: 0, y: 20 }}, {{ autoAlpha: 1, y: 0, duration: 0.3 }}, 41.3 + i * 0.15);
      }});
      tl.fromTo("#s5-oval", {{ autoAlpha: 0, scale: 0.2, rotation: -60 }}, {{ autoAlpha: 1, scale: 1, rotation: -5, duration: 0.55, ease: "back.out(1.7)" }}, 42.1);
      tl.to("#s5", {{ autoAlpha: 0, duration: 0.3 }}, 44.7);

      // End card 45.0 → 50
      show("#s6", 45.0, D + 1);
      tl.fromTo("#s6-logo", {{ autoAlpha: 0, scale: 0.5, rotation: -20 }}, {{ autoAlpha: 1, scale: 1, rotation: 0, duration: 0.5, ease: "back.out(1.8)" }}, 45.0);
      tl.fromTo("#s6-t", {{ autoAlpha: 0, scale: 0.6 }}, {{ autoAlpha: 1, scale: 1, duration: 0.5, ease: "back.out(1.8)" }}, 45.15);
      tl.fromTo("#s6-s", {{ autoAlpha: 0, y: 30 }}, {{ autoAlpha: 1, y: 0, duration: 0.4 }}, 45.45);
      tl.fromTo("#s6-url", {{ autoAlpha: 0, scale: 0.6 }}, {{ autoAlpha: 1, scale: 1, duration: 0.45, ease: "back.out(1.8)" }}, 45.65);
      tl.to("#s6-url", {{ scale: 1.05, duration: 0.18, yoyo: true, repeat: 3 }}, 46.5);
      tl.fromTo("#s6-fid", {{ autoAlpha: 0, y: 60 }}, {{ autoAlpha: 1, y: 0, duration: 0.45, ease: "back.out(1.5)" }}, 46.0);
      tl.to("#fade", {{ autoAlpha: 1, duration: 0.55, ease: "power1.in" }}, D - 0.55);

      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
'''
open(os.path.join(PRJ, "index.html"), "w").write(head + body + js_top + T)
print("ok")
