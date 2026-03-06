"""
    Determina linia cu cele mai multe valori de 1
    :param matrice: matricea
    :return: indexul liniei pe care se afla 

    n - numarul de linii
    m - numarul de coloane
    complexitate timp: O(n + m)
    complexitate spatiu: O(1)
"""
def pb10(matrice):
    n = len(matrice)
    if n == 0:
        return -1
    m = len(matrice[0])
    cautat = 0
    j = m - 1
    for i in range(n):
        while j >= 0 and matrice[i][j] == 1:
            j -= 1
            cautat = i
    return cautat

def test_pb10():
    teste = [
        ([[0,0,1], [0,1,1], [0,0,0]], 1),
        ([[0,0,0,1,1], [0,1,1,1,1], [0,0,1,1,1]], 1),
        ([[1,1], [0,0]], 0),
        ([[0,0], [1,1]], 1),
        ([[0,1], [0,1]], 0)
    ]
    for i, (mat, expected) in enumerate(teste):
        assert pb10(mat) == expected
        print(f"Test {i+1} trecut!")

if __name__ == "__main__":
    test_pb10()
    print("Randul cu cei mai multi de 1 este calculat prin teste.")