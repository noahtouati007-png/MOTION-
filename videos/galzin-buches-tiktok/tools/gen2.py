# Wave 2 of the "Bûches de Noël 2026" series: more TikToks + Instagram/TikTok stories (1080×1920).
# python3 tools/gen2.py   (reuses the look and helpers of gen.py)
import json
import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen import ARROW, BASE, BUCHES, ROOT, codebox, page  # noqa: E402

TIMES = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "times2.json")))


def write_project(name, fn, seed):
    d = os.path.join(ROOT, name)
    os.makedirs(os.path.join(d, "renders"), exist_ok=True)
    os.makedirs(os.path.join(d, "audio"), exist_ok=True)
    if os.path.exists(os.path.join(d, "assets")):
        shutil.rmtree(os.path.join(d, "assets"))
    shutil.copytree(os.path.join(BASE, "assets"), os.path.join(d, "assets"))
    for f in ("CLAUDE.md", "AGENTS.md", "hyperframes.json"):
        shutil.copy(os.path.join(BASE, f), d)
    pkg = open(os.path.join(BASE, "package.json")).read().replace("galzin-buches-tiktok", name)
    open(os.path.join(d, "package.json"), "w").write(pkg)
    json.dump({"id": name, "name": name, "createdAt": "2026-11-30T14:00:00.000Z"}, open(os.path.join(d, "meta.json"), "w"))
    D, body, T = fn()
    open(os.path.join(d, "index.html"), "w").write(page(D, seed, body, T))
    print(name, D)


# ───────────── STORY · bûche du jour (7 s, music) ─────────────
def story_buche(key):
    b = BUCHES[key]
    extra = {"creme-des-bois": "SANS GLUTEN", "coeur-hiver": "EXISTE AUSSI EN BÛCHETTE"}.get(key)
    body = f"""
      <div class="scene" id="main" style="visibility: visible">
        <div class="center h" id="k" style="top: 290px; font-size: 76px; letter-spacing: 10px; color: var(--yellow)">BÛCHE DU JOUR</div>
        <div class="center name" id="nm" style="top: 380px; font-size: 140px">{b['name']}</div>
        <div class="center it" id="ds" style="top: 540px; font-size: 60px; color: var(--yellow)">{b['desc']}</div>
        <img class="bimg" id="bi" src="assets/img/{b['img']}" alt="{b['name']}" style="left: 60px; top: 620px; width: 960px; height: 640px" />
        <div class="oval" id="ov" style="left: 680px; top: 1080px">27,50<small>&nbsp;€</small></div>
        {f'<div class="center" id="ex" style="top: 640px"><span class="pill red" style="font-size: 56px">{extra}</span></div>' if extra else ''}
        <div class="center" id="cp" style="top: 1330px"><span class="pill goldbg" style="font-size: 66px">-10&nbsp;% AVEC LE CODE GALZIN-BUCHE-2026</span></div>
        <div class="center h" id="ln" style="top: 1460px; font-size: 56px">👆 LIEN DANS LA STORY · JUSQU'AU 18/12</div>
      </div>"""
    T = f"""
      pop("#k", 0.15, {{ y: -30 }});
      tl.fromTo("#bi", {{ autoAlpha: 0, x: -900, rotation: -10 }}, {{ autoAlpha: 1, x: 0, rotation: 0, duration: 0.6, ease: "power3.out" }}, 0.3);
      tl.fromTo("#bi", {{ scale: 1 }}, {{ scale: 1.07, duration: 6, ease: "none" }}, 0.9);
      pop("#nm", 0.7); write("#ds", 1.2, 0.6);
      {'pop("#ex", 1.6, { y: 30 });' if extra else ''}
      tl.fromTo("#ov", {{ autoAlpha: 0, scale: 0.2, rotation: -60 }}, {{ autoAlpha: 1, scale: 1, rotation: -6, duration: 0.5, ease: "back.out(1.7)" }}, 1.9);
      pop("#cp", 2.6, {{ y: 40 }});
      tl.to("#cp", {{ scale: 1.05, duration: 0.15, yoyo: true, repeat: 1 }}, 3.3);
      rise("#ln", 3.4);
      tl.to("#ln", {{ y: -14, duration: 0.3, yoyo: true, repeat: 5, ease: "sine.inOut" }}, 3.9);
"""
    return 7.0, body, T


