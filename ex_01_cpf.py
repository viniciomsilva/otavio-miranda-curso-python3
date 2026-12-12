# ex_01_cpf

import re
from random import randint


def _only_dig(s: str) -> str:
    return "" if not s else re.sub(r"\D", "", s)


def _calc_dig(terms: str) -> int:
    s = sum(int(t) * m for m, t in enumerate(terms[::-1], 2))

    return s * 10 % 11


def _gen_check_dig(terms: str) -> str:
    dig = _calc_dig(terms)

    return "0" if dig > 9 else str(dig)


def validate_cpf(cpf: str) -> bool:
    cpf = _only_dig(cpf)

    if len(cpf) != 11:
        return False

    if (cpf[0] * 11) == cpf:
        return False

    if _gen_check_dig(cpf[:9]) != cpf[-2]:
        return False

    return _gen_check_dig(cpf[:10]) == cpf[-1]


def gen_cpf() -> str:
    terms = "".join(str(randint(0, 9)) for _ in range(9))
    first_dig = _gen_check_dig(terms)
    second_dig = _gen_check_dig(f"{terms}{first_dig}")

    return f"{terms}{first_dig}{second_dig}"


def format_cpf(cpf: str) -> str:
    cpf = _only_dig(cpf)

    if len(cpf) != 11:
        raise ValueError(f"Expected 11 digits, got {len(cpf)}.")

    return f"{cpf[:3]}.{cpf[3:6]}.{cpf[6:9]}-{cpf[9:]}"


if __name__ == "__main__":
    examples = (
        "123.456.789-12",
        "111.111.111-11",
        "176.888.470-53",
        format_cpf(gen_cpf()),
        format_cpf(gen_cpf()),
    )

    for cpf in examples:
        is_valid = "valid" if validate_cpf(cpf) else "invalid"

        print(f"CPF {cpf} is {is_valid}")
