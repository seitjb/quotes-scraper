import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

BASE_URL = "https://quotes.toscrape.com/"
PAGES_TO_SCRAPE = 5  # Сколько страниц собрать (всего на сайте 50)

RATING_MAP = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5,
}


def scrape_books(pages: int) -> list[dict]:
    books = []

    for page in range(1, pages + 1):
        url = f"{BASE_URL}page/{page}/"
        print(f"Парсинг страницы {page}/{pages}: {url}")

        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            response.encoding = "utf-8"
        except requests.RequestException as e:
            print(f"Ошибка при загрузке страницы {page}: {e}")
            continue

        soup = BeautifulSoup(response.text, "html.parser")
        items = soup.find_all("div", class_="quote")
        

        for item in items:
            author = item.find("small", class_="author").text.strip()
            text = item.find("span", class_="text").text.strip()


            tags = item.find_all("a", class_="tag")
            tag = ", ".join([t.text for t in tags])
    
            books.append({
                "author": author,
                "text": text,
                "tags": tag,
            })

        time.sleep(0.5)  # Небольшая пауза, чтобы не нагружать сервер

    return books


def save_to_excel(data: list[dict], filename: str = "books_catalog.xlsx") -> None:
    df = pd.DataFrame(data)
    df.to_excel(filename, index=False)
    print(f"Готово! Сохранено {len(df)} товаров в файл {filename}")


if __name__ == "__main__":
    scraped_data = scrape_books(PAGES_TO_SCRAPE)
    if scraped_data:
        save_to_excel(scraped_data)