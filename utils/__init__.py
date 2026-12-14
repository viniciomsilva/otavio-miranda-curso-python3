from .data_path import *
from .decorators import *
from .terminal_cmds import *

_MUTABLE_EMPTY_TYPES = (set, list, dict)


def is_empty(arg):
    if arg is None:
        return True

    if isinstance(arg, str):
        return arg.strip() == ""

    if isinstance(arg, _MUTABLE_EMPTY_TYPES):
        return len(arg) == 0

    return False