# ───────────── STORY · code promo (7 s, music) ─────────────
def story_code():
    body = f"""
      <div class="scene" id="main" style="visibility: visible">
        <img id="lg" src="assets/img/galzin-logo.png" alt="Galzin" style="position: absolute; left: 430px; top: 280px; width: 220px; height: 220px; filter: drop-shadow(0 14px 24px rgba(0,0,0,.5))" />
        <div class="center" style="top: 520px"><span class="h gold" id="t10" style="display: inline-block; font-size: 360px">-10&nbsp;%</span></div>
        <div class="center h" id="t2" style="top: 880px; font-size: 100px">SUR NOS BÛCHES DE NOËL</div>
        {codebox("cb", 1030)}
        <div class="center h" id="cop" style="top: 1330px; font-size: 64px">📋 COPIE LE CODE · <span style="color: var(--yellow)">GALZIN.FR</span></div>
        <div class="center it" id="lim" style="top: 1430px; font-size: 46px">en précommande, jusqu'au vendredi 18 décembre inclus</div>
      </div>"""
    T = """
      pop("#lg", 0.15, { rotation: -20 });
      slam("#t10", 0.5, -4); tl.to("#t10", { scale: 1.06, duration: 0.14, yoyo: true, repeat: 1 }, 0.85);
      rise("#t2", 1.1);
      tl.fromTo("#cb", { autoAlpha: 0, y: 120 }, { autoAlpha: 1, y: 0, duration: 0.4, ease: "back.out(1.5)" }, 1.5);
      typeCode("#cb", [[0, 17, 1.8, 2.8]]);
      tl.to("#cb", { scale: 1.04, duration: 0.15, yoyo: true, repeat: 1 }, 3.0);
      pop("#cop", 3.3, { y: 30 }); rise("#lim", 3.7);
"""
    return 7.0, body, T


# ───────────── STORY · sondage (8 s, music, space left for the poll sticker) ─────────────
def story_sondage():
    body = """
      <div class="scene" id="main" style="visibility: visible">
        <div class="center h" id="t1" style="top: 290px; font-size: 130px">TU ES PLUTÔT…</div>
        <img class="bimg" id="b1" src="assets/img/casse-noisette.png" alt="" style="left: 0px; top: 470px; width: 560px; height: 420px" />
        <img class="bimg" id="b2" src="assets/img/coeur-hiver.png" alt="" style="left: 520px; top: 470px; width: 560px; height: 420px" />
        <div class="h" id="l1" style="position: absolute; left: 0px; top: 900px; width: 450px; text-align: center; font-size: 84px">TEAM<br /><span class="gold">CHOCOLAT</span></div>
        <div class="h" id="l2" style="position: absolute; left: 620px; top: 900px; width: 460px; text-align: center; font-size: 76px">TEAM<br /><span class="gold">FRUITS ROUGES</span></div>
        <div class="badge h" id="vs" style="left: 460px; top: 900px; width: 160px; height: 160px; font-size: 96px; line-height: 168px; text-shadow: none">VS</div>
        <div class="center h" id="hint" style="top: 1130px; font-size: 70px; color: var(--yellow)">VOTE ICI 👇</div>
        <div class="center it" id="ft" style="top: 1500px; font-size: 40px; opacity: 0.9">Casse-Noisette ou Cœur d'Hiver · -10&nbsp;% avec le code GALZIN-BUCHE-2026 sur galzin.fr</div>
      </div>"""
    T = """
      rise("#t1", 0.15);
      tl.fromTo("#b1", { autoAlpha: 0, x: -600, rotation: -12 }, { autoAlpha: 1, x: 0, rotation: -4, duration: 0.55, ease: "back.out(1.3)" }, 0.5);
      tl.fromTo("#b2", { autoAlpha: 0, x: 600, rotation: 12 }, { autoAlpha: 1, x: 0, rotation: 4, duration: 0.55, ease: "back.out(1.3)" }, 0.65);
      slam("#vs", 1.1, 0);
      pop("#l1", 1.4, { y: 40 }); pop("#l2", 1.6, { y: 40 });
      rise("#hint", 2.2); tl.to("#hint", { y: 14, duration: 0.3, yoyo: true, repeat: 9, ease: "sine.inOut" }, 2.6);
      tl.to("#b1", { scale: 1.06, duration: 0.25, yoyo: true, repeat: 1 }, 3.0);
      tl.to("#b2", { scale: 1.06, duration: 0.25, yoyo: true, repeat: 1 }, 3.6);
      rise("#ft", 2.6);
"""
    return 8.0, body, T


