# Quotes Web Scraper (Python)

A Python web scraper that extracts quotes, authors, and tags across multiple pages from `quotes.toscrape.com` and exports the structured dataset into an Excel (`.xlsx`) spreadsheet.

## Features
- Multi-page pagination support
- Extracts quote text, author names, and joins multiple tags into a clean string
- Automatic export to Excel (`.xlsx`) using `pandas`
- Built-in error handling and request throttling

## Tech Stack
- Python 3
- `requests` & `BeautifulSoup4`
- `pandas` & `openpyxl`

## Quick Start
1. Clone the repository:
   ```bash
   git clone [https://github.com/seitjb/quotes-scraper.git](https://github.com/seitjb/quotes-scraper.git)
   cd quotes-scraper
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the script:
   ```bash
   python parser.py
   ```