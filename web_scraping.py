
import requests
import pandas as pd
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import time

BASE_URL = "https://books.toscrape.com/catalogue/"
START_URL = "https://books.toscrape.com/catalogue/page-1.html"

rating_map = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}

headers = {
    "User-Agent": "Mozilla/5.0"
}

all_books = []
page = 1

print("Starting Web Scraping...\n")

while True:
    url = urljoin(BASE_URL, f"page-{page}.html")

    response = requests.get(url, headers=headers, timeout=20)

    if response.status_code != 200:
        break

    soup = BeautifulSoup(response.text, "html.parser")
    books = soup.select("article.product_pod")

    if not books:
        break

    for book in books:
        title = book.h3.a["title"]
        price = book.select_one(".price_color").text.strip()
        availability = book.select_one(".availability").text.strip()
        rating_class = book.select_one("p.star-rating")["class"][1]
        rating = rating_map.get(rating_class, 0)

        product_url = urljoin(
            url, book.h3.a["href"]
        )

        all_books.append({
            "Title": title,
            "Price": price,
            "Rating": rating,
            "Availability": availability,
            "Product_URL": product_url
        })

    print(f"Page {page} scraped successfully")
    page += 1
    time.sleep(0.2)

df = pd.DataFrame(all_books)

df.to_csv("scraped_books.csv", index=False)

print("\nScraping Completed!")
print("Total Books:", len(df))
print(df.head(10).to_string(index=False))
print("\nCSV file saved successfully!")
