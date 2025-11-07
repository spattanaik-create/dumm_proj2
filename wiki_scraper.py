import requests
from bs4 import BeautifulSoup
import argparse

def extract_toc(url):
    """
    Extracts the table of contents from a given Wikipedia URL.

    Args:
        url (str): The URL of the Wikipedia page.

    Returns:
        list: A list of strings, where each string is an item from the table of contents.
              Returns an empty list if the table of contents is not found or an error occurs.
    """
    try:
        response = requests.get(url)
        response.raise_for_status()  # Raise an exception for bad status codes (4xx or 5xx)
    except requests.exceptions.RequestException as e:
        print(f"Error fetching the URL: {e}")
        return []

    soup = BeautifulSoup(response.content, 'html.parser')

    # Find the table of contents div
    toc = soup.find('div', id='toc')

    if not toc:
        print("Table of Contents not found on the page.")
        return []

    toc_items = []
    # Find all list items within the table of contents
    for li in toc.find_all('li'):
        # Extract the text and clean it up
        item_text = li.get_text(strip=True)
        toc_items.append(item_text)

    return toc_items

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Extract the Table of Contents from a Wikipedia page.")
    parser.add_argument("url", help="The URL of the Wikipedia page to scrape.")
    args = parser.parse_args()

    table_of_contents = extract_toc(args.url)

    if table_of_contents:
        print("Table of Contents:")
        for item in table_of_contents:
            print(f"- {item}")
