# Série TikTok / Reels — Bûches de Noël 2026 (code GALZIN-BUCHE-2026)

Offre (mail du service gestion, 26/11/2026) : **-10 % sur les bûches de Noël** avec le code **GALZIN-BUCHE-2026**, en précommande **sur galzin.fr uniquement**, dès la mise en ligne de l'offre jusqu'au **vendredi 18 décembre 2026 inclus**. Prix Prestige : 27,50 € (24,75 € avec le code). Textes produits repris du dépliant « Gamme de Noël » (`references/buches/`).

| # | Projet | Durée | Contenu | Voix |
|---|---|---|---|---|
| 1 | `galzin-buches-tiktok` | 53,5 s | Lancement : « Nos bûches sont arrivées », -10 %, le code tapé à l'écran, les 4 Prestige, 27,50 € → 24,75 €, Tradition / glacées / bûchettes, 100 % maison, valable jusqu'au 18/12, +5 % fidélité, « code en description » | Chloé v4 (prise B) |
| 1 bis | `galzin-buches-tiktok-30s` | 30,5 s | Version courte du lancement (même contenu, voix condensée, `tools/gen5.py`) | Chloé v4 (×1,1) |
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

---

# Vague 2 — 3 TikToks + 10 stories (générés par `tools/gen2.py`, audio `tools/audio_series2.py`)

| Projet | Format | Durée | Contenu | Voix |
|---|---|---|---|---|
| `galzin-buches-tuto-tiktok` | TikTok | 24 s | « Comment avoir -10 % ? » 1 · galzin.fr (navigateur illustratif) 2 · choisis ta bûche + panier 3 · le code → -10 %, valable jusqu'au 18/12 | Chloé v4 |
| `galzin-buches-urgence-tiktok` | TikTok | 17,7 s | « Attention, c'est bientôt fini ! » plus que quelques jours, le code, vendredi 18, ne tardez pas | Chloé v4 |
| `galzin-buches-zoom-tiktok` | TikTok | 16,5 s | Zoom gourmand sur les 4 bûches + -10 % et code | musique |
| `galzin-story-buche-{citron-pistache,coeur-hiver,creme-des-bois,casse-noisette}` | Story | 7 s | « Bûche du jour » : nom, prix, -10 % avec le code, « lien dans la story » | musique |
| `galzin-story-buches-code` | Story | 7 s | -10 %, code tapé, « copie le code » | musique |
| `galzin-story-buches-sondage` | Story | 8 s | Team chocolat VS team fruits rouges — **laisser la zone sous « VOTE ICI » libre pour le sticker sondage** | musique |
| `galzin-story-buches-j7` / `-j3` / `-j1` / `-j0` | Story | 6 s | Compte à rebours : plus que 7 jours / 3 jours / demain / dernier jour | musique |

Stories : ajouter dans Instagram le **sticker lien** vers https://www.galzin.fr (zone « lien dans la story ») et le **sticker sondage** sur la story sondage.

## Planning conseillé (offre jusqu'au vendredi 18/12 inclus)

| Date | TikTok / Reel | Stories |
|---|---|---|
| Lun. 30/11 (soir, avec la newsletter) | Lancement (`galzin-buches-tiktok`) | code promo |
| Mar. 1/12 | Vote 1-2-3-4 | sondage chocolat vs fruits rouges |
| Jeu. 3/12 | Tuto « comment utiliser le code » | bûche du jour Citron-Pistache |
| Sam. 5/12 | Focus Citron-Pistache | bûche du jour Cœur d'Hiver |
| Lun. 7/12 | Focus Cœur d'Hiver | code promo |
| Mer. 9/12 | Zoom gourmand | bûche du jour Crème des bois |
| Ven. 11/12 | Focus Crème des bois | **J-7** |
| Dim. 13/12 | Focus Casse-Noisette | bûche du jour Casse-Noisette |
| Mar. 15/12 | Lancement (re-post) | **J-3** |
| Jeu. 17/12 | Urgence « c'est bientôt fini » | **J-1 (demain)** |
| Ven. 18/12 | — | **Jour J (dernier jour)** + code promo |

## Descriptions vague 2
**Tuto** : Comment avoir -10 % sur ta bûche de Noël ? 1. galzin.fr 2. ta bûche au panier 3. le code GALZIN-BUCHE-2026 ✅ Jusqu'au 18/12 inclus 👉 https://www.galzin.fr #galzin #buchedenoel #noel2026
**Urgence** : ⏰ Plus que quelques jours ! -10 % sur nos bûches de Noël avec le code GALZIN-BUCHE-2026, jusqu'au vendredi 18 décembre inclus 👉 https://www.galzin.fr #galzin #buchedenoel
**Zoom** : Laquelle tu prends ? 😍 -10 % en précommande avec le code GALZIN-BUCHE-2026 👉 https://www.galzin.fr (jusqu'au 18/12) #galzin #buchedenoel #patisserie
