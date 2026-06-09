import requests
import re
import csv
from bs4 import BeautifulSoup

# collect book detail
def collect_data():

    url = "https://books.toscrape.com/"

    response = requests.get(url)

    soup = BeautifulSoup(
        response.text,
        "html.parser"
    )

    books = []

    for item in soup.select("article.product_pod"):

        title = item.h3.a["title"]

        price = item.select_one(
            ".price_color"
        ).text

        # print(repr(price))
        # remove currency symbol
        price = float(
            re.sub(r"[^\d.]", "", price)
        )

        rating = item.select_one(
            "p.star-rating"
        )["class"][1]

        books.append({
            "title": title,
            "price": price,
            "rating": rating
        })

    return books

#create csv for all books
def export_csv(books):

    with open(
        "output/books.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=[
                "title",
                "price",
                "rating"
            ]
        )

        writer.writeheader()

        writer.writerows(books)