import requests
from bs4 import BeautifulSoup
import json
import time, random

BASE_URL = "https://www.ebay.com/b/Apple-Laptops/111422/bn_320025"
HEADERS = {
    "Accept-Language": "en-US,en;q=0.9",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Referer": "https://www.ebay.com/",
    "DNT": "1",
    "Connection": "keep-alive",
}


def parse_page(html):
    soup = BeautifulSoup(html, "lxml")
    items = []

    for card in soup.select("div.brwrvr__item-card__body"):
        title_elem = card.select_one(".textual-display.bsig__title__text")
        price_elem = card.select_one(".textual-display.bsig__price.bsig__price--displayprice")
        was_elem = card.select_one(".textual-display.bsig__generic.bsig__previousPrice.strikethrough")
        sold_elem = card.select_one(".textual-display.negative")

        item = {
            "title": title_elem.get_text(strip=True) if title_elem else None,
            "current_price": price_elem.get_text(strip=True) if price_elem else None,
            "was_price": was_elem.get_text(strip=True) if was_elem else None,
            "sold": sold_elem.get_text(strip=True) if sold_elem else None,
        }
        if item["title"]:
            items.append(item)

    return items

def scrape(pages=2):
    all_items = []
    for p in range(1, pages+1):
        url = f"{BASE_URL}?_pgn={p}"
        r = requests.get(url, headers=HEADERS)
        r.raise_for_status()
        all_items.extend(parse_page(r.text))
        time.sleep(random.uniform(1,3))
    return all_items

if __name__ == "__main__":
    data = scrape(pages=2)
    with open("ebay_data.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"Собрано {len(data)} товаров → ebay_data.json")
