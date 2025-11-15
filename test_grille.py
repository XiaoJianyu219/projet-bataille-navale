# test_grille.py
import pytest
from grille import Grille
from bateau import Bateau

def test_init():
    g = Grille(3, 4)
    assert len(g.matrice) == 12  # 一维长度 = 3*4
    assert g.n_colonnes == 4
    assert all(cell == g.vide for cell in g.matrice)


def test_tirer_marks_miss():
    g = Grille(5, 8)
    res = g.tirer(1, 1)
    assert res == "miss"
    assert g.matrice[0][0] == 'x'  # 被标为打空

def test_afficher_str_not_empty():
    g = Grille(2, 3)
    s = str(g)

    # 应至少包含两行
    lignes = s.split("\n")
    assert len(lignes) == 2

    # 每行应有 3 个字符
    assert all(len(ligne) == 3 for ligne in lignes)

    # 字符必须是 '.'（初始为空）
    assert set(s.replace("\n", "")) == {"."}

def test_ajoute_ok():
    g = Grille(2, 3)
    b = Bateau(1, 1, longueur=2)
    g.ajoute(b)
    assert g.matrice == ["⛵", "⛵", ".", ".", ".", "."]

def test_ajoute_out_of_bounds():
    g = Grille(2, 3)
    b = Bateau(2, 3, longueur=3)  # 超出范围
    old = g.matrice.copy()
    g.ajoute(b)
    assert g.matrice == old  # 不改变

