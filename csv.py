'''
Create a program that extracts product information, such as names, prices, and ratings, 
from an online e-commerce website and stores the data in a structured format like a CSV file
'''

import requests
from bs4 import BeautifulSoup
import pandas as pd

# Website URL
url = "https://books.toscrape.com/"

# Send request
response = requests.get(url)

# Check if request is successful
if response.status_code == 200:

    soup = BeautifulSoup(response.text, "html.parser")

    products = []

    # Find all book containers
    books = soup.find_all("article", class_="product_pod")

    for book in books:
        # Book Name
        name = book.h3.a["title"]

        # Price
        price = book.find("p", class_="price_color").text

        # Rating
        rating = book.find("p")["class"][1]

        # Store data
        products.append({
            "Book Name": name,
            "Price": price,
            "Rating": rating
        })

    # Convert to DataFrame
    df = pd.DataFrame(products)

    # Save to CSV
    df.to_csv("products.csv", index=False)

    print("Data extracted successfully!")
    print("CSV file 'products.csv' has been created.")

else:
    print("Failed to connect to the website.")