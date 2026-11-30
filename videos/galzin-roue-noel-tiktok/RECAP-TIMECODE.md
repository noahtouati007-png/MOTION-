# Galzin – La Roue de Noël (TikTok 1080×1920, 30 i/s, 67 s)

Règles reprises du règlement en ligne (version du 30/11/2026) : jeu du 30 novembre au 24 décembre, en boutique (QR code en caisse) **ou en ligne (lien en description)**, prénom + nom + e-mail + n° de carte de fidélité, 1 partie par jour, 100 % gagnant, -10 / -20 / -30 % sur 1 des 10 produits, coupon valable le jour même, une seule fois, à scanner en premier. **Dans la limite des stocks et selon l'assortiment de la boutique : pas d'échange ni de compensation, mais possible le jour même dans une autre boutique Galzin qui a le produit.**

| Timecode | Scène | Texte à l'écran | Voix off |
|---|---|---|---|
| 0,0 – 3,9 | Roue qui tourne, titre | LA ROUE DE NOËL | « Chez Galzin, cette année, Noël se joue tous les jours ! » |
| 3,9 – 7,2 | Dates | DU 30 NOVEMBRE AU 24 DÉCEMBRE | « Du 30 novembre au 24 décembre, tournez la Roue de Noël… » |
| 7,2 – 10,9 | -30 % + croissant / chocolatine | JUSQU'À -30 % sur nos gourmandises ! | « …et gagnez jusqu'à -30 % sur vos gourmandises préférées ! » |
| 10,9 – 12,2 | Pastilles 1 2 3 | C'EST TRÈS SIMPLE ! | « Et c'est super simple. » |
| 12,2 – 13,7 | ① QR sur le comptoir, téléphone qui scanne (bip 13,2) | SCANNEZ LE QR CODE EN CAISSE | « Scannez le QR code en caisse… » |
| 13,7 – 17,5 | ① bis : vraie page d'accueil de l'app, flèche vers la description | OU JOUEZ EN LIGNE depuis chez vous ! · 🔗 LIEN EN DESCRIPTION | « …ou jouez directement en ligne, depuis chez vous : le lien est en description ! » |
| 17,5 – 23,2 | ② Vrai formulaire, champs surlignés | ENTREZ VOS INFOS · Prénom · Nom · E-mail · N° de carte | « Ensuite, entrez votre prénom, votre nom, votre e-mail et votre numéro de carte de fidélité. » |
| 23,2 – 25,7 | ③ Roue → CHOCOLATINE (tic-tic + carillon 25,2) | TOURNEZ LA ROUE ! | « Et là… tournez la roue ! » (petit rire) |
| 25,7 – 32,8 | -10 / -20 / -30 %, produits | 100 % GAGNANT · + 8 autres gourmandises | « Et c'est 100 % gagnant : -10, -20 ou -30 %, sur une chocolatine, un croissant, un cookie… » |
| 32,8 – 37,8 | 3 cartes règles | 1 PARTIE PAR JOUR · VALABLE LE JOUR MÊME · UNE SEULE FOIS | « Vous avez droit à une partie par jour. Votre coupon est valable le jour même, une seule fois. » |
| 37,8 – 43,4 | Ticket de l'app + caisse « 1 CHOCOLATINE -30 % » (bip 41,25) | SCANNEZ-LE EN PREMIER avant de commander · Produit + remise ajoutés tout seuls ! | « Et surtout : faites-le scanner en premier, avant de commander. Le produit et sa remise s'ajoutent tout seuls ! » |
| 43,4 – 56,4 | Boutique ✕ puis autre boutique ✓ | DANS LA LIMITE DES STOCKS · selon les produits disponibles en boutique · PRODUIT ABSENT ? ni échange, ni compensation · MAIS… LE JOUR MÊME, dans une autre boulangerie Galzin qui a votre produit ! | « Petite précision : c'est dans la limite des stocks, et selon les produits disponibles dans votre boutique. Si votre produit n'y est pas, malheureusement, on ne peut ni l'échanger, ni le compenser… mais vous pouvez aller le jour même dans une autre boulangerie Galzin qui l'a ! » |
| 56,4 – 60,4 | Carte de fidélité | PAS ENCORE DE CARTE ? ACTIVEZ-LA GRATUITEMENT · GALZIN.FR | « Pas encore de carte ? Activez-la gratuitement sur galzin.fr. » |
| 60,4 – 67,0 | End card : logo, QR **ou** lien en description, mentions, fondu | LE QR CODE VOUS ATTEND EN CAISSE · OU LIEN EN DESCRIPTION · Joyeuses fêtes ! | « Allez, le QR code vous attend en caisse… ou le lien en description ! Joyeuses fêtes ! » |

## Description TikTok / Reels (à copier)

🎄 La Roue de Noël Galzin est de retour ! Tournez la roue et gagnez jusqu'à -30 % sur nos gourmandises, 100 % gagnant 🎁
👉 Jouez ici : https://galzin-roue-noel.vercel.app (ou scannez le QR code en caisse)
Du 30 novembre au 24 décembre · 1 partie par jour avec votre carte de fidélité · Dans la limite des stocks · Règlement sur le site.

## Audio

Voix off : ElevenLabs « Chloé – Warm, Friendly & UGC Ready », modèle **eleven_v4** (indications de jeu [excited], [cheerfully], [playful], [laughs softly], [serious], [warmly] pour une lecture plus vivante), « Galzain » écrit phonétiquement. Prise retenue : `audio/elevenlabs/v4/prise-v4-A.mp3` (B en secours ; anciennes prises multilingual v2 dans `audio/elevenlabs/prise-A|B.mp3`). Calée à +0,40 s, nivelée phrase par phrase.
Musique de Noël synthétisée (`tools/audio.py`), ducking doux (voix 8 à 10 dB au-dessus), fondu final 64,9 → 67 s. Effets : whoosh, pops, bips de scan, clics, tic-tic de roue, carillons.

Fichiers :
- `renders/galzin-roue-noel-tiktok-voix-off.mp4` : voix off + musique + effets (−14 LUFS)
- `renders/galzin-roue-noel-tiktok.mp4` : musique + effets, sans voix
- `renders/galzin-roue-noel-tiktok-sans-audio.mp4` : sans aucun son
- `audio/voix.wav`, `audio/musique.wav`, `audio/sfx.wav`, `audio/mix.wav`, `audio/mix-sans-voix.wav` : pistes séparées 48 kHz
