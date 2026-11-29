import re
import json

from bs4 import BeautifulSoup



def parse_json_ld(raw: str) -> dict | list | None:
    try:
        return json.loads(raw)

    except json.JSONDecodeError as error:

        # Handle missing price value
        if (
            error.msg == "Expecting value"
            and re.search(
                r'"price"\s*:\s*$',
                raw[:error.pos]
            )
            and raw[error.pos:error.pos + 1] == ","
        ):
            repaired = (
                raw[:error.pos]
                + "null"
                + raw[error.pos:]
            )

            try:
                data = json.loads(repaired)

                print(
                    "[WARNING] JSON-LD repaired: "
                    "missing price replaced with null"
                )

                return data

            except json.JSONDecodeError:
                pass

        print(f"[WARNING] Invalid JSON-LD: {error}")

        return None


def extract_json_ld(html: str) -> list:
    soup = BeautifulSoup(html, "html.parser")

    scripts = soup.find_all(
        "script",
        type="application/ld+json"
    )

    results = []

    for script in scripts:
        raw = script.get_text().strip()

        if not raw:
            continue

        data = parse_json_ld(raw)

        if data is not None:
            results.append(data)

    return results



def find_product(data) -> dict | None:
    if isinstance(data, list):
        for item in data:
            product = find_product(item)

            if product:
                return product

    elif isinstance(data, dict):
        if data.get("@type") == "Product":
            return data

        if "@graph" in data:
            return find_product(data["@graph"])

    return None


def extract_product(html: str) -> dict | None:
    structured_data = extract_json_ld(html)

    product = find_product(structured_data)

    if not product:
        return None

    offers = product.get("offers", {})
    brand = product.get("brand", {})

    specifications = {}

    for prop in product.get("additionalProperty", []):
        name = prop.get("name")
        value = prop.get("value")

        if name and value is not None:
            specifications[name.strip()] = str(value).strip()

    price = offers.get("salePrice")

    if price is None:
        price = offers.get("price")

    return {
        "id": product.get("sku"),
        "gtin": product.get("gtin"),
        "name": product.get("name"),
        "brand": brand.get("name"),
        "category": product.get("category"),
        "url": product.get("@id"),
        "price": price,
        "currency": offers.get("priceCurrency"),
        "availability": offers.get("availability"),
        "condition": offers.get("itemCondition"),
        "description": product.get("description"),
        "specifications": specifications
    }
