# main.py
import random
from grille import Grille
from bateau import PorteAvion, Croiseur, Torpilleur, SousMarin


def placer_bateaux_aleatoires(n_lignes: int, n_colonnes: int):
    """
    在给定大小的棋盘上随机生成 4 条互不重叠的船（每种类型各一条）。
    这里只返回船的列表，不在棋盘上显示出来（玩家看不到位置）。
    """
    bateaux = []
    types = [PorteAvion, Croiseur, Torpilleur, SousMarin]

    for BateauType in types:
        place = False
        while not place:
            vertical = random.choice([True, False])

            # 临时创建一个船来获取长度
            dummy = BateauType(1, 1, vertical=vertical)
            L = dummy.longueur

            # 随机一个起点，使整条船都不会出界
            if vertical:
                ligne = random.randint(1, n_lignes - L + 1)
                colonne = random.randint(1, n_colonnes)
            else:
                ligne = random.randint(1, n_lignes)
                colonne = random.randint(1, n_colonnes - L + 1)

            b = BateauType(ligne, colonne, vertical=vertical)
            nouvelles_pos = set(b.positions)

            # 检查是否与已放的船重叠
            chevauche = any(nouvelles_pos & set(autre.positions) for autre in bateaux)

            if not chevauche:
                bateaux.append(b)
                place = True

    return bateaux


def jouer_partie():
    n_lignes, n_colonnes = 8, 10

    # 玩家看到的网格：只记录射击结果（'~', 'x', '💣'，以及沉没后显示的船符号）
    grille_tirs = Grille(n_lignes, n_colonnes)

    # 生成 4 条互不重叠的船（不在 grille_tirs 上显示，只存在于列表中）
    bateaux = placer_bateaux_aleatoires(n_lignes, n_colonnes)

    coups = 0

    print("Bienvenue dans la bataille navale !")
    print("Entrez des coordonnées 'ligne colonne', par exemple: 3 5")
    print("Tapez 'q' pour quitter.\n")

    while True:
        print(grille_tirs)

        # 所有船都沉了 → 游戏结束
        if all(b.coule(grille_tirs) for b in bateaux):
            print(f"\nBravo ! Tous les bateaux sont coulés en {coups} coups.")
            break

        saisie = input("Votre tir (ligne colonne) : ").strip()
        if saisie.lower() in ("q", "quit", "exit"):
            print("Partie interrompue.")
            break

        try:
            ligne_str, col_str = saisie.split()
            ligne = int(ligne_str)
            colonne = int(col_str)
        except ValueError:
            print("Format invalide, veuillez entrer deux entiers, ex: 3 5.\n")
            continue

        if not (1 <= ligne <= n_lignes and 1 <= colonne <= n_colonnes):
            print("Coordonnées hors de la grille.\n")
            continue

        # 判断是否已经在这个格子射过
        deja = grille_tirs.matrice[grille_tirs.index(ligne, colonne)] != grille_tirs.vide
        if deja:
            print("Vous avez déjà tiré sur cette case.\n")
            continue

        # 到这里才算是一次有效射击
        coups += 1

        # 检查是否命中某条船
        bateau_touche = None
        for b in bateaux:
            if (ligne, colonne) in b.positions:
                bateau_touche = b
                break

        if bateau_touche is not None:
            # 命中：在该格子标记 '💣'
            grille_tirs.tirer(ligne, colonne, "💣")
            print("Touché !")

            # 检查是否击沉
            if bateau_touche.coule(grille_tirs):
                print(f"{bateau_touche.__class__.__name__} coulé !")
                # 把整条船用自己的符号显示出来
                for (l, c) in bateau_touche.positions:
                    idx = grille_tirs.index(l, c)
                    grille_tirs.matrice[idx] = bateau_touche.marque
        else:
            # 未命中：记为 'x'
            grille_tirs.tirer(ligne, colonne, "x")
            print("À l'eau...\n")


if __name__ == "__main__":
    jouer_partie()
