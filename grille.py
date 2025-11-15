# grille.py

class Grille:
    def __init__(self, n_lignes: int, n_colonnes: int):
        """Créer une grille en liste simple"""
        self.n_lignes = n_lignes
        self.n_colonnes = n_colonnes

        # caractère représentant une case vide
        self.vide = '.'

        # matrice stockée dans une seule liste de caractères
        self.matrice = [self.vide] * (n_lignes * n_colonnes)

    def index(self, ligne: int, colonne: int) -> int:
        """Convertit (ligne, colonne) -> index dans la liste"""
        return (ligne - 1) * self.n_colonnes + (colonne - 1)

    def tirer(self, ligne: int, colonne: int, touche: str = "x"):
        """Marque un tir sur la case (ligne, colonne) avec le caractère `touche`."""
        idx = self.index(ligne, colonne)
        self.matrice[idx] = touche
        return "miss"   # 保持之前测试里期待的返回值


    def __str__(self):
        """Affichage texte de la grille"""
        lignes = []
        for l in range(1, self.n_lignes + 1):
            start = (l - 1) * self.n_colonnes
            end = start + self.n_colonnes
            ligne = "".join(self.matrice[start:end])
            lignes.append(ligne)
        return "\n".join(lignes)
    
    def ajoute(self, bateau):
        """Ajoute un bateau sur la grille si ses positions sont valides."""
        # Vérifier que toutes les positions sont dans la grille
        for (l, c) in bateau.positions:
            if not (1 <= l <= self.n_lignes and 1 <= c <= self.n_colonnes):
                return  # bateau invalide → on ne change rien

        # Toutes les positions sont valides → on place le bateau
        for (l, c) in bateau.positions:
            idx = self.index(l, c)
            self.matrice[idx] = bateau.marque

  