# ───────────── STORY · compte à rebours (6 s, music) ─────────────
CD = {
    "j7": ("PLUS QUE", "7 JOURS", "pour précommander ta bûche à -10 %"),
    "j3": ("PLUS QUE", "3 JOURS", "pour précommander ta bûche à -10 %"),
    "j1": ("DERNIÈRE CHANCE", "DEMAIN", "c'est la fin du code -10 % !"),
    "j0": ("C'EST LE", "DERNIER JOUR", "pour ta bûche à -10 % !"),
}


def story_cd(key):
    a, big, sub = CD[key]
    body = f"""
      <div class="scene" id="main" style="visibility: visible">
        <div class="center h" id="a" style="top: 300px; font-size: 120px">{a}</div>
        <div class="center" style="top: 430px"><span class="h gold" id="big" style="display: inline-block; font-size: {300 if len(big) < 8 else 210}px">{big}</span></div>
        <div class="center serif" id="sub" style="top: 760px; font-size: 60px">{sub}</div>
        <div id="cal" style="position: absolute; left: 380px; top: 860px; width: 320px; height: 330px; border-radius: 30px; background: var(--cream); box-shadow: 0 0 0 6px var(--gold), 0 30px 60px rgba(0,0,0,.5); overflow: hidden; text-align: center">
          <div style="height: 84px; background: var(--noel); color: var(--cream); font-size: 54px; line-height: 92px; letter-spacing: 3px">DÉCEMBRE</div>
          <div style="font-size: 190px; line-height: 1; color: var(--noel-2); margin-top: 10px">18</div>
          <div style="font-size: 44px; color: var(--brown)">FIN DE L'OFFRE</div>
        </div>
        {codebox("cb", 1250)}
      </div>"""
    T = """
      rise("#a", 0.15);
      slam("#big", 0.45, -3); tl.to("#big", { scale: 1.06, duration: 0.14, yoyo: true, repeat: 3 }, 0.85);
      rise("#sub", 1.0);
      tl.fromTo("#cal", { autoAlpha: 0, y: 200, rotation: 10 }, { autoAlpha: 1, y: 0, rotation: -3, duration: 0.5, ease: "back.out(1.5)" }, 1.3);
      tl.fromTo("#cb", { autoAlpha: 0, y: 120 }, { autoAlpha: 1, y: 0, duration: 0.4, ease: "back.out(1.5)" }, 1.8);
      typeCode("#cb", [[0, 17, 2.1, 3.0]]);
      tl.to("#cb", { scale: 1.04, duration: 0.15, yoyo: true, repeat: 1 }, 3.3);
"""
    return 6.0, body, T


