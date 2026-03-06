"""
    Determina toate numerele in reprezentare binara de la 1 pana la un anumit numar
    :param n: numarul pana la care se gasesc valorile binare
    :return: valoarea in binar a fiecarui numar de la 1 la n

    n - numarul de elemente din lista
    complexitate timp: O(n)
    complexitate spatiu: O(1)
"""


def binary(n):
    if n == 0:
        return 0
    rep = ""
    while n>0:
        rep  = str(n%2) + rep
        n = n//2
    return rep

def pb8(n):
    return [binary(i) for i in range(1, n + 1)]

def test_pb8():
    teste = [
        (3, ["1", "10", "11"]),
        (1, ["1"]),
        (4, ["1", "10", "11", "100"]),
        (5, ["1", "10", "11", "100", "101"]),
        (2, ["1", "10"])
    ]
    for i, (n, expected) in enumerate(teste):
        assert pb8(n) == expected
        print(f"Test {i+1} trecut!")

if __name__ == "__main__":
    test_pb8()
    n = int(input("n: "))
    print("Numere binate:", pb8(n))