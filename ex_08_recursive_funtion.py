# ex_08_recursive_function


def factorial(n):
    return 1 if n <= 1 else n * factorial(n - 1)


if __name__ == "__main__":
    numbers = 1, 2, 5, 8, 13, 25

    for n in numbers:
        print(f"{n}! = {factorial(n)}")
