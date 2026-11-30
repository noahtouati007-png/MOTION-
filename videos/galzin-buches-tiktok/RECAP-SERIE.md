# Série TikTok / Reels — Bûches de Noël 2026 (code GALZIN-BUCHE-2026)

Offre (mail du service gestion, 26/11/2026) : **-10 % sur les bûches de Noël** avec le code **GALZIN-BUCHE-2026**, en précommande **sur galzin.fr uniquement**, dès la mise en ligne de l'offre jusqu'au **vendredi 18 décembre 2026 inclus**. Prix Prestige : 27,50 € (24,75 € avec le code). Textes produits repris du dépliant « Gamme de Noël » (`references/buches/`).

| # | Projet | Durée | Contenu | Voix |
|---|---|---|---|---|
| 1 | `galzin-buches-tiktok` | 53,5 s | Lancement : « Nos bûches sont arrivées », -10 %, le code tapé à l'écran, les 4 Prestige, 27,50 € → 24,75 €, Tradition / glacées / bûchettes, 100 % maison, valable jusqu'au 18/12, +5 % fidélité, « code en description » | Chloé v4 (prise B) |
| 2 | `galzin-buche-citron-pistache-tiktok` | 15 s | Focus Citron-Pistache : composition, prix, code | Chloé v4 |
| 3 | `galzin-buche-coeur-hiver-tiktok` | 15,3 s | Focus Cœur d'Hiver + « existe aussi en bûchette » | Chloé v4 |
| 4 | `galzin-buche-creme-des-bois-tiktok` | 15,7 s | Focus Crème des bois, **sans gluten** | Chloé v4 |
| 5 | `galzin-buche-casse-noisette-tiktok` | 16,6 s | « Les fans de praliné… » silhouette mystère → Casse-Noisette | Chloé v4 |
| 6 | `galzin-buches-vote-tiktok` | 14 s | « Tu choisis laquelle ? » 1-2-3-4, « dis-le en commentaire », puis le code | musique seule |

Ordre de publication conseillé : 1 (lancement, lundi avec la newsletter) → 6 (vote, pour l'engagement) → 2, 3, 4, 5 (une bûche tous les 2-3 jours) → re-publier 1 vers le 15/12 (« plus que 3 jours »).

## Descriptions à copier

**1 — Lancement**
🎄 Nos bûches de Noël 2026 sont arrivées ! -10 % en précommande avec le code GALZIN-BUCHE-2026 👉 https://www.galzin.fr
Jusqu'au vendredi 18 décembre inclus · 100 % maison par nos chefs pâtissiers · +5 % sur votre carte de fidélité 🎁
#galzin #buchedenoel #noel2026 #patisserie #faitmaison

**2 à 5 — Focus bûche** (remplacer le nom)
✨ La [Citron-Pistache / Cœur d'Hiver / Crème des bois (sans gluten) / Casse-Noisette], bûche Prestige à 27,50 €… et -10 % en précommande avec le code GALZIN-BUCHE-2026 👉 https://www.galzin.fr (jusqu'au 18/12 inclus) 🎄
#galzin #buchedenoel #noel2026 #patisserie

**6 — Vote**
Team 1, 2, 3 ou 4 ? Dis-nous en commentaire laquelle finira sur ta table de Noël 👇🎄
-10 % sur toutes nos bûches en précommande avec le code GALZIN-BUCHE-2026 sur https://www.galzin.fr (jusqu'au 18/12 inclus)
#galzin #buchedenoel #noel2026

## Technique
- Les 6 compositions sont générées par `tools/gen.py` (mêmes décors, mêmes polices, codes promo tapés lettre à lettre) ; l'audio par `tools/audio_series.py` + `tools/audio_series.json` (musique de Noël synthétisée, effets calés à l'image, ducking sous la voix).
- Voix ElevenLabs eleven_v4 « Chloé – Warm, Friendly & UGC Ready », « Galzain » écrit phonétiquement ; toutes les prises dans `galzin-buches-tiktok/audio/elevenlabs/`.
- Chaque projet : `renders/<projet>-voix-off.mp4`, `renders/<projet>.mp4` (musique + effets), `renders/<projet>-sans-audio.mp4` (le vote n'a pas de voix : 2 versions), pistes séparées 48 kHz dans `audio/`.
- Photos : 400 px d'origine, détourées et agrandies ×2 ; fournir des photos HD pour un rendu plus net.
