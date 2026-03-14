#!/usr/bin/env python3
"""Book Data Scraper - CLI entry point."""

import argparse
from pathlib import Path

from book_scraper import BookScraper, DataCleaner, DataExporter


def main():
    parser = argparse.ArgumentParser(
        description="Scrape book data from BooksToScrape and export to CSV/JSON"
    )
    parser.add_argument(
        "--format",
        choices=["csv", "json", "both"],
        default="both",
        help="Output format (default: both)",
    )
    parser.add_argument(
        "--output",
        default="books_data",
        help="Output filename without extension (default: books_data)",
    )
    parser.add_argument(
        "--max-pages",
        type=int,
        default=None,
        help="Limit number of pages to scrape (for testing)",
    )
    parser.add_argument(
        "--output-dir",
        default=".",
        help="Output directory for exported files (default: current dir)",
    )
    args = parser.parse_args()

    print("Starting Book Data Scraper...")
    print("Fetching books from http://books.toscrape.com/")
    print("-" * 50)

    scraper = BookScraper(delay=0.5)
    cleaner = DataCleaner()
    exporter = DataExporter(output_dir=args.output_dir)

    records = []
    for book in scraper.scrape_all(max_pages=args.max_pages):
        records.append(book)
        if len(records) % 20 == 0:
            print(f"  Scraped {len(records)} books...")

    print(f"  Total: {len(records)} books scraped")
    print("-" * 50)

    if not records:
        print("No books found. Exiting.")
        return 1

    print("Cleaning data...")
    cleaned = cleaner.clean_dataset(records)

    print(f"Exporting to {args.format}...")
    paths = exporter.export(
        cleaned,
        filename=args.output,
        format=args.format,
    )
    for p in paths:
        print(f"  Saved: {Path(p).absolute()}")

    print("Done!")
    return 0


if __name__ == "__main__":
    exit(main())
