# ex_closures.py

# Crie funções que duplicam, triplicam e quadruplicam o número
# recebido como parâmetro.


def gen_multiplier(multiplier: int):

    def multiply(n: int) -> int:
        return n * multiplier

    return multiply


double = gen_multiplier(2)
triple = gen_multiplier(3)
quadruple = gen_multiplier(4)


if __name__ == "__main__":
    numbers = 1, 2, 3, 4, 5, 6, 7, 8, 9

    print("Duplicando:", *numbers)

    for n in numbers:
        print(double(n), end=" ")

    print("\n\nTriplicando:", *numbers)

    for n in numbers:
        print(triple(n), end=" ")

    print("\n\nQuadruplicando:", *numbers)

    for n in numbers:
        print(quadruple(n), end=" ")

    print()
