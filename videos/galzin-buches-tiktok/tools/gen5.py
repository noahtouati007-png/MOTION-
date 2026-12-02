# Version courte (30 s) du lancement bûches : même décor et mêmes scènes que galzin-buches-tiktok, voix condensée.
# python3 tools/gen5.py   → videos/galzin-buches-tiktok-30s (index.html + audio)
# Voix : audio/elevenlabs/promo-30s.mp3 (Chloé v4), accélérée ×1,1 → promo-30s.wav ; temps vidéo = mot / 1,1 + 0,30 s.
import json
import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen  # noqa: E402

NAME = "galzin-buches-tiktok-30s"
D = 30.5


def short():
    _, body, _ = gen.promo()
    body = body.replace('id="s1-cad" style="top: 1390px; font-size: 90px">un petit cadeau…', 'id="s1-cad" style="top: 1390px; font-size: 90px">un cadeau…')
    body = body.replace('id="s5-k" style="top: 200px; font-size: 96px">Et retrouvez aussi…', 'id="s5-k" style="top: 200px; font-size: 96px">Et aussi…')
    body = body.replace("toujours crédités sur votre carte de fidélité", "toujours sur votre carte de fidélité")
    T = r"""
      // S1 0 → 3.45  « Les bûches de Noël Galzin sont arrivées ! Et on vous fait un cadeau… »
      tl.set("#s1", { visibility: "hidden" }, 3.45);
      pop("#s1-logo", 0.1, { rotation: -20 });
      rise("#s1-t1", 0.3); pop("#s1-t2", 0.7); write("#s1-t3", 1.3, 0.5);
      ["#s1-b1", "#s1-b2", "#s1-b3", "#s1-b4"].forEach((s, i) => tl.fromTo(s, { autoAlpha: 0, y: 500, rotation: i % 2 ? 12 : -12 }, { autoAlpha: 1, y: 0, rotation: 0, duration: 0.45, ease: "back.out(1.3)" }, 0.35 + i * 0.1));
      tl.to(["#s1-b1", "#s1-b2", "#s1-b3", "#s1-b4"], { autoAlpha: 0, scale: 0.6, duration: 0.25, ease: "power2.in" }, 2.2);
      tl.fromTo("#s1-gift", { autoAlpha: 0, scale: 0.2, rotation: -30 }, { autoAlpha: 1, scale: 1, rotation: 0, duration: 0.4, ease: "back.out(2)" }, 2.4);
      tl.to("#s1-gift", { rotation: 8, duration: 0.1, yoyo: true, repeat: 3, ease: "sine.inOut" }, 2.8);
      write("#s1-cad", 2.75, 0.4);
      tl.to("#s1", { autoAlpha: 0, scale: 1.1, duration: 0.2, ease: "power2.in" }, 3.3);

      // S2 3.45 → 9.65  « -10 % en précommande sur notre site, avec le code : GALZIN-BUCHE-2026 »
      show("#s2", 3.45, 9.65);
      slam("#s2-10", 3.5, -4);
      tl.to("#s2-10", { scale: 1.06, duration: 0.14, yoyo: true, repeat: 1 }, 3.85);
      rise("#s2-t", 4.1); pop("#s2-pre", 4.45, { y: 40 });
      rise("#s2-av", 5.9);
      tl.fromTo("#s2-code", { autoAlpha: 0, scale: 0.7 }, { autoAlpha: 1, scale: 1, duration: 0.35, ease: "back.out(1.6)" }, 6.15);
      typeCode("#s2-code", [[0, 6, 6.7, 7.05], [6, 7, 7.17, 7.17], [7, 12, 7.61, 7.95], [12, 13, 8.05, 8.05], [13, 17, 8.54, 9.1]]);
      tl.to("#s2-code", { scale: 1.04, duration: 0.15, yoyo: true, repeat: 1 }, 9.15);
      tl.to("#s2", { autoAlpha: 0, duration: 0.2 }, 9.45);

      // S3 9.65 → 14.4  « Citron-Pistache, Cœur d'Hiver, Crème des bois ou Casse-Noisette… laquelle vous fait craquer ? »
      show("#s3", 9.6, 14.4);
      tl.set("#s3-k", { autoAlpha: 0 }, 0); pop("#s3-t", 9.65);
      tl.to(["#s3-k", "#s3-t"], { y: -60, scale: 0.85, duration: 0.3, ease: "power2.inOut" }, 9.7);
      tl.to("#s3-t", { scale: 0.95, duration: 0.15, yoyo: true, repeat: 1 }, 13.6);
      const S3 = [9.73, 10.55, 11.43, 12.3];
      S3.forEach((t, i) => {
        const id = "#s3-" + (i + 1);
        tl.set(id, { visibility: "visible" }, t - 0.1);
        tl.fromTo(id + " img", { autoAlpha: 0, x: i % 2 ? 900 : -900, rotation: i % 2 ? 10 : -10 }, { autoAlpha: 1, x: 0, rotation: 0, duration: 0.3, ease: "power3.out" }, t - 0.1);
        tl.fromTo(id + " .name", { autoAlpha: 0, y: 40 }, { autoAlpha: 1, y: 0, duration: 0.25 }, t);
        write(id + " .it", t + 0.2, 0.35);
        const tEnd = i < 3 ? S3[i + 1] - 0.2 : 14.15;
        tl.to(id, { autoAlpha: 0, x: i % 2 ? -200 : 200, duration: 0.18, ease: "power2.in" }, tEnd);
        tl.set(id, { visibility: "hidden" }, tEnd + 0.2);
      });

      // S4 14.4 → 18.25  « Nos bûches Prestige à 27,50 €… -10 % avec le code ! »
      show("#s4", 14.35, 18.25);
      pop("#s4-t", 14.45);
      tl.fromTo("#s4-b1", { autoAlpha: 0, x: -600 }, { autoAlpha: 1, x: 0, duration: 0.4, ease: "power3.out" }, 14.55);
      tl.fromTo("#s4-b2", { autoAlpha: 0, x: 600 }, { autoAlpha: 1, x: 0, duration: 0.4, ease: "power3.out" }, 14.65);
      tl.fromTo("#s4-o", { autoAlpha: 0, scale: 0.2, rotation: -60 }, { autoAlpha: 1, scale: 1, rotation: -6, duration: 0.45, ease: "back.out(1.7)" }, 15.3);
      tl.fromTo("#s4-strike", { autoAlpha: 0, scaleX: 0, rotation: -8 }, { autoAlpha: 1, scaleX: 1, rotation: -8, duration: 0.25, ease: "power2.out" }, 16.6);
      pop("#s4-new", 16.85, { y: 40 }); rise("#s4-calc", 17.2);
      tl.to("#s4", { autoAlpha: 0, duration: 0.2 }, 18.05);

      // S5 18.25 → 21.65  « Et aussi nos Tradition, glacées et bûchettes, 100 % maison. »
      show("#s5", 18.2, 21.65);
      write("#s5-k", 18.25, 0.4);
      pop("#s5-p1", 18.75, { y: 40 }); pop("#s5-p2", 19.38, { y: 40 }); pop("#s5-p3", 19.95, { y: 40 });
      rise("#s5-site", 20.2);
      tl.fromTo("#s5-m", { autoAlpha: 0, scale: 2.2, rotation: -40 }, { autoAlpha: 1, scale: 1, rotation: -8, duration: 0.3, ease: "power4.in" }, 20.5);
      tl.to("#s5-m", { scale: 1.06, duration: 0.12, yoyo: true, repeat: 1 }, 21.1);
      write("#s5-chef", 20.95, 0.4);
      tl.to("#s5", { autoAlpha: 0, duration: 0.2 }, 21.45);

      // S6 21.65 → 27.25  « C'est sur galzin.fr, jusqu'au vendredi 18 décembre inclus, et toujours 5 % sur votre carte de fidélité. »
      show("#s6", 21.6, 27.25);
      pop("#s6-t", 21.7);
      tl.fromTo("#s6-cal", { autoAlpha: 0, y: 300, rotation: 10 }, { autoAlpha: 1, y: 0, rotation: -3, duration: 0.45, ease: "back.out(1.5)" }, 23.0);
      rise("#s6-j", 23.65);
      tl.fromTo("#s6-fid", { autoAlpha: 0, x: -600 }, { autoAlpha: 1, x: 0, duration: 0.45, ease: "power3.out" }, 25.0);
      tl.to("#s6", { autoAlpha: 0, duration: 0.2 }, 27.05);

      // S7 27.25 → 30.5  « Le code est en description… à vos commandes ! »
      show("#s7", 27.2, D + 1);
      pop("#s7-logo", 27.25, { rotation: -20 });
      tl.fromTo("#s7-code", { autoAlpha: 0, scale: 0.7 }, { autoAlpha: 1, scale: 1, duration: 0.35, ease: "back.out(1.6)" }, 27.3);
      pop("#s7-desc", 27.85, { y: 40 });
      tl.fromTo("#s7-ar", { autoAlpha: 0, y: -20 }, { autoAlpha: 1, y: 0, duration: 0.25 }, 28.05);
      tl.to("#s7-ar", { y: 22, duration: 0.26, yoyo: true, repeat: 5, ease: "sine.inOut" }, 28.3);
      pop("#s7-t", 28.8);
      write("#s7-jf", 29.2, 0.5);
      tl.fromTo("#s7-legal", { autoAlpha: 0 }, { autoAlpha: 0.85, duration: 0.4 }, 29.3);
"""
    return D, body, T


