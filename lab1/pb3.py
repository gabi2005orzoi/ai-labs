"""
    Determina produsul scalar a doi vectori
    :param v1: primul vector
    :param v2: al doilea vector
    :return: produsul scalar

    n-lungimea vectorului
    complexitate timp: O(n)
    complexitate spatiu: O(1)
"""
def pb3(v1, v2):
    rez = 0
    for i in range(len(v1)):
        rez += v1[i] * v2[i]
    return rez

def test_pb3():
    teste = [
        ([1, 0, 2], [1, 2, 0], 1),
        ([1, 2, 3], [4, 5, 6], 32),
        ([0, 0], [1, 1], 0),
        ([1, 1], [1, 1], 2),
        ([2, -1], [3, 4], 2)
    ]
    for i, (v1, v2, expected) in enumerate(teste):
        assert pb3(v1, v2) == expected
        print(f"Test {i+1} trecut!")

if __name__ == "__main__":
    test_pb3()
    v1 = list(map(int, input("Vector 1: ").split()))
    v2 = list(map(int, input("Vector 2: ").split()))
    print("Produs scalar:", pb3(v1, v2))