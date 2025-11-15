# story_grille.py
from grille import Grille

def demander_coordonnees():
    """
    提示用户输入两个坐标（1-based）。支持输入 q 退出。
    返回 (x, y) 或 None（表示退出）。
    """
    s = input("Entrez deux coordonnées (x y) ou 'q' pour quitter: ").strip()
    if s.lower() == 'q':
        return None
    try:
        x_str, y_str = s.split()
        x, y = int(x_str), int(y_str)
        return (x, y)
    except Exception:
        print("Entrée invalide. Exemple: 2 5  或  q")
        return demander_coordonnees()

def main():
    print("User Story: 'Plouf dans l'eau'  —— gérer les tirs de l'adversaire")
    # 1) 创建 5x8 网格
    g = Grille(5, 8)

    while True:
        # 2) 显示网格
        g.afficher()

        # 3) 询问坐标
        res = demander_coordonnees()
        if res is None:
            print("Au revoir 👋")
            break
        x, y = res

        try:
            # 4) 对该点开火（本阶段一律 miss）
            result = g.tirer(x, y)
            if result == "miss":
                print(f"Plouf ! ({x}, {y}) est dans l'eau 💧")
            else:
                print(f"Touché ! ({x}, {y})")
            # 5) 回到步骤 2（循环继续）
        except ValueError as e:
            print(f"Erreur: {e}")

if __name__ == "__main__":
    main()
