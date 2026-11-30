# Vidéo de présentation (version finale V4, 13 min 42)

Vidéo d'évaluation du projet (MIAGE, Interopérabilité des SI). La vidéo elle-même (195 Mo) n'est pas dans le code du dépôt : elle est [sur YouTube](https://youtu.be/HzwGt8jeZyY) et jointe, avec ses sous-titres, à la [release v1.0.0](https://github.com/maudgranger-lab/bien-dans-mes-claquettes/releases/tag/v1.0.0).

## Contenu du dossier

| fichier ou dossier | rôle |
|---|---|
| `script_voix_off.md` | séquencier et texte de la voix off (S0 à S8) |
| `sequence_demo.md` | démonstration enregistrée à l'écran (séquence D), nouvelles versions courtes de S3 et S4, commandes testées |
| `prompts_images.md` | consignes données à ChatGPT pour les illustrations (images sans texte ni chiffre) |
| `diapos.typ`, `diapos.pdf` | diapositives de la vidéo (Typst) |
| `anim.typ` | cartons et calques animés, compilés étape par étape |
| `figures/`, `cartes/`, `extraits/` | figures du rapport, cartes Natural Earth (domaine public), pages réelles du rapport |
| `montage/bdmc_video4.srt` | sous-titres en français |
| `montage/plan_de_montage4.md` | plan de montage minuté : ce qu'on voit à chaque instant |
| `montage/outils/` | chaîne de montage, voir ci-dessous |

## Chaîne de montage

Dans `montage/`, avec la variable `BDMC_DEPOT` qui pointe vers la racine du dépôt :

1. `transcrire.py` : transcription mot à mot des prises de voix (faster-whisper) ;
2. `voix4.py` : assemblage de la voix off et carte des mots (`voix4_carte.json`) ;
3. `musique.py` : nappe musicale générée ;
4. `cartes.py`, puis `anim4.sh` : cartes, puis cartons et calques de `anim.typ` ;
5. `plan4.py` : plan de montage, chaque plan calé sur un mot de la voix (`plan4.json`) ;
6. `rendu.py` : rendu des plans (Pillow et ffmpeg) ;
7. `srt4.py`, `plan_md4.py` : sous-titres et plan de montage lisible ;
8. `assembler4.py` : assemblage final (`bdmc_video4.mp4`).

Les prises de voix, les illustrations et les logos ne sont pas versionnés : `voix_off/`, `diapos/` et `logos/` sont ignorés par git, et les logos restent soumis aux droits de leurs titulaires.

## Versions précédentes

Les montages V1 à V3 (sous-titres, plans de montage, scripts) ont été retirés après la version 1.0.0 pour ne garder que la version finale. Ils restent consultables dans l'historique Git et dans la [release v1.0.0](https://github.com/maudgranger-lab/bien-dans-mes-claquettes/releases/tag/v1.0.0) (tag `v1.0.0`, code source).
