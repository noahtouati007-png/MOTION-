---
name: galzin-noel
description: DA et contexte complet de l'opération Noël 2026 de Galzin — l'app « La Roue de Noël » (galzin-roue-noel.vercel.app, repo app-noel), les bûches de Noël (code GALZIN-BUCHE-2026), le jeu concours « 3 bûches à gagner », toutes les vidéos TV / TikTok / stories de Noël et les documents boutique. À charger pour TOUT visuel, vidéo, texte ou modif de l'app lié à Noël chez Galzin.
---

# Galzin — Noël 2026 : DA + tout le contexte

Tu reprends l'opération Noël 2026 de **Galzin** (boulangerie-pâtisserie, Maison fondée en 1938,
Montpellier / Millau, galzin.fr). L'utilisateur parle **français** : réponds en français, textes à
l'écran en français. Ce fichier résume tout ce qui a déjà été fait et décidé pour que tu continues
**exactement dans le même style**.

> ⚠️ Où sont les fichiers
> - Vidéos de Noël : dépôt `noahtouati007-png/MOTION-`, **branche `claude/lucid-dirac-7w7ngd`**
>   (pas encore fusionnée dans `main`). Dossiers `videos/galzin-*noel*`, `videos/galzin-*buche*`,
>   `videos/galzin-story-*`, `videos/galzin-jeu-buches-tiktok`, photos dans `references/buches/`.
> - App + docs boutique : dépôt **`noahtouati007-png/app-noel`** (branche `claude/lucid-cray-dnvk0l`).
> - Pour le reste de Galzin (hors Noël), la charte officielle est le skill `galzin-da` (Impact +
>   Eroika Slab). **Noël a sa propre DA, décrite ici, qui prime pour tout ce qui est Noël.**

---

## 1. La DA de Noël

### Palette (variables CSS identiques dans l'app et toutes les vidéos)

```css
:root {
  /* Noël — fond rouge en dégradé radial */
  --noel:   #c8162f;   /* rouge Noël (centre du dégradé, pastilles rouges, gros prix du ticket) */
  --noel-2: #8e0d1c;   /* rouge foncé (theme-color de l'app, bandeaux docs) */
  --noel-3: #5a0812;   /* bordeaux */
  --noel-4: #3d050c;   /* bordeaux très sombre : ombres portées dures, fond de secours, fondus */
  /* Galzin */
  --brown:   #572d14;  /* (#5c2e15 dans les vidéos bûches) */
  --brown-2: #3c1f0e;  /* contour des ovales de prix, moyeu de la roue */
  --cream:   #fdf0e2;  /* texte principal sur rouge, cartes, ticket */
  --ink:     #2a1d14;  /* texte sur crème */
  --gold:    #c99a4a;
  --gold-2:  #e3a35a;
  --yellow:  #ffcc4d;  /* accent n°1 : manuscrit, chiffres, mises en avant */
  --green:   #1f6b3a;  /* sapin : pastilles vertes, double liseré des cartes */
  --green-2: #124a27;
  --red:     #e2132b;  /* ampoules de guirlande */
  /* Cuivre (ovales de prix, repris du dépliant « Gamme de Noël ») */
  --cu-1: #8a4a1c; --cu-2: #d89d58; --cu-3: #f1c680;
}
```

### Polices (fichiers woff2 locaux, jamais de Google Fonts en ligne)

| Police | Usage |
|---|---|
| **Bebas Neue** 400 | titres en capitales, boutons, pastilles, gros chiffres (-30 %, dates) |
| **Crimson Pro** 700 / 600 italique | noms de produits, textes courants, mentions ; italique pour les sous-lignes |
| **Dancing Script** 700, en jaune `#ffcc4d` | touches manuscrites : « Ça y est ! », « chez Galzin », « Maison Galzin vous offre », « Bonne chance ! » |

Fichiers : `assets/fonts/bebas-neue-latin-400-normal.woff2`, `crimson-pro-latin-700-normal.woff2`,
`crimson-pro-latin-600-italic.woff2`, `dancing-script-latin-700-normal.woff2` (présents dans l'app
`public/assets/fonts/` et dans chaque projet vidéo).

