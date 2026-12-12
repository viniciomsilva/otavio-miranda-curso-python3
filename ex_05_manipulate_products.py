# ex_05_manipulate_products

# Aumente os preços dos produtos a seguir em 10%.
# Gere novos produtos por deep copy.

# Ordene os produtos pela descrição em ordem decrescente.
# Gere uma cópia profunda (deep copy) dos produtos ordenados.

# Ordene os produtos pelo preço em ordem crescente.
# Gere uma cópia profunda (deep copy) desses produtos ordenados.


def apply_increase(price, percent=10):
    return round(price * (1 + percent / 100), 2)


def sort_by(iterable, dict_key, reverse=False):
    return sorted(iterable, key=lambda it: it[dict_key], reverse=reverse)


def implement_price_increase(products):
    return [{**p, "price": apply_increase(p["price"])} for p in products]


def sort_by_description(products):
    return sort_by(products, "description", reverse=True)


def sort_by_price(products):
    return sort_by(products, "price")


if __name__ == "__main__":
    products = [
        {"description": "produto 5", "price": 10.0},
        {"description": "produto 1", "price": 22.32},
        {"description": "produto 3", "price": 10.11},
        {"description": "produto 2", "price": 105.87},
        {"description": "produto 4", "price": 69.9},
    ]

    products_with_new_prices = implement_price_increase(products)
    products_sorted_by_description = sort_by_description(products)
    products_sorted_by_price = sort_by_price(products)



    print("\n", id(products))
    print(*products, sep="\n")

    print("\n", id(products_with_new_prices))
    print(*products_with_new_prices, sep="\n")

    print("\n", id(products_sorted_by_description))
    print(*products_sorted_by_description, sep="\n")

    print("\n", id(products_sorted_by_price))
    print(*products_sorted_by_price, sep="\n")
