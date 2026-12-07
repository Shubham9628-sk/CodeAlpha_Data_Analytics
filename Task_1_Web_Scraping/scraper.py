
import requests
import pandas as pd
from bs4 import BeautifulSoup
from urllib.parse import urljoin

# Website URL
next_url = "https://books.toscrape.com/"

# Store all books
all_books = []

# Convert rating words into numbers
rating_map = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}

# Request headers
headers = {
    "User-Agent": "Mozilla/5.0"
}

# Scrape all pages
while next_url:

    print("Scraping:", next_url)

    response = requests.get(
        next_url,
        headers=headers,
        timeout=15
    )

    response.raise_for_status()

    soup = BeautifulSoup(
        response.text,
        "html.parser"
    )

    books = soup.find_all(
        "article",
        class_="product_pod"
    )

    for book in books:

        # Book title
        title = book.h3.a["title"]

        # Book price
        price = book.find(
            "p",
            class_="price_color"
        ).get_text(strip=True)

        price = (
            price.replace("Â£", "")
                 .replace("£", "")
                 .strip()
        )

        # Convert price into numeric value
        price = float(price)

        # Book rating
        rating_class = book.find(
            "p",
            class_="star-rating"
        )["class"][1]

        rating = rating_map.get(
            rating_class,
            0
        )

        # Availability
        availability = book.find(
            "p",
            class_="instock availability"
        ).get_text(strip=True)

        # Product URL
        product_url = urljoin(
            next_url,
            book.h3.a["href"]
        )

        # Image URL
        image_url = urljoin(
            next_url,
            book.find("img")["src"]
        )

        # Store book information
        all_books.append({
            "Book_Title": title,
            "Price_GBP": price,
            "Rating": rating,
            "Availability": availability,
            "Product_URL": product_url,
            "Image_URL": image_url
        })

    # Find next page
    next_button = soup.find(
        "li",
        class_="next"
    )

    if next_button:

        next_page = next_button.a["href"]

        next_url = urljoin(
            next_url,
            next_page
        )

    else:
        next_url = None


# Convert data into DataFrame
df = pd.DataFrame(all_books)


# Remove duplicate books
df = df.drop_duplicates(
    subset="Product_URL"
).reset_index(drop=True)


# DATA ANALYSIS
print("\n========== PRICE ANALYSIS ==========")

print(
    "Average Book Price: £",
    round(df["Price_GBP"].mean(), 2)
)

print(
    "Highest Book Price: £",
    round(df["Price_GBP"].max(), 2)
)

print(
    "Lowest Book Price: £",
    round(df["Price_GBP"].min(), 2)
)


# DATA QUALITY REPORT
print("\n========== DATA QUALITY REPORT ==========")

print("Total Records:", len(df))

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:")
print(df.duplicated().sum())

print("\nDataset Information:")
df.info()

print("\nFirst 5 Records:")
print(df.head())


# EXPORT DATA
df.to_csv(
    "books_data.csv",
    index=False,
    encoding="utf-8-sig"
)

df.to_excel(
    "books_data.xlsx",
    index=False
)


# FINAL SUMMARY
print("\n========== PROJECT SUMMARY ==========")

print("Total Books Scraped:", len(df))
print("Total Columns:", len(df.columns))
print("CSV File: books_data.csv")
print("Excel File: books_data.xlsx")

print("\nScraping completed successfully!")