### Le décor (toujours le même, c'est la signature)

1. **Fond** : `radial-gradient(ellipse at 50% 45%, #c8162f 0%, #8e0d1c 50%, #5a0812 85%, #3d050c 100%)`.
2. **Rayons sunburst** qui tournent lentement au centre :
   `repeating-conic-gradient(rgba(255,255,255,.07) 0deg 7.5deg, transparent 7.5deg 15deg)`
   masqués par `radial-gradient(circle, #000 15%, transparent 60%)` (dans l'app : rayons jaunes
   `rgba(255,204,77,.10)`, rotation 60 s).
3. **Neige** : flocons ronds blancs, 5–15 px, opacité 0,35–0,85, chute lente avec dérive.
4. **Sapins** en bas de l'écran : triangles alternés `#1f6b3a` / `#124a27`.
5. **Guirlande** en haut : fil sombre en festons + ampoules qui clignotent
   (`#ffcc4d`, `#e2132b`, `#3fae5a`, `#fdf0e2`).
6. **Logo rond** Galzin (`assets/img/galzin-logo.png`), ombre portée, parfois léger balancement.

### Composants

- **Titre doré** (`.gold`) : Bebas Neue, `linear-gradient(180deg, #fff3c4 0%, #ffcc4d 40%, #e3a35a 75%, #c99a4a 100%)`
  en `background-clip: text` + `drop-shadow(0 8px 0 #3d050c)`. Dans l'app, version animée « shine ».
- **Titre crème** (`.h`) : Bebas Neue crème, `text-shadow: 0 8px 0 #3d050c, 0 14px 30px rgba(0,0,0,.45)`
  (ombre dure bordeaux décalée vers le bas = effet « sticker »).
- **Pastille** (`.pill`) : pilule Bebas Neue, fond dégradé vert sapin, **contour or 4 px**, texte crème.
  Variantes : `.pill.red` (fond rouge) et `.pill.goldbg` (fond doré, texte `#8e0d1c`, contour bordeaux).
- **Ovale de prix cuivré** (`.oval`) : ellipse dégradé cuivre `135deg #8a4a1c → #d89d58 → #f1c680 → #d89d58 → #8a4a1c`,
  contour `#3b1f0e` 7 px, reflet intérieur, prix en Crimson Pro 700 brun (`27,50` + `€` plus petit).
- **Carte / ticket crème** : fond `#fdf0e2`, double liseré `0 0 0 3px gold, 0 0 0 7px green`, coins 22 px,
  ligne de découpe pointillée avec encoches rondes (ticket gagnant).
- **Encadré code promo** (`.codebox`) : crème, pointillés rouges 6 px, liseré or ; le code est
  **tapé lettre à lettre** à l'écran.
- **Badge rond doré** (chiffres, « 1 », « 2 », « 3 »), contour bordeaux 8 px.
- **Bouton principal de l'app** : pilule dégradé `#a8662d → #e3a35a → #ffcc4d`, texte encre, ombre
  bordeaux + liseré vert + liseré crème, reflet qui balaie, pulsation.
- Emojis festifs autorisés avec parcimonie : 🎁 🎄 ⭐ 🔔 ✨ 🎅.

### Ton et règles de texte

- Chaleureux, festif, simple, tutoiement dans les TikTok (« Tu choisis laquelle ? »), vouvoiement
  dans l'app et les règles (« Tournez la roue »).
- **« Chocolatine »**, jamais « pain au chocolat » (sauf dans les consignes caisse internes,
  qui citent le libellé caisse).
- Prix au format français : `27,50 €`, `-30 %` (espace insécable).
- Toujours rappeler les limites quand on parle de la Roue : **dans la limite des stocks, selon
  l'assortiment de la boutique, 1 partie par jour, coupon à scanner en premier**.
- Formules récurrentes : « Joyeuses fêtes ! », « 100 % gagnant », « 100 % maison par nos chefs
  pâtissiers », « Photos non contractuelles ».

