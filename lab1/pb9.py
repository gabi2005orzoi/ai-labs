"""
    Determina suma elementelor dintr-o submatrice
    :param matrice: matricea
    :param coord: coordonatele punctelor dupa care se determina submatricea
    :return: suma elementelor din submatrice

    n - (x2-x1) * (y2-y1)
    complexitate timp: O(n)
    complexitate spatiu: O(1)
"""
def pb9(matrice, coord):
    x1, y1, x2, y2 = coord
    s = 0
    for i in range(x1, x2 + 1):
        for j in range(y1, y2 + 1):
            s += matrice[i][j]
    return s

def test_pb9():
    m = [[0, 2, 5, 4, 1], [4, 8, 2, 3, 7], [6, 3, 4, 6, 2], [7, 3, 1, 8, 3], [1, 5, 7, 9, 4]]
    teste = [
        (m, [1, 1, 3, 3], 38),
        (m, [2, 2, 4, 4], 44),
        (m, [0, 0, 0, 0], 0),
        (m, [0, 0, 1, 1], 14),
        (m, [4, 4, 4, 4], 4)
    ]
    for i, (mat, coord, expected) in enumerate(teste):
        assert pb9(mat, coord) == expected
        print(f"Test {i+1} trecut!")

if __name__ == "__main__":
    test_pb9()
    print("Folosim matricea din exemplu. Introduceti x1 y1 x2 y2:")
    c = list(map(int, input().split()))
    m = [[0, 2, 5, 4, 1], [4, 8, 2, 3, 7], [6, 3, 4, 6, 2], [7, 3, 1, 8, 3], [1, 5, 7, 9, 4]]
    print("Suma:", pb9(m, c))