# ───────────── TIKTOK · zoom gourmand (16 s, music) ─────────────
def zoom():
    keys = list(BUCHES)
    slides = "".join(f"""        <div class="sl" id="z{i}" style="position: absolute; inset: 0; visibility: hidden">
          <img class="bimg" src="assets/img/{BUCHES[k]['img']}" alt="" style="left: 20px; top: 480px; width: 1040px; height: 900px" />
          <div class="center script" style="top: 1450px; font-size: 120px">{BUCHES[k]['name']}</div>
        </div>
""" for i, k in enumerate(keys))
    body = f"""
      <div class="scene" id="main" style="visibility: visible">
        <div class="center h" id="tt" style="top: 230px; font-size: 110px">NOS BÛCHES <span class="gold">DE NOËL</span></div>
{slides}        <div id="end" style="position: absolute; inset: 0; visibility: hidden">
          <img src="assets/img/galzin-logo.png" alt="" id="elg" style="position: absolute; left: 430px; top: 300px; width: 220px; height: 220px" />
          <div class="center" style="top: 560px"><span class="h gold" id="e10" style="display: inline-block; font-size: 320px">-10&nbsp;%</span></div>
          <div class="center h" id="et" style="top: 880px; font-size: 90px">EN PRÉCOMMANDE SUR GALZIN.FR</div>
          {codebox("cb", 1020)}
          <div class="center" id="ed" style="top: 1320px"><span class="pill goldbg" style="font-size: 70px">CODE EN DESCRIPTION</span></div>
        </div>
      </div>"""
    T = """
      rise("#tt", 0.15);
      [0, 1, 2, 3].forEach((i) => {
        const t = 0.4 + i * 2.9, id = "#z" + i;
        tl.set(id, { visibility: "visible" }, t);
        tl.fromTo(id + " img", { autoAlpha: 0, scale: 0.9, x: i % 2 ? 120 : -120 }, { autoAlpha: 1, scale: 0.9, x: 0, duration: 0.5, ease: "power2.out" }, t);
        tl.to(id + " img", { scale: 1.02, x: i % 2 ? -40 : 40, duration: 2.9, ease: "sine.inOut" }, t + 0.1);
        write(id + " .script", t + 0.5, 0.8);
        tl.to(id, { autoAlpha: 0, duration: 0.3 }, t + 2.7);
        tl.set(id, { visibility: "hidden" }, t + 3.0);
      });
      tl.to("#tt", { autoAlpha: 0, duration: 0.3 }, 12.0);
      tl.set("#end", { visibility: "visible" }, 12.2);
      pop("#elg", 12.2, { rotation: -20 });
      slam("#e10", 12.5, -4); rise("#et", 12.9);
      tl.fromTo("#cb", { autoAlpha: 0, y: 120 }, { autoAlpha: 1, y: 0, duration: 0.4, ease: "back.out(1.5)" }, 13.2);
      typeCode("#cb", [[0, 17, 13.45, 14.2]]);
      pop("#ed", 14.4, { y: 30 });
"""
    return 16.5, body, T