### Animation (vidéos HyperFrames + GSAP)

Helpers réutilisés partout : `pop` (scale 0.5 → 1, `back.out(1.8)`), `rise` (y +50 → 0),
`slam` (scale 2.4 → 1 avec rotation, `power4.in`), `write` (dévoilement clip-path gauche → droite
pour le manuscrit), `typeCode` (code promo tapé caractère par caractère). Rayons qui tournent
de 40° sur toute la durée, neige en boucle, ampoules en yoyo, fondu d'entrée/sortie bordeaux.
Seed aléatoire fixe (générateur déterministe) pour la neige et les sapins.

---

## 2. L'app « La Roue de Noël »

- **URL** : https://galzin-roue-noel.vercel.app · **repo** `app-noel` · déployé sur Vercel
  (dossier `public/` servi tel quel, pas de build) · back-end **Supabase** (tirage côté serveur).
- **Période** : du **30 novembre** au **24 décembre 2026** (config `ouverture: 2026-11-30` ;
  les guides managers disent « 1er décembre » — à harmoniser si on les réimprime).
- **Parcours (4 écrans)** :
  1. **Accueil** : logo, « Maison Galzin vous offre », **LA ROUE / DE NOËL**, « Jusqu'à -30 % sur nos
     gourmandises ! », bouton « Je tente ma chance », lien « J'active ma carte Galzin → ».
     (Avant l'ouverture : écran « OH OH OH ! un peu de patience » + compte à rebours.)
  2. **Formulaire « VOS INFOS »** : prénom, nom, **e-mail**, **n° de carte de fidélité (6 chiffres
     sous le code-barres)**, case « majeur(e) + règlement », notice RGPD.
  3. **Roue** (canvas) : 10 parts alternant rouge / crème / vert / or, moyeu = logo Galzin
     (« GO » au survol), pointeur doré qui « tique ». Révélation : le produit puis la remise
     défile comme une machine à sous.
  4. **Ticket gagnant** : « VOUS AVEZ GAGNÉ », **-10 / -20 / -30 %** sur 1 produit, encadré
     « ⚠️ À LIRE AVANT DE COMMANDER », **code-barres Code 128**, code texte, **horloge en direct**
     (anti-capture d'écran), bouton « Télécharger mon code-barres ».
- **Les 10 produits** : Chocolatine, Croissant, Pain aux raisins, Muffin chocolat, Beignet au chocolat,
  Feuille de palmier, Cookie au chocolat, Bugne, Suisse chocolat, Cookie éclats de noisettes
  (10 produits × 3 remises = 30 offres, 5 000 codes caisse uniques ; tartelette citron,
  millefeuille, royal, russe, fouace et chausson retirés).
- **Règles** : 100 % gagnant · 1 partie par carte **et** par e-mail et par jour (le même jour on
  retrouve le même coupon) · coupon **à scanner en premier, avant la commande** (le scan ajoute le
  produit + la remise, ne pas retaper le produit) · utilisable une seule fois, jusqu'au 24/12 ·
  dans la limite des stocks et selon l'assortiment ; produit absent = ni échange ni compensation,
  mais possible le jour même dans une autre boutique Galzin qui l'a.
- **Carte de fidélité** : gratuite, à activer sur https://www.galzin.fr/fidelite/
- **Technique** : `public/config.js` est le seul fichier de réglage (dates, format du code,
  textes de validité, mode démo sans clés). Admin sur `/admin.html` (participations, export CSV,
  import des codes, « Préparer le lancement »). Anti-triche : tirage dans la fonction Supabase
  `tourner_roue`, RLS, limites par IP, cartes `TEST…` pour les essais. Purge RGPD à 3 mois.
  CSP stricte dans `vercel.json` (aucun script externe ni inline).
- **QR code** : `qr/qr-roue-noel.svg` / `qr-roue-noel-logo.png` (sur le calendrier en boutique,
  dans la file d'attente).
- **Docs** (`docs/`) : règlement PDF, consigne caisse, guide manager (3 p.), fiche recto-verso
  manager, registre RGPD, modèle d'import des codes. Même DA en version print claire : titres
  Bebas Neue `#8e0d1c` / `#c8162f`, filets or, cartes crème, bandeau rouge en haut de page.
- Contacts dans les docs : Noah Touati — noah@galzin.fr · Fabien — fabien@galzin.fr.

---

## 3. Les bûches de Noël 2026

- **Offre** : **-10 %** avec le code **`GALZIN-BUCHE-2026`**, en précommande **sur galzin.fr
  uniquement**, jusqu'au **vendredi 18 décembre 2026 inclus**. +5 % toujours crédités sur la carte
  de fidélité.
- **4 bûches Prestige — 27,50 €** (24,75 € avec le code) :
  | Bûche | Accroche | Composition |
  |---|---|---|
  | **Citron-Pistache** | toute fraîche | biscuit joconde pistache, crémeux pistache, mousse citron, chantilly pistache |
  | **Cœur d'Hiver** | aux fruits rouges (existe aussi en bûchette) | biscuit chou, croustillant popcorn, mousse fruits rouges, roulé fruits rouges, ganache montée chocolat blanc vanille |
  | **Crème des bois** | au marron · **sans gluten** | pâte de marron, streusel, cœur crème brûlée vanille, mousse légère au marron, compotée de myrtille |
  | **Casse-Noisette** | praliné & chocolat au lait | biscuit succès éclat de noisette, croustillant praliné, insert praliné, mousse vanille, glaçage chocolat lait |
- **Retrouvez aussi** : **Bûches Tradition** crème au beurre café, vanille ou chocolat —
  20 cm 24,50 € · 30 cm 32,50 € · **Bûches glacées** omelette norvégienne / pavlova — 27,50 € · 28,90 €
  · **Bûchettes** individuelles 3,90 € (3+1 offerte) · + pain d'épices, panettone et cakes de Noël.
- Photos détourées : `references/buches/buche-1..4.png` et `videos/galzin-buches-prestige/assets/img/`
  (`citron-pistache.png`, `coeur-hiver.png`, `creme-des-bois.png`, `casse-noisette.png`) ;
  dépliant source `references/buches/depliant-noel-recto|verso.webp`. Les originaux font 400 px
  (agrandis ×2) : demander des photos HD si besoin de netteté.

## 4. Jeu concours « 3 bûches à gagner chaque semaine »

Google Form (lien : https://docs.google.com/forms/d/1RtR5s-Qal-Y8xkFU_cUqKTqVCsTOO0daju9tFuPeF9k/viewform).
Tirages les **jeudis 3, 10 et 17 décembre** (9 h, automatiques via Apps Script, 3 gagnants à chaque
fois, 9 au total) · inscriptions jusqu'au **mercredi 16/12 à 23 h 59** · une inscription = tous les
tirages restants · majeurs, France métropolitaine, carte de fidélité · gagnants contactés par
téléphone / e-mail, retrait dans la boutique choisie avant le 24/12. Mention obligatoire :
« Ce jeu n'est ni organisé ni parrainé par Google ni par TikTok/Instagram. »

---

## 5. Ce qui est déjà produit (branche `claude/lucid-dirac-7w7ngd` de MOTION-)

| Projet | Format | Durée | Contenu |
|---|---|---|---|
| `galzin-roue-noel` | TV 16:9 muette | 21 s | pub de l'app, fin « Le QR code se trouve en caisse » (gardée telle quelle) |
| `galzin-roue-noel-v2` | TV 16:9 muette | 25,4 s | dates 30/11 → 24/12 + règles |
| `galzin-roue-noel-tiktok` | TikTok | 67 s | voix off, règles, jeu en ligne (lien en description), limite des stocks — `RECAP-TIMECODE.md` |
| `galzin-buches-prestige` | TV 16:9 muette | 25,4 s | 4 Prestige + « Retrouvez aussi », commande boutique / galzin.fr |
| `galzin-buches-precommande-tv` | TV 16:9 muette | 22 s | code -10 % jusqu'au 18/12, vrai QR vers galzin.fr |
| `galzin-buches-tiktok` | TikTok | 53,5 s | lancement de la série bûches |
| `galzin-buche-{citron-pistache,coeur-hiver,creme-des-bois,casse-noisette}-tiktok` | TikTok | 15–16,6 s | focus par bûche |
| `galzin-buches-vote-tiktok` | TikTok | 14 s | « Tu choisis laquelle ? » 1-2-3-4 (musique seule) |
| `galzin-buches-{tuto,urgence,zoom}-tiktok` | TikTok | 16,5–24 s | comment utiliser le code / bientôt fini / zoom gourmand |
| `galzin-story-buche-*` ×4, `-buches-code`, `-buches-sondage`, `-buches-j7/j3/j1/j0` | Story | 6–8 s | bûche du jour, code, sondage chocolat vs fruits rouges, compte à rebours |
| `galzin-jeu-buches-tiktok` | TikTok | 25,5 s | jeu concours, voix off — `RECAP.md` |
| `galzin-story-1er-decembre` | Story | 18,8 s | porte de calendrier de l'Avent « 1er décembre », « Bienvenue dans la période de Noël », s'abonner |

- Récap complet, descriptions à copier et **planning de publication** (30/11 → 18/12) :
  `videos/galzin-buches-tiktok/RECAP-SERIE.md`.
- Générateurs : les vidéos bûches / jeu / story sont **générées par script** —
  `videos/galzin-buches-tiktok/tools/gen.py` (série 1), `gen2.py` (vague 2), `gen3.py` (jeu),
  `gen4.py` (1er décembre) ; audio `tools/audio_series*.py` + `.json`. Pour une nouvelle vidéo de
  la même famille, **ajoute une fonction dans ces scripts** plutôt que de repartir de zéro.
- Stories : laisser libre la zone « lien dans la story » (sticker lien vers galzin.fr) et la zone
  sous « VOTE ICI » (sticker sondage).

## 6. Audio / voix off

- ElevenLabs **« Chloé – Warm, Friendly & UGC Ready »**, modèle **eleven_v4**, avec indications de
  jeu `[excited]`, `[cheerfully]`, `[playful]`, `[laughs softly]`, `[serious]`, `[warmly]`.
- Écrire **« Galzain »** dans le texte envoyé (prononciation nasale « gal-zin » comme « vin ») ;
  « galzin.fr » se dit « galzin point FR ».
- Musique de Noël synthétisée (`tools/audio.py`), ducking doux (voix 8–10 dB au-dessus), effets
  calés à l'image (whoosh, pops, bips de scan, tic-tic de roue, carillons, grelots), fondu final,
  −14 LUFS.
- Livrer 3 versions : `…-voix-off.mp4`, `….mp4` (musique + effets), `…-sans-audio.mp4`, + pistes
  séparées 48 kHz dans `audio/`. Les pubs TV en boutique sont **muettes** et doivent boucler
  (end card + fondu).

## 7. Formats

| Usage | Taille | Notes |
|---|---|---|
| TV boutique | 1920×1080 | muette, 20–25 s, boucle |
| TikTok / Reels / Stories | 1080×1920, 30 i/s | stories 6–8 s, TikTok 14–67 s |
| App | mobile, colonne 480 px max | |
| Docs boutique | A4 / A5 imprimables (HTML → PDF) | |

## 8. Façon de travailler

- Partir du projet existant le plus proche (copier polices, logo, gsap, décor) ou du générateur.
- Proposer d'abord un storyboard / quelques images clés, puis rendre ; vérifier visuellement
  (snapshots HyperFrames) avant de livrer.
- Toujours recouper les dates / règles avec `app-noel/public/config.js` et `public/reglement.html`
  (source de vérité juridique) avant d'écrire un texte sur la Roue.
- Commits en anglais, clairs (`Add Galzin … TikTok (15s)`), rendus MP4 ajoutés avec `git add -f`.
