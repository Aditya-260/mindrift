# Book Data Scraper

A Python-based tool that automatically extracts structured book information from [BooksToScrape](http://books.toscrape.com/), cleans the data, and exports it to CSV or JSON.

## Features

- **Automated web scraping** – Fetches book data via HTTP requests
- **Multi-page extraction** – Handles pagination automatically (1000+ books)
- **Data fields extracted** – Title, Price, Rating, Availability, Product URL
- **Data cleaning** – Normalizes prices, ratings, and missing values
- **Export formats** – CSV and JSON output

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```bash
# Scrape all books and export to both CSV and JSON (default)
python main.py

# Export to CSV only
python main.py --format csv

# Export to JSON only
python main.py --format json

# Limit number of pages (for testing)
python main.py --max-pages 2

# Specify output filename
python main.py --output books_dataset
```

## Data Fields

| Field       | Description                |
|------------|----------------------------|
| title      | Book name                  |
| price      | Cost of the book           |
| rating     | Customer rating (1-5)      |
| availability | Stock status             |
| product_url| Link to product page       |

## Project Structure

```
mindrift/
├── main.py              # CLI entry point
├── book_scraper/
│   ├── __init__.py
│   ├── scraper.py       # HTTP requests, HTML parsing, pagination
│   ├── cleaner.py       # Data cleaning and normalization
│   └── exporter.py      # CSV/JSON export
├── requirements.txt
└── README.md
```

## Requirements

- Python 3.8+
- requests
- beautifulsoup4
- pandas

## License

MIT
