# closures.py

from functools import wraps


def clean_usr_input(func):

    @wraps(func)
    def wrapper(*args, **kwargs):
        usr_input = str(func(*args, **kwargs)).strip()

        return " ".join(usr_input.split())

    return wrapper
