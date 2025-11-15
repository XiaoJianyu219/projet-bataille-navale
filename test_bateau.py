# test_bateau.py
from bateau import Bateau

def test_parametres_par_defaut():
    b = Bateau(2, 3)   # 只给行和列
    assert b.ligne == 2
    assert b.colonne == 3
    assert b.longueur == 1     # 默认长度 1
    assert b.vertical is False # 默认水平
