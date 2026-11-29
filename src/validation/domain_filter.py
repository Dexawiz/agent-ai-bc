SMARTPHONE_CATEGORIES = {
    "inteligentné telefóny",
    "smartfóny",
    "smartphones"
}


def is_smartphone(product: dict) -> bool:
    category = product.get("category")

    if not isinstance(category, str):
        return False

    category = category.strip().casefold()

    return category in SMARTPHONE_CATEGORIES