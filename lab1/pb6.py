"""
    Determina elementul majorant
    :param v: sirul de numere intregi
    :return: elementul majorant

    n - lungimea sirului
    complexitate timp: O(n * log(k))
    complexitate spatiu: O(1)
"""
def rezolva_pb6(v):
    v.sort()
    c = 1
    if len(v) == 1:
        return v[0]
    for i in range(len(v) - 1):
        if v[i] == v[i + 1]:
            c += 1
        else:
            c = 1
        if c > len(v) / 2:
            return v[i]
    return None

def test_pb6():
    teste = [
        ([2, 8, 7, 2, 2, 5, 2, 3, 1, 2, 2], 2),
        ([1, 1, 1, 2], 1),
        ([3, 3, 3], 3),
        ([5, 5, 2, 5, 1], 5),
        ([1, 2, 2], 2)
    ]
    for i, (v, expected) in enumerate(teste):
        assert rezolva_pb6(v) == expected
        print(f"Test {i+1} trecut!")

if __name__ == '__main__':
    test_pb6()
    v = list(map(int, input("Vector: ").split()))
    print("Element majoritar:", rezolva_pb6(v))