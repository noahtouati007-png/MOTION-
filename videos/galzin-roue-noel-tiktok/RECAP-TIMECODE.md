# Galzin – La Roue de Noël (TikTok 1080×1920, 30 i/s, 47,5 s)

Règles reprises du règlement en ligne (version du 30/11/2026) : jeu du 30 novembre au 24 décembre, prénom + nom + e-mail + n° de carte de fidélité, 1 partie par jour (par carte et par e-mail), 100 % gagnant, -10 / -20 / -30 % sur 1 des 10 produits, coupon valable le jour même, une seule fois, à scanner en premier (le scan ajoute le produit et sa remise).

| Timecode | Scène | Texte à l'écran | Voix off |
|---|---|---|---|
| 0,0 – 2,6 | Roue qui tourne, titre | LA ROUE DE NOËL | « Chez Galzin, Noël se joue tous les jours ! » |
| 2,6 – 6,1 | Dates | DU 30 NOVEMBRE AU 24 DÉCEMBRE | « Du 30 novembre au 24 décembre, tournez la Roue de Noël… » |
| 6,1 – 9,2 | -30 % + croissant / chocolatine | JUSQU'À -30 % sur nos gourmandises ! | « …et gagnez jusqu'à -30 % sur nos gourmandises. » |
| 9,2 – 10,4 | Pastilles 1 2 3 | C'EST TRÈS SIMPLE ! | « C'est très simple. » |
| 10,4 – 12,7 | ① QR sur le comptoir, téléphone qui scanne (bip 11,47) | SCANNEZ LE QR CODE EN CAISSE | « Scannez le QR code en caisse. » |
| 12,7 – 17,8 | ② Vrai formulaire de l'app, champs surlignés | ENTREZ VOS INFOS · Prénom · Nom · E-mail · N° de carte | « Entrez votre prénom, votre nom, votre e-mail et votre numéro de carte de fidélité. » |
| 17,8 – 19,9 | ③ Roue → s'arrête sur CHOCOLATINE (tic-tic + carillon 19,45) | TOURNEZ LA ROUE ! | « Puis… tournez la roue ! » |
| 19,9 – 26,4 | Pastilles -10 / -20 / -30 %, produits | 100 % GAGNANT · + 8 autres gourmandises | « C'est 100 % gagnant : -10, -20 ou -30 %, sur une chocolatine, un croissant, un cookie… » |
| 26,4 – 31,6 | 3 cartes règles | 1 PARTIE PAR JOUR · VALABLE LE JOUR MÊME · UNE SEULE FOIS | « Vous avez droit à une partie par jour. Votre coupon est valable le jour même, une seule fois. » |
| 31,6 – 37,6 | Vrai ticket de l'app + écran caisse « 1 CHOCOLATINE -30 % » (bip 35,2) | SCANNEZ-LE EN PREMIER avant de commander · Produit + remise ajoutés tout seuls ! | « Et surtout : faites-le scanner en premier, avant de commander. Le produit et sa remise s'ajoutent tout seuls. » |
| 37,6 – 42,0 | Carte de fidélité | PAS ENCORE DE CARTE ? ACTIVEZ-LA GRATUITEMENT · GALZIN.FR | « Pas encore de carte ? Activez-la gratuitement sur galzin.fr. » |
| 42,0 – 47,5 | End card : logo, QR, mentions légales, fondu | LE QR CODE VOUS ATTEND EN CAISSE ! · Joyeuses fêtes ! | « Le QR code vous attend en caisse. Joyeuses fêtes ! » |

Voix off : ElevenLabs « Chloé – Warm, Friendly & UGC Ready » (eleven_multilingual_v2), lue d'une traite, texte envoyé avec « Galzain » pour la prononciation nasale. Prise retenue : `audio/elevenlabs/prise-A.mp3` (prise B gardée en secours). Calée à +0,40 s, nivelée phrase par phrase.
Musique : boucle de Noël synthétisée (`tools/audio.py` : glockenspiel, grelots, nappe, basse), ducking doux sous la voix, fondu final 45,4 → 47,5 s. Effets : whoosh aux changements de scène, pops, bips de scan, clics sur les champs, tic-tic de roue, carillons.

Fichiers :
- `renders/galzin-roue-noel-tiktok-voix-off.mp4` : voix off + musique + effets (−14 LUFS)
- `renders/galzin-roue-noel-tiktok.mp4` : musique + effets, sans voix
- `renders/galzin-roue-noel-tiktok-sans-audio.mp4` : sans aucun son
- `audio/voix.wav`, `audio/musique.wav`, `audio/sfx.wav`, `audio/mix.wav`, `audio/mix-sans-voix.wav` : pistes séparées 48 kHz
