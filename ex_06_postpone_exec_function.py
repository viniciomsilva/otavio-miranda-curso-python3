# ex_06_postpone_exec_function


def sum_two_numbers(x, y):
    return x + y


def mul_two_numbers(x, y):
    return x * y


def create_postpone_function(function, *args):
    def wrapper(*wrapper_args):
        return function(*args, *wrapper_args)

    return wrapper


if __name__ == "__main__":
    sum_with_five = create_postpone_function(sum_two_numbers, 5)
    mul_by_teen = create_postpone_function(mul_two_numbers, 10)

    print(sum_with_five(10))  # -> 15
    print(mul_by_teen(2))  # -> 20
