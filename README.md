# Bataille Navale — Mode d'emploi

Ce projet propose une version simplifiée du jeu **Bataille Navale** en mode terminal.  
Le programme place automatiquement **4 bateaux de types différents** sur une grille de **8 lignes × 10 colonnes**.  
Le joueur entre des coordonnées pour tirer et tenter de couler tous les bateaux.

---

##  Présentation générale

Le jeu utilise une grille de taille **8 × 10**, sur laquelle sont placés aléatoirement quatre bateaux :

- 🚢 **Porte-Avion** — longueur 4  
- ⛴ **Croiseur** — longueur 3  
- 🚣 **Torpilleur** — longueur 2  
- 🐟 **Sous-Marin** — longueur 2  

Les bateaux peuvent être horizontaux ou verticaux et **ne se chevauchent jamais**.

À chaque tour :
- le joueur saisit deux entiers (`ligne colonne`),
- le tir est enregistré,
- le jeu indique s’il s’agit d’un tir dans l’eau, d’un tir touché, ou si un bateau est coulé.

Lorsque **tous les bateaux** sont coulés, la partie se termine.

---

##  Comment lancer le jeu

Depuis la racine du projet, exécutez :

```bash
python main.py
```

Le programme affiche alors la grille des tirs, vide au début, puis demande une saisie :
Votre tir (ligne colonne) :
Le format attendu est :
```
3 5
```
où :
ligne est un entier entre 1 et 8
colonne est un entier entre 1 et 10

## Règles d’affichage
Après chaque tir :  
`À l'eau...` → le tir ne touche aucun bateau (o sur la grille)  
`Touché ! `→ le tir touche un bateau (x sur la grille)  
`[Nom du bateau] coulé ! `→ le bateau est complètement détruit,
et il apparaît sur la grille avec son emoji :  
- 🚢 Porte-Avion
- ⛴ Croiseur
- 🚣 Torpilleur
- 🐟 Sous-Marin

Exemple de grille (extrait) :
```
. o . . . . . . . .
. 🚢🚢🚢🚢. . . . .
. . . . . . . . . .
````

## Structure du Projet
```bash
projet-bataille-navale/
│
├── main.py              # Boucle principale du jeu
├── grille.py            # Classe Grille (gestion des tirs, affichage)
├── bateau.py            # Classe Bateau + sous-classes (4 types)
│
├── story_grille.py      # Scénarios "user story"
├── story_bateau.py
│
├── test_grille.py       # Tests unitaires Grille
├── test_bateau.py       # Tests unitaires Bateau
├── test_position.py     # Tests sur le calcul des positions
│
├── README.md            # Ce document
├── .gitignore           # Fichiers ignorés par Git
└── requirements.txt     # Dépendances minimales (pytest, etc.)
```
## Fonctionnement interne (résumé)
Le fonctionnement interne du jeu repose sur une organisation simple et cohérente : les différents types de bateaux sont définis dans le fichier `bateau.py`, chacun étant capable de déterminer les positions exactes qu’il occupe sur la grille grâce à sa méthode `positions`. La grille, implémentée dans la classe `Grille`, utilise une liste linéaire pour stocker l’ensemble de ses cases et permet d’enregistrer chaque tir via la méthode `tirer(ligne, colonne)`. Après chaque tir, le jeu vérifie si un bateau est entièrement touché et donc coulé. Lorsque l’ensemble des bateaux ont été détruits, un message final indique la fin de la partie et le nombre total de coups nécessaires.

## Dépannage rapide
- Entrée invalide : le jeu redemande une ligne correcte.
- Emoji non visibles : utilisez un terminal compatible UTF-8.
- Quitter la partie : interrompre l’exécution (Ctrl+C).

## bon jeu!


