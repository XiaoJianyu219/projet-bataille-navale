# story_bateau.py
from bateau import Bateau

def chevauchent(b1, b2):
    """Retourne True si les bateaux se chevauchent."""
    return bool(set(b1.positions) & set(b2.positions))

print("=== Cas 1 : chevauchement ===")
b1 = Bateau(2, 3, longueur=3)
b2 = Bateau(2, 4, longueur=2)
print("b1 positions:", b1.positions)
print("b2 positions:", b2.positions)
print("Chevauchent ?", chevauchent(b1, b2))  # True

print("\n=== Cas 2 : pas de chevauchement ===")
b3 = Bateau(1, 1, longueur=3)
b4 = Bateau(3, 1, longueur=3, vertical=True)
print("b3 positions:", b3.positions)
print("b4 positions:", b4.positions)
print("Chevauchent ?", chevauchent(b3, b4))  # False
