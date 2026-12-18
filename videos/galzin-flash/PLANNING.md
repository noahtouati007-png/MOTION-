# Flashs écrans Galzin — décembre 2026 / janvier 2027

Demande de Philippe Desroches (16/12) : des « flashs » qui accrochent le regard sur les écrans boutique.
Tous en 1920×1080, muets. Version calme (retour du 16/12 : « trop rapide, trop dynamique ») : rythme ×1,5, entrées en fondu, plus de flashs blancs ni d'étincelles. Générés par `tools/gen.py` (`python3 tools/gen.py [projet…]`).

| Flash | Durée | Contenu |
|---|---|---|
| `galzin-flash-buches-moins10` | 15 s | -10 % sur les bûches · code GALZIN-BUCHE-2026 · jusqu'au ven. 18/12 + QR galzin.fr |
| `galzin-flash-buches-dernier-jour` | 15 s | idem, « DERNIER JOUR ! » (à passer le 18/12) |
| `galzin-flash-buches-boutique` | 15 s | -10 % sur chaque bûche commandée en boutique, jusqu'au jeu. 24/12 inclus (note interne du 18/12) |
| `galzin-flash-buches` | 30 s | un écran fixe par bûche : photo, description, prix (fondus enchaînés, boucle sans coupure) |
| `galzin-flash-pain-figues` | 13,5 s | Pain aux figues détouré, 2,60 € · « existe aussi aux noix » |
| `galzin-flash-galettes-teaser` | 12 s | « Les galettes arrivent ! » + 10 fèves Minions |
| `galzin-flash-galettes-minions` | 15 s | Galzin × Les Minions, 10 fèves à collectionner, « Quel champion… » |
| `galzin-flash-galettes-prix` | 12 s | 4 / 6 / 8 parts : 12,90 / 17,90 / 22,90 € |
| `galzin-flash-galettes-parfums` | 13,5 s | Frangipane · Nutella · Pomme |

## Boucles prêtes à passer (`renders/`)

| Période | Fichier | Ordre |
|---|---|---|
| 16 → 17/12 | `boucle-1-16-17dec.mp4` | -10 %, bûches, -10 %, pain figues |
| 18/12 | `boucle-2-18dec.mp4` | dernier jour (web), bûches, -10 % boutique, pain figues |
| 19 → 24/12 | `boucle-3-19-24dec.mp4` | -10 % boutique, bûches, -10 % boutique, pain figues |
| 25 → 29/12 (alternance) | `boucle-4-25-29dec.mp4` | bûches, teaser galettes, pain figues, Minions |
| à partir du 30/12 | `boucle-5-epiphanie.mp4` | Minions, prix, parfums, pain figues |

## Hypothèses à valider
- Pas de date d'arrivée des galettes affichée (la vidéo Minions dit « dès le 2 janvier ») → « Bientôt ».
- Prix 4/6/8 parts repris de la vidéo Minions, affichés sans préciser le parfum.
- Une seule photo de galette (détourée, `references/galettes/`) utilisée pour les 3 parfums.
- Pas de photo du pain aux noix, pas de vidéos des chefs.
