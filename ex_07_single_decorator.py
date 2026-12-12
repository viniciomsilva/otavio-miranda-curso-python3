# ex_07_single_decorator.py


def _is_str(s):
    if not isinstance(s, str):
        raise TypeError("arg is not a str")


def validate_str(func):
    def wrapper(*args):
        print(f"function {func.__name__} has been decorated")

        for arg in args:
            _is_str(arg)

        return func(*args)

    return wrapper


@validate_str  # syntactic sugar
def revert_str(s):
    return s[::-1]


if __name__ == "__main__":
    print(revert_str("123"))
    print(revert_str(123))
