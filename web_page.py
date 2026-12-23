import requests
from bs4 import BeautifulSoup
import csv

# Website URL
url = "https://books.toscrape.com/"

# Connect to website
response = requests.get(url)

if response.status_code == 200:

    soup = BeautifulSoup(response.text, "html.parser")

    # Find all books
    books = soup.find_all("article", class_="product_pod")

    # Create CSV file
    with open("books_data.csv", "w", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)

        # Write headings
        writer.writerow(["Book Name", "Price", "Availability"])

        # Extract book details
        for book in books:

            name = book.h3.a["title"]

            price = book.find(
                "p", class_="price_color"
            ).text

            availability = book.find(
                "p", class_="instock availability"
            ).text.strip()

            writer.writerow([name, price, availability])

    print("Book details successfully saved!")
    print("Total books collected:", len(books))
    print("CSV file created: books_data.csv")

else:
    print("Website connection failed!")
