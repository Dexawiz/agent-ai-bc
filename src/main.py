
from datetime import datetime
from time import perf_counter

from playwright.sync_api import sync_playwright
from pydantic import ValidationError

from src.navigation.adapters.nay import NayAdapter
from src.extraction.structured import extract_product
from src.models.product import Product
from src.validation.domain_filter import is_smartphone
from src.storage.experiment import (
    create_experiment_directory,
    save_json
)


def main():
    results = []
    skipped = 0
    failed = 0

    query = input("Enter product search query: ").strip()

    if not query:
        print("Search query cannot be empty")
        return

    started_at = datetime.now().astimezone()
    start_time = perf_counter()

    experiment_dir = create_experiment_directory(query)
    raw_dir = experiment_dir / "raw"

    print(f"Experiment directory: {experiment_dir}")

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)

        try:
            page = browser.new_page()
            adapter = NayAdapter(page)

            adapter.open()
            adapter.search(query)

            candidates = adapter.get_products()

            print(f"Found {len(candidates)} products")

            for index, candidate in enumerate(candidates, 1):
                print(
                    f"[{index}/{len(candidates)}] "
                    f"{candidate['name']}"
                )

                try:
                    html = adapter.get_product_page(candidate["url"])
                    product = extract_product(html)

                    if product is None:
                        print("Product JSON-LD not found")
                        failed += 1
                        continue

                    if product["id"] != candidate["id"]:
                        print("Product ID mismatch")
                        failed += 1
                        continue

                    if not is_smartphone(product):
                        print(
                            "[SKIPPED] Unsupported product category: "
                            f"{product.get('category')}"
                        )
                        skipped += 1
                        continue

                    product["listing_availability"] = candidate.get(
                        "availability"
                    )

                    validated_product = Product.model_validate(product)

                    serialized_product = validated_product.model_dump(
                        mode="json"
                    )

                    html_path = (
                        raw_dir / f"product_{len(results) + 1}.html"
                    )

                    html_path.write_text(html, encoding="utf-8")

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

            output = experiment_dir / "products.json"

            save_json(output, results)

            metadata = {
                "query": query,
                "store": "NAY.sk",
                "started_at": started_at.isoformat(),
                "finished_at": datetime.now().astimezone().isoformat(),
                "duration_seconds": round(
                    perf_counter() - start_time, 2
                ),
                "discovered_products": len(candidates),
                "extracted_smartphones": len(results),
                "skipped_non_smartphones": skipped,
                "failed_extractions": failed
            }

            save_json(
                experiment_dir / "metadata.json",
                metadata
            )

            print("\nExtraction summary:")
            print(f"Discovered products: {len(candidates)}")
            print(f"Extracted smartphones: {len(results)}")
            print(f"Skipped non-smartphones: {skipped}")
            print(f"Failed extractions: {failed}")
            print(f"Results saved to: {output}")

        finally:
            browser.close()


if __name__ == "__main__":
    main()
