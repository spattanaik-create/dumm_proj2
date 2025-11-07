# Wikipedia Table of Contents Scraper

This project contains a Python script that uses `BeautifulSoup` to scrape and extract the table of contents from a given Wikipedia page.

## Description

The `wiki_scraper.py` script takes a Wikipedia URL as a command-line argument, sends an HTTP request to that URL, and parses the HTML response to find and extract the table of contents.

## Setup and Installation

1.  **Clone the repository:**
    ```bash
    git clone <your-repo-url>
    cd <your-repo-directory>
    ```

2.  **Create a virtual environment (recommended):**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    ```

3.  **Install the required packages:**
    ```bash
    pip install -r requirements.txt
    ```

## Usage

To run the script, execute it from your terminal and provide a Wikipedia URL as an argument.

```bash
python wiki_scraper.py "https://en.wikipedia.org/wiki/Python_(programming_language)"