# ───────────── TIKTOK · tuto « comment utiliser le code » (voice) ─────────────
def tuto():
    t = TIMES["tuto"]
    D = round(t["end"] + 2.2, 1)
    minis = "".join(f'<img class="bimg mini" src="assets/img/{BUCHES[k]["img"]}" alt="" style="left: {40 + (i % 2) * 520}px; top: {760 + (i // 2) * 330}px; width: 480px; height: 320px" />' for i, k in enumerate(BUCHES))
    body = f"""
      <div class="scene" id="s1" style="visibility: visible">
        <div class="center h" id="q1" style="top: 330px; font-size: 130px">COMMENT AVOIR</div>
        <div class="center" style="top: 470px"><span class="h gold" id="q2" style="display: inline-block; font-size: 300px">-10&nbsp;%</span></div>
        <div class="center h" id="q3" style="top: 800px; font-size: 130px">SUR TA BÛCHE ?</div>
        <img class="bimg" id="q4" src="assets/img/casse-noisette.png" alt="" style="left: 140px; top: 960px; width: 800px; height: 540px" />
      </div>
      <div class="scene" id="st1">
        <div class="center"><span class="badge" style="position: relative; display: inline-block; margin-top: 200px; width: 170px; height: 170px; font-size: 130px; line-height: 164px">1</span></div>
        <div class="center h" style="top: 400px; font-size: 110px">VA SUR</div>
        <div class="center" id="u1" style="top: 560px"><span class="pill goldbg" style="font-size: 140px; padding: 26px 80px 14px">GALZIN.FR</span></div>
        <div id="br" style="position: absolute; left: 140px; top: 840px; width: 800px; height: 560px; border-radius: 30px; background: #fffaf2; box-shadow: 0 0 0 6px var(--gold), 0 30px 60px rgba(0,0,0,.5); overflow: hidden">
          <div style="height: 70px; background: #e9dfd2; display: flex; align-items: center; padding-left: 24px; gap: 12px"><span style="width: 20px; height: 20px; border-radius: 50%; background: #e2132b; display: inline-block"></span><span style="width: 20px; height: 20px; border-radius: 50%; background: #ffcc4d; display: inline-block"></span><span style="width: 20px; height: 20px; border-radius: 50%; background: #3fae5a; display: inline-block"></span>
            <span class="serif" style="margin-left: 30px; padding: 6px 30px; border-radius: 20px; background: #fff; color: var(--brown); font-size: 34px">www.galzin.fr</span></div>
          <img src="assets/img/galzin-logo.png" alt="" style="position: absolute; left: 300px; top: 140px; width: 200px; height: 200px" />
          <div class="center h" style="top: 380px; font-size: 70px; color: var(--noel-2); text-shadow: none">BÛCHES DE NOËL 2026</div>
          <div class="center it" style="top: 470px; font-size: 40px; color: var(--brown)">(illustration)</div>
        </div>
      </div>
      <div class="scene" id="st2">
        <div class="center"><span class="badge" style="position: relative; display: inline-block; margin-top: 200px; width: 170px; height: 170px; font-size: 130px; line-height: 164px">2</span></div>
        <div class="center h" style="top: 400px; font-size: 110px">CHOISIS TA <span class="gold">BÛCHE</span></div>
        <div class="center h" style="top: 520px; font-size: 80px; color: var(--yellow)">ET AJOUTE-LA AU PANIER</div>
        {minis}
        <div class="center" id="cart" style="top: 1460px"><span class="pill" style="font-size: 76px">🛒 AJOUTER AU PANIER</span></div>
      </div>
      <div class="scene" id="st3">
        <div class="center"><span class="badge" style="position: relative; display: inline-block; margin-top: 200px; width: 170px; height: 170px; font-size: 130px; line-height: 164px">3</span></div>
        <div class="center h" style="top: 400px; font-size: 110px">ENTRE <span class="gold">LE CODE</span></div>
        {codebox("cb3", 600, "dans ton panier, avant de payer")}
        <div class="center" id="ap" style="top: 900px"><span class="pill" style="font-size: 76px">APPLIQUER ✓</span></div>
        <div class="center" style="top: 1060px"><span class="h gold" id="h10" style="display: inline-block; font-size: 330px">-10&nbsp;%</span></div>
      </div>
      <div class="scene" id="s5">
        <img src="assets/img/galzin-logo.png" alt="" id="elg" style="position: absolute; left: 430px; top: 230px; width: 220px; height: 220px" />
        <div class="center h" id="ev" style="top: 500px; font-size: 100px">OFFRE VALABLE JUSQU'AU</div>
        <div class="center" style="top: 610px"><span class="h gold" id="ed" style="display: inline-block; font-size: 180px">VENDREDI 18/12</span></div>
        {codebox("cb5", 900)}
        <div class="center" id="edesc" style="top: 1200px"><span class="pill goldbg" style="font-size: 70px">CODE EN DESCRIPTION</span></div>
        {ARROW.format(id="ear", x=495, y=1320, c="#ffcc4d")}
      </div>"""
    T = f"""
      tl.set("#s1", {{ visibility: "hidden" }}, {t["un"] - 0.05});
      rise("#q1", 0.4); slam("#q2", 0.9, -4); rise("#q3", 1.5);
      tl.fromTo("#q4", {{ autoAlpha: 0, y: 400 }}, {{ autoAlpha: 1, y: 0, duration: 0.5, ease: "back.out(1.3)" }}, 1.8);
      tl.to("#s1", {{ autoAlpha: 0, duration: 0.2 }}, {t["un"] - 0.25});
      show("#st1", {t["un"] - 0.05}, {t["deux"] - 0.05});
      tl.fromTo("#st1 .badge", {{ autoAlpha: 0, scale: 0, rotation: -90 }}, {{ autoAlpha: 1, scale: 1, rotation: 0, duration: 0.4, ease: "back.out(2)" }}, {t["un"]});
      pop("#u1", {t["site"]});
      tl.fromTo("#br", {{ autoAlpha: 0, y: 400 }}, {{ autoAlpha: 1, y: 0, duration: 0.5, ease: "power3.out" }}, {t["site"] + 0.3});
      show("#st2", {t["deux"] - 0.05}, {t["trois"] - 0.05});
      tl.fromTo("#st2 .badge", {{ autoAlpha: 0, scale: 0, rotation: -90 }}, {{ autoAlpha: 1, scale: 1, rotation: 0, duration: 0.4, ease: "back.out(2)" }}, {t["deux"]});
      tl.fromTo("#st2 .mini", {{ autoAlpha: 0, y: -300 }}, {{ autoAlpha: 1, y: 0, duration: 0.5, stagger: 0.12, ease: "bounce.out" }}, {t["deux"] + 0.4});
      tl.to("#st2 .mini:nth-of-type(4)", {{ scale: 1.12, duration: 0.2, yoyo: true, repeat: 1 }}, {t["panier"] - 0.5});
      pop("#cart", {t["panier"] - 0.2}, {{ y: 40 }});
      tl.to("#cart", {{ scale: 0.92, duration: 0.1, yoyo: true, repeat: 1 }}, {t["panier"] + 0.4});
      show("#st3", {t["trois"] - 0.05}, {t["hop"] + 1.6});
      tl.fromTo("#st3 .badge", {{ autoAlpha: 0, scale: 0, rotation: -90 }}, {{ autoAlpha: 1, scale: 1, rotation: 0, duration: 0.4, ease: "back.out(2)" }}, {t["trois"]});
      tl.fromTo("#cb3", {{ autoAlpha: 0, y: 120 }}, {{ autoAlpha: 1, y: 0, duration: 0.4, ease: "back.out(1.5)" }}, {t["trois"] + 0.3});
      typeCode("#cb3", {json.dumps(t["code"])});
      pop("#ap", {t["hop"] - 0.3}, {{ y: 30 }});
      slam("#h10", {t["hop"] + 0.1}, -4); tl.to("#h10", {{ scale: 1.06, duration: 0.14, yoyo: true, repeat: 1 }}, {t["hop"] + 0.5});
      show("#s5", {t["hop"] + 1.6}, D + 1);
      pop("#elg", {t["hop"] + 1.65}, {{ rotation: -20 }});
      rise("#ev", {t["offre"]}); pop("#ed", {t["offre"] + 1.0});
      tl.fromTo("#cb5", {{ autoAlpha: 0, scale: 0.7 }}, {{ autoAlpha: 1, scale: 1, duration: 0.4, ease: "back.out(1.6)" }}, {t["desc"] - 0.6});
      pop("#edesc", {t["desc"]}, {{ y: 40 }});
      tl.fromTo("#ear", {{ autoAlpha: 0, y: -20 }}, {{ autoAlpha: 1, y: 0, duration: 0.3 }}, {t["desc"] + 0.3});
      tl.to("#ear", {{ y: 22, duration: 0.28, yoyo: true, repeat: 5, ease: "sine.inOut" }}, {t["desc"] + 0.6});
"""
    return D, body, T


