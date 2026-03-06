"""
    Determina ultimul cuvant dintr-un sir din punct de vedere lexicografic
    :param text: sirul de cuvinte
    :return: ultimul cuvant din punct de vedere lexicografic

    n-numarul de cuvinte
    complexitate timp: O(n)
    complexitate spatiu: O(1)
"""
def pb1(text):
    cuvinte = text.split()
    if not cuvinte:
        return ""
    rez = cuvinte[0]
    for c in cuvinte:
        if c > rez:
            rez = c
    return rez

def test_pb1():
    teste = [
        ("Ana are mere rosii si galbene", "si"),
        ("mere pere prune", "prune"),
        ("a b c d", "d"),
        ("python este un limbaj", "un"),
        ("unu doi trei", "unu")
    ]
    for i, (input_val, expected) in enumerate(teste):
        assert pb1(input_val) == expected
        print(f"Test {i+1} trecut!")

if __name__ == "__main__":
    test_pb1()
    user_input = input("Introduceti textul: ")
    print("Rezultat:", pb1(user_input))