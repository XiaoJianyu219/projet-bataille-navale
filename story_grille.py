# story_grille.py
from grille import Grille

def demander_coordonnees():
    """
    Demande deux coordonnées (ligne, colonne), ou 'q' pour quitter.
    Retourne (l, c) ou None.
    """
    s = input("Entrez deux coordonnées (ligne colonne) ou 'q' pour quitter : ").strip()
    if s.lower() == 'q':
        return None

    try:
        l_str, c_str = s.split()
        return int(l_str), int(c_str)
    except:
        print("Entrée invalide. Exemple : 2 5")
        return demander_coordonnees()


def main():
    print("User Story : Test de la grille (tir simple)")

    # 1)Créer une grille simple 5 x 8
    g = Grille(5, 8)

    while True:

        # 2)Afficher la grille
        print(g)

        # 3)Demander coordonnées
        res = demander_coordonnees()
        if res is None:
            print("Fin du test.")
            break

        l, c = res

        # 4)Tirer sur cette case
        result = g.tirer(l, c, "💣")

        # 5)Afficher résultat du tir
        if result == "manqué":
            print(f"Plouf ! ({l},{c}) est dans l'eau 💧\n")

        elif result == "touché":
            print(f"Touché ! ({l},{c}) 💣\n")

        elif result == "coulé":
            print(f"🎉 Bateau coulé à ({l},{c}) !\n")

        elif result == "déjà tiré":
            print("⚠ Vous avez déjà tiré ici.\n")

        else:
            print(f"Résultat inconnu : {result}\n")


if __name__ == "__main__":
    main()

