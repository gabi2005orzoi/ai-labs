"""
    Determina al k-lea cel mai mare element al unui sir
    :param v: sirul de elemente
    :param k: a cata cea mai mare valoare se cauta
    :return: valoarea a celui de-al k-lea cel mai mare element

    n - lungimea sirului
    complexitate timp: O(n * log(n))
    complexitate spatiu: O(1)
"""
def pb7(v, k):
    v.sort(reverse=True)
    return v[k - 1]

def test_pb7():
    teste = [
        ([7, 4, 6, 3, 9, 1], 2, 7),
        ([1, 2, 3, 4, 5], 1, 5),
        ([1, 2, 3, 4, 5], 5, 1),
        ([10, 20, 30], 2, 20),
        ([5, 5, 5], 2, 5)
    ]
    for i, (v, k, expected) in enumerate(teste):
        assert pb7(v, k) == expected
        print(f"Test {i+1} trecut!")

if __name__ == "__main__":
    test_pb7()
    v = list(map(int, input("Vector: ").split()))
    k = int(input("k: "))
    print(f"Al {k}-lea element:", pb7(v, k))