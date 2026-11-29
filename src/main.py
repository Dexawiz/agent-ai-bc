
import json
from pathlib import Path

from playwright.sync_api import sync_playwright
from pydantic import ValidationError

from src.navigation.adapters.nay import NayAdapter
from src.extraction.structured import extract_product
from src.models.product import Product
from src.validation.domain_filter import is_smartphone
from playwright.sync_api import sync_playwright, Error

def main():
    results = []
    skipped = 0
    failed = 0

    query = input("Enter product search query: ").strip()

    if not query:
        print("Search query cannot be empty")
        return

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(
            headless=False
        )

        try:
            page = browser.new_page()
            adapter = NayAdapter(page)

            adapter.open()
            adapter.search(query)

            candidates = adapter.get_products()

            print(f"Found {len(candidates)} products")

            raw_dir = Path("data/raw")
            raw_dir.mkdir(parents=True, exist_ok=True)

            # Remove HTML files from the previous search
            for file in raw_dir.glob("product_*.html"):
                file.unlink()

            for index, candidate in enumerate(candidates, 1):

                print(
                    f"[{index}/{len(candidates)}] "
                    f"{candidate['name']}"
                )

                try:
                    # Acquire product page
                    html = adapter.get_product_page(
                        candidate["url"]
                    )

                    # Extract structured product data
                    product = extract_product(html)

                    if product is None:
                        print("Product JSON-LD not found")
                        failed += 1
                        continue

                    # Verify product identity
                    if product["id"] != candidate["id"]:
                        print("Product ID mismatch")
                        failed += 1
                        continue

                    # Filter unsupported product categories
                    if not is_smartphone(product):
                        print(
                            f"[SKIPPED] Unsupported product category: "
                            f"{product.get('category')}"
                        )
                        skipped += 1
                        continue

                    # Preserve listing-level availability
                    product["listing_availability"] = (
                        candidate.get("availability")
                    )

                    # Validate product data
                    validated_product = Product.model_validate(
                        product
                    )

                    serialized_product = (
                        validated_product.model_dump(mode="json")
                    )

                    # Save HTML only for validated smartphones
                    html_path = (
                        raw_dir /
                        f"product_{len(results) + 1}.html"
                    )

                    html_path.write_text(
                        html,
                        encoding="utf-8"
                    )

                    # Add successfully processed product
                    results.append(serialized_product)

                    print(
                        f"Extracted "
                        f"{len(validated_product.specifications)} "
                        f"specifications"
                    )

                except ValidationError as error:
                    failed += 1
                    print(f"Validation failed: {error}")

                except Exception as error:
                    failed += 1
                    print(f"Extraction failed: {error}")

            # Save extracted products
            output = Path("data/products.json")

            output.write_text(
                json.dumps(
                    results,
                    ensure_ascii=False,
                    indent=4
                ),
                encoding="utf-8"
            )

            # Print extraction statistics
            print("\nExtraction summary:")
            print(f"Discovered products: {len(candidates)}")
            print(f"Extracted smartphones: {len(results)}")
            print(f"Skipped non-smartphones: {skipped}")
            print(f"Failed extractions: {failed}")
            print(f"Results saved to: {output}")

        except Error as error:
            print(f"[ERROR] Playwright error: {error}")

        finally:
            browser.close()


if __name__ == "__main__":
    main()
