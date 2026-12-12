# ex_03_gen_function


def create_generator(limit=0, start=0):
    while True:
        if start >= limit:
            return

        yield start

        start += 1


def print_gen(g) -> None:
    print(f"{g=}")

    for n in g:
        print(n, end=" ")

    print("\n")


if __name__ == "__main__":
    gen1 = create_generator()
    gen2 = create_generator(10)
    gen3 = create_generator(100, start=10)

    print_gen(gen1)
    print_gen(gen2)
    print_gen(gen3)
