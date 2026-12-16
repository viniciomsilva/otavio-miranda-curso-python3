# ex_10_class_in_json

# Exercício - Salve sua classe em JSON
# Salve os dados da sua classe em JSON
# e depois crie novamente as instâncias
# da classe com os dados salvos
# Faça em arquivos separados.

from utils import read_json_file, write_json_file

_PRODUCTS_FILENAME = "ex_10_products.json"


class Product:
    def __init__(self, description, brand, tax_unit, price):
        self.description = description.upper()
        self.brand = brand.upper()
        self.tax_unit = tax_unit.upper()
        self.price = round(price, 2)


def _load_products():
    data = read_json_file(_PRODUCTS_FILENAME)

    return [Product(**dt) for dt in data] if data else []


def _gen_test_products():
    return [
        Product("cad 12m", "tilibra", "un", 34.75),
        Product("caneta esferográfica", "bic", "un", 1.6),
        Product("lapiseira 0.7", "pentel", "un", 29.8),
        Product("grafite 2b 0.7 24un", "pentel", "cx", 15.9),
        Product("borracha", "pentel", "un", 9.25),
    ]


def _salve_products(products):
    p_dicts = [vars(p) for p in products]

    write_json_file(p_dicts, _PRODUCTS_FILENAME)


if __name__ == "__main__":
    products = _load_products()

    # if not products:
    #     products = _gen_test_products()

    for p in products:
        complete_description = f"{p.description} {p.brand}"

        print(f"> {complete_description:30} | R$ {p.price:>6.2f}/{p.tax_unit}")

    # Make the necessary changes to the products

    # _salve_products(products)