# ───────────── TIKTOK · urgence (voice) ─────────────
def urgence():
    t = TIMES["urgence"]
    D = round(t["end"] + 2.0, 1)
    body = f"""
      <div class="scene" id="main" style="visibility: visible">
        <div class="center" id="al" style="top: 260px"><span class="pill red" style="font-size: 90px">⏰ ATTENTION !</span></div>
        <div class="center h" id="t1" style="top: 430px; font-size: 140px">C'EST BIENTÔT</div>
        <div class="center" style="top: 570px"><span class="h gold" id="t2" style="display: inline-block; font-size: 260px">FINI !</span></div>
        <div id="pq" style="position: absolute; inset: 0; visibility: hidden">
          <div class="center h" style="top: 880px; font-size: 90px">PLUS QUE QUELQUES JOURS</div>
          <div class="center serif" style="top: 990px; font-size: 56px">pour précommander ta bûche à <span style="color: var(--yellow)">-10&nbsp;%</span></div>
          <img class="bimg" src="assets/img/coeur-hiver.png" alt="" style="left: 0px; top: 1080px; width: 560px; height: 420px" />
          <img class="bimg" src="assets/img/citron-pistache.png" alt="" style="left: 520px; top: 1080px; width: 560px; height: 420px" />
        </div>
        <div id="cd" style="position: absolute; inset: 0; visibility: hidden">
          {codebox("cb", 900)}
          <div id="cal" style="position: absolute; left: 380px; top: 1180px; width: 320px; height: 330px; border-radius: 30px; background: var(--cream); box-shadow: 0 0 0 6px var(--gold), 0 30px 60px rgba(0,0,0,.5); overflow: hidden; text-align: center">
            <div style="height: 84px; background: var(--noel); color: var(--cream); font-size: 54px; line-height: 92px; letter-spacing: 3px">VENDREDI</div>
            <div style="font-size: 190px; line-height: 1; color: var(--noel-2); margin-top: 10px">18</div>
            <div style="font-size: 44px; color: var(--brown)">DÉC. INCLUS</div>
          </div>
        </div>
        <div class="center" id="nt" style="top: 1540px"><span class="pill goldbg" style="font-size: 72px">NE TARDEZ PAS · CODE EN DESCRIPTION</span></div>
      </div>"""
    T = f"""
      pop("#al", 0.4);
      tl.to("#al", {{ rotation: 4, duration: 0.08, yoyo: true, repeat: 7, ease: "sine.inOut" }}, 0.85);
      rise("#t1", 0.9); slam("#t2", 1.4, -4);
      tl.set("#pq", {{ visibility: "visible" }}, {t["plus"] - 0.1});
      tl.fromTo("#pq .h", {{ autoAlpha: 0, y: 40 }}, {{ autoAlpha: 1, y: 0, duration: 0.35 }}, {t["plus"]});
      tl.fromTo("#pq .serif", {{ autoAlpha: 0, y: 40 }}, {{ autoAlpha: 1, y: 0, duration: 0.35 }}, {t["plus"] + 0.8});
      tl.fromTo("#pq img", {{ autoAlpha: 0, y: 300 }}, {{ autoAlpha: 1, y: 0, duration: 0.5, stagger: 0.15, ease: "back.out(1.3)" }}, {t["plus"] + 0.5});
      tl.to("#pq", {{ autoAlpha: 0, duration: 0.25 }}, {t["code"] - 0.3});
      tl.set("#cd", {{ visibility: "visible" }}, {t["code"] - 0.05});
      tl.fromTo("#cb", {{ autoAlpha: 0, y: 120 }}, {{ autoAlpha: 1, y: 0, duration: 0.4, ease: "back.out(1.5)" }}, {t["code"]});
      typeCode("#cb", {json.dumps(t["codeT"])});
      tl.fromTo("#cal", {{ autoAlpha: 0, y: 200, rotation: 10 }}, {{ autoAlpha: 1, y: 0, rotation: -3, duration: 0.5, ease: "back.out(1.5)" }}, {t["jusqu"]});
      pop("#nt", {t["tardez"]}, {{ y: 40 }});
      tl.to("#nt", {{ scale: 1.05, duration: 0.15, yoyo: true, repeat: 3 }}, {t["tardez"] + 0.5});
"""
    return D, body, T


PROJECTS = (
    [(f"galzin-story-buche-{k}", (lambda k=k: story_buche(k)), 1900 + i) for i, k in enumerate(BUCHES)]
    + [("galzin-story-buches-code", story_code, 1910), ("galzin-story-buches-sondage", story_sondage, 1911)]
    + [(f"galzin-story-buches-{k}", (lambda k=k: story_cd(k)), 1920 + i) for i, k in enumerate(CD)]
    + [("galzin-buches-zoom-tiktok", zoom, 1930), ("galzin-buches-tuto-tiktok", tuto, 1931), ("galzin-buches-urgence-tiktok", urgence, 1932)]
)

if __name__ == "__main__":
    only = sys.argv[1:]
    for name, fn, seed in PROJECTS:
        if not only or name in only:
            write_project(name, fn, seed)