AUDIO = {
    "D": D, "voice": "promo-30s.wav",
    "whoosh": [0.1, 3.3, 9.45, 10.4, 11.25, 12.1, 14.15, 18.05, 21.45, 27.05],
    "pop": [0.1, 0.7, 2.4, 4.45, 6.15, 9.65, 14.45, 15.3, 16.85, 18.75, 19.38, 19.95, 21.7, 23.0, 27.25, 27.85, 28.8],
    "impact": [3.75, 20.8],
    "click": [6.7, 6.77, 6.84, 6.91, 6.98, 7.05, 7.17, 7.61, 7.695, 7.78, 7.865, 7.95, 8.05, 8.54, 8.727, 8.913, 9.1],
    "chime": [9.15, 16.85], "chime2": [29.2],
}

if __name__ == "__main__":
    d = os.path.join(gen.ROOT, NAME)
    os.makedirs(os.path.join(d, "renders"), exist_ok=True)
    if os.path.exists(os.path.join(d, "assets")):
        shutil.rmtree(os.path.join(d, "assets"))
    shutil.copytree(os.path.join(gen.BASE, "assets"), os.path.join(d, "assets"))
    for f in ("CLAUDE.md", "AGENTS.md", "hyperframes.json"):
        shutil.copy(os.path.join(gen.BASE, f), d)
    open(os.path.join(d, "package.json"), "w").write(open(os.path.join(gen.BASE, "package.json")).read().replace("galzin-buches-tiktok", NAME))
    json.dump({"id": NAME, "name": NAME, "createdAt": "2026-12-02T14:00:00.000Z"}, open(os.path.join(d, "meta.json"), "w"))
    D_, body, T = short()
    open(os.path.join(d, "index.html"), "w").write(gen.page(D_, 1811, body, T))
    if "--audio" in sys.argv:
        import audio_series
        audio_series.build(D, os.path.join(d, "audio", "elevenlabs", AUDIO["voice"]), os.path.join(d, "audio"), AUDIO, vo_off=0.30)
    print(NAME, D)
