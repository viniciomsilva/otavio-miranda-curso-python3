# terminal

import os
import subprocess

_CLEAN_CMD = "clear" if os.name == "posix" else "cls"


def clean_terminal():
    subprocess.call(_CLEAN_CMD)  # os.system is deprecated
