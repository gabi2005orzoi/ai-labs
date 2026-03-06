"""
    Determina valoarea din sir care se repeeta de doua ori
    :param v: sir de numere intregi
    :return: valoarea care se repeta de doua ori

    n-lungimea sirului
    complexitate timp: O(n)
    complexitate spatiu: O(1)
"""
def pb5(v):
    n = len(v)
    sg = (n-1)*n // 2
    sr = sum(v)
    return sr-sg

def test_pb5():
    teste = [
        ([1, 2, 3, 4, 2], 2),
        ([1, 1], 1),
        ([1, 2, 3, 3], 3)
    ]

    for i, (v, expected) in enumerate(teste):
        rezultat = pb5(v)
        assert rezultat == expected, f"Test {i + 1} esuat: asteptat {expected}, primit {rezultat}"
        print(f"Test {i + 1} trecut!")

if __name__ == '__main__':
    test_pb5()
    v = list(map(int, input("Vector: ").split()))
    print("Duplicat:", pb5(v))