"""
    Determina cuvintele dintr-un text care apar o singura data
    :param text: sirul de cuvinte
    :return: acele cuvinte care apar o singura data

    n-numarul de cuvinte
    complexitate timp: O(n)
    complexitate spatiu: O(n)
"""
def pb4(text):
    d = {}
    cuvinte = text.split()
    for c in cuvinte:
        d[c] = d.get(c, 0) + 1
    return [c for c in d if d[c] == 1]

def test_pb4():
    teste = [
        ("ana are ana are mere", ["mere"]),
        ("a b a c", ["b", "c"]),
        ("mere pere mere", ["pere"]),
        ("unu doi trei", ["unu", "doi", "trei"]),
        ("x x y y", [])
    ]
    for i, (input_val, expected) in enumerate(teste):
        assert sorted(pb4(input_val)) == sorted(expected)
        print(f"Test {i+1} trecut!")

if __name__ == "__main__":
    test_pb4()
    text = input("Text: ")
    print("Cuvinte unice:", pb4(text))