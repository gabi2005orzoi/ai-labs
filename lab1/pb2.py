import math

"""
    Determina distanta Euclidiana intre doua puncte in spatiu
    :param p1: primul punct
    :param p2: al doilea punct
    :return: distanta Euclidiana intre cele doua puncte

    complexitate timp: O(1)
    complexitate spatiu: O(1)
"""
def pb2(p1, p2):
    return math.sqrt((p1[0] - p2[0]) ** 2 + (p1[1] - p2[1]) ** 2)

def test_pb2():
    teste = [
        ([1, 5], [4, 1], 5.0),
        ([0, 0], [3, 4], 5.0),
        ([1, 1], [1, 1], 0.0),
        ([1, 1], [4, 5], 5.0),
        ([-1, -1], [2, 3], 5.0)
    ]
    for i, (p1, p2, expected) in enumerate(teste):
        assert math.isclose(pb2(p1, p2), expected)
        print(f"Test {i+1} trecut!")

if __name__ == '__main__':
    test_pb2()
    x1, y1 = map(float, input("Punct 1 (x y): ").split())
    x2, y2 = map(float, input("Punct 2 (x y): ").split())
    print("Distanța:", pb2([x1, y1], [x2, y2]))