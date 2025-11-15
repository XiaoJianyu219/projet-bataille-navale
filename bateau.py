# bateau.py

class Bateau:
    def __init__(self, ligne, colonne, longueur=1, vertical=False, marque="⛵"):
        """
        Représente un bateau.
        - ligne, colonne : position de départ du bateau (pas de valeur par défaut)
        - longueur       : taille du bateau (par défaut 1)
        - vertical       : True si le bateau est vertical, False s'il est horizontal (par défaut False)
        """
        self.ligne = ligne          # 必须给
        self.colonne = colonne      # 必须给
        self.longueur = longueur    # 默认 1
        self.vertical = vertical    # 默认 False (水平)
        self.marque=marque

    @property
    def positions(self):
        if self.vertical:
            return [(self.ligne + i, self.colonne) for i in range(self.longueur)]
        else:
            return [(self.ligne, self.colonne + i) for i in range(self.longueur)]

    def coule(self, grille) -> bool:
        """Retourne True si toutes les cases du bateau sont marquées 'x' sur la grille."""
        for (l, c) in self.positions:
            idx = grille.index(l, c)
            ch =grille.matrice[idx]
            if ch not in ("x",self.marque):   # 只要有一格不是 x，就还没沉，并且同时接受emoji形式
                return False
        return True
    
class PorteAvion(Bateau):
    def __init__(self, ligne, colonne, vertical=False):
        super().__init__(ligne, colonne, longueur=4, vertical=vertical, marque="🚢")


class Croiseur(Bateau):
    def __init__(self, ligne, colonne, vertical=False):
        super().__init__(ligne, colonne, longueur=3, vertical=vertical, marque="⛴")


class Torpilleur(Bateau):
    def __init__(self, ligne, colonne, vertical=False):
        super().__init__(ligne, colonne, longueur=2, vertical=vertical, marque="🚣")


class SousMarin(Bateau):
    def __init__(self, ligne, colonne, vertical=False):
        super().__init__(ligne, colonne, longueur=2, vertical=vertical, marque="🐟")
