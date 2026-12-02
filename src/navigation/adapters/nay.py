from playwright.sync_api import Page, TimeoutError
import json
from urllib.parse import urljoin
from bs4 import BeautifulSoup
from playwright.sync_api import Page, TimeoutError


class NayAdapter:

    BASE_URL = "https://www.nay.sk/mobilne-telefony"

    def __init__(self, page: Page):
        self.page = page

    def open(self):
        self.page.goto(
            self.BASE_URL,
            wait_until="domcontentloaded"
        )

        self.handle_cookies()

    def handle_cookies(self):
        try:
            self.page.get_by_role(
                "button",
                name="Iba nevyhnutné cookies"
            ).click(timeout=5000)

        except TimeoutError:
            pass

    def handle_popup(self):
        try:
            self.page.get_by_role(
                "button",
                name="Už nezobrazovať"
            ).click(timeout=5000)

        except TimeoutError:
            pass

    def search(self, query: str):
        search_input = self.page.get_by_role(
            "combobox",
            name="Napíšte, čo chcete hľadať"
        )

        search_input.fill(query)

        self.page.get_by_role(
            "button",
            name="Hľadať",
            exact=True
        ).click()

        self.handle_popup()

    def get_products(self) -> list[dict]:
        product_cards = self.page.locator(".product-box")

        no_results = self.page.get_by_text(
            "nemáme žiadne výsledky",
            exact=False
        )

        # Wait for either products or a no-results message
        product_cards.first.or_(no_results).first.wait_for(
            state="visible",
            timeout=15000
        )

        if no_results.is_visible():
            print("[INFO] No products found")
            return []

        html = self.page.content()
        soup = BeautifulSoup(html, "html.parser")

        products = []
        seen_urls = set()

        for card in soup.select(".product-box"):
            link = card.select_one("a.product-box-link-box")

            if not link or not link.get("href"):
                continue

            url = urljoin(self.BASE_URL, link["href"])

            if url in seen_urls:
                continue

            raw_data = card.get("data-gtm-data-product")

            if not raw_data:
                continue

            try:
                data = json.loads(raw_data)
            except json.JSONDecodeError:
                continue

            description = card.select_one(".item-description")

            product = {
                "id": data.get("item_id"),
                "name": data.get("item_name"),
                "brand": data.get("item_brand"),
                "price": data.get("price"),
                "currency": "EUR",
                "availability": {
                    "online": data.get("item_availability_state"),
                    "stores": data.get("item_availability_store")
                },
                "url": url,
                "description": (
                    description.get_text(" ", strip=True)
                    if description else None
                )
            }

            products.append(product)
            seen_urls.add(url)

        return products

    def get_product_page(self, url: str) -> str:
        self.page.goto(
            url,
            wait_until="domcontentloaded",
            timeout=30000
        )

        return self.page.content()
