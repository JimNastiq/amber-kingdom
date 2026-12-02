# Royaumes d'Ambre (Amber Kingdom)

Prototype de jeu de stratégie au tour par tour dans le navigateur, inspiré des classiques du genre (carte d'aventure, villes, combats tactiques sur hexagones). Tout tient dans un seul fichier `index.html`, sans dépendance : il suffit de l'ouvrir dans un navigateur, sur ordinateur ou mobile.

## Contenu du prototype

- Carte générée aléatoirement avec brouillard de guerre, ressources, mines, coffres, autels et puits
- Ville avec habitats de créatures, hôtel de ville, guilde des mages et marché
- Combats sur hexagones : initiative, tireurs, unité volante, ripostes, sorts (Éclair, Soins, Hâte), mode auto
- Montée de niveau du héros avec choix de compétence
- Adversaire contrôlé par l'ordinateur
- Sauvegarde automatique dans le navigateur

**But :** prendre Fangemort, la ville ennemie.

## Graphismes

Toutes les créatures et les deux héros utilisent des sprites en pixel art (`sprites/`), générés avec Midjourney puis pixellisés. Les images d’origine sont dans `sprites/sources/`.

`tools/pixelize.py` transforme une image générée (par exemple avec Midjourney) en sprite : détourage du fond, mise à l'échelle sur une grille de pixels, palette de 32 couleurs et contour sombre.

```
python3 tools/pixelize.py sprites/sources/golem.jpg sprites/golem128.png 128
```

Dépendances : `pillow`, `numpy`, `scipy`.

## Jouer en ligne

Activer GitHub Pages (Settings → Pages → branche `main`, dossier `/`). Le jeu sera alors disponible à l'adresse `https://jimnastiq.github.io/amber-kingdom/`.